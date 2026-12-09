"""Harbor Helpers: a local, synthetic-data volunteer coordination demo.

Run with Python 3.11+: python server.py
Workflow rules live in Store and are enforced inside SQLite transactions.
"""

from __future__ import annotations

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import sqlite3
from urllib.parse import urlsplit
import uuid


ROOT = Path(__file__).resolve().parent
PENDING = "Pending review"
CONFIRMED = "Confirmed"
DECLINED = "Declined"
SHIFTS = (
    ("pantry-packing", "Pantry packing", 2),
    ("park-cleanup", "Park cleanup", 2),
    ("donation-sorting", "Donation sorting", 2),
)


class DomainError(Exception):
    """An expected request failure, safe to explain in the interface."""

    def __init__(self, code: str, message: str, status: int = 400):
        super().__init__(message)
        self.code = code
        self.message = message
        self.status = status


class Store:
    """Persistent workflow boundary shared by HTTP actions and direct checks.

    BEGIN IMMEDIATE serializes writers before they inspect capacity. Counts are
    derived from stored Confirmed requests, rather than a second mutable counter.
    """

    def __init__(self, db_path: str | Path):
        self.db_path = str(Path(db_path).resolve())
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as conn:
            conn.execute("PRAGMA journal_mode = WAL")
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS shifts (
                    id TEXT PRIMARY KEY,
                    label TEXT NOT NULL,
                    capacity INTEGER NOT NULL CHECK (capacity = 2)
                );
                CREATE TABLE IF NOT EXISTS requests (
                    created_order INTEGER PRIMARY KEY AUTOINCREMENT,
                    id TEXT NOT NULL UNIQUE,
                    volunteer_label TEXT NOT NULL,
                    label_key TEXT NOT NULL,
                    shift_id TEXT NOT NULL REFERENCES shifts(id),
                    status TEXT NOT NULL DEFAULT 'Pending review'
                      CHECK (status IN ('Pending review', 'Confirmed', 'Declined')),
                    created_at TEXT NOT NULL
                );
                CREATE UNIQUE INDEX IF NOT EXISTS one_active_request_per_shift
                    ON requests(label_key, shift_id)
                    WHERE status IN ('Pending review', 'Confirmed');
                CREATE INDEX IF NOT EXISTS requests_by_shift_status
                    ON requests(shift_id, status);
                """
            )
            conn.executemany(
                "INSERT OR IGNORE INTO shifts (id, label, capacity) VALUES (?, ?, ?)",
                SHIFTS,
            )

    @contextmanager
    def _connect(self):
        conn = sqlite3.connect(self.db_path, timeout=10, isolation_level=None)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("PRAGMA busy_timeout = 10000")
        try:
            yield conn
        finally:
            conn.close()

    @contextmanager
    def _write(self):
        with self._connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            try:
                yield conn
                conn.commit()
            except BaseException:
                conn.rollback()
                raise

    @staticmethod
    def _request(conn: sqlite3.Connection, request_id: str) -> dict:
        row = conn.execute(
            """SELECT r.id, r.volunteer_label, r.shift_id, r.status,
                      r.created_order, r.created_at, s.label AS shift_label
                 FROM requests r JOIN shifts s ON s.id = r.shift_id
                WHERE r.id = ?""",
            (request_id,),
        ).fetchone()
        if row is None:
            raise DomainError("not_found", "That request could not be found.", 404)
        return dict(row)

    def get_request(self, request_id: str) -> dict:
        with self._connect() as conn:
            return self._request(conn, request_id)

    def state(self) -> dict:
        with self._connect() as conn:
            conn.execute("BEGIN")
            shifts = conn.execute(
                """SELECT s.id, s.label, s.capacity,
                          COUNT(r.id) AS confirmed_count
                     FROM shifts s LEFT JOIN requests r
                       ON r.shift_id = s.id AND r.status = 'Confirmed'
                    GROUP BY s.id ORDER BY s.rowid"""
            ).fetchall()
            requests = conn.execute(
                """SELECT r.id, r.volunteer_label, r.shift_id, r.status,
                          r.created_order, r.created_at, s.label AS shift_label
                     FROM requests r JOIN shifts s ON s.id = r.shift_id
                    ORDER BY r.created_order ASC"""
            ).fetchall()
            conn.commit()
            return {
                "shifts": [dict(row) for row in shifts],
                "requests": [dict(row) for row in requests],
            }

    def create_request(self, volunteer_label, shift_id) -> dict:
        if not isinstance(volunteer_label, str):
            raise DomainError("invalid_label", "Enter an invented volunteer label.")
        label = volunteer_label.strip()
        if not 1 <= len(label) <= 40 or any(ord(ch) < 32 or ord(ch) == 127 for ch in label):
            raise DomainError(
                "invalid_label", "Use 1–40 characters for the volunteer label, with no control characters."
            )
        if not isinstance(shift_id, str):
            raise DomainError("invalid_shift", "Choose one of the three demo shifts.")
        label_key = label.casefold()
        with self._write() as conn:
            if conn.execute("SELECT 1 FROM shifts WHERE id = ?", (shift_id,)).fetchone() is None:
                raise DomainError("invalid_shift", "Choose one of the three demo shifts.")
            duplicate = conn.execute(
                """SELECT 1 FROM requests WHERE label_key = ? AND shift_id = ?
                       AND status IN ('Pending review', 'Confirmed')""",
                (label_key, shift_id),
            ).fetchone()
            if duplicate:
                raise DomainError(
                    "duplicate_request",
                    "This volunteer already has a pending or confirmed request for that shift.",
                    409,
                )
            request_id = "HH-" + uuid.uuid4().hex[:12].upper()
            created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
            conn.execute(
                """INSERT INTO requests
                     (id, volunteer_label, label_key, shift_id, status, created_at)
                     VALUES (?, ?, ?, ?, ?, ?)""",
                (request_id, label, label_key, shift_id, PENDING, created_at),
            )
            return self._request(conn, request_id)

    def decide_request(self, request_id: str, decision) -> dict:
        if not isinstance(decision, str) or decision not in ("confirm", "decline"):
            raise DomainError("invalid_decision", "Choose Confirm or Decline for a pending request.")
        with self._write() as conn:
            request = self._request(conn, request_id)
            if request["status"] != PENDING:
                raise DomainError(
                    "terminal_status",
                    f"This request is already {request['status'].lower()}. Its decision is final in this demo.",
                    409,
                )
            status = DECLINED
            if decision == "confirm":
                shift = conn.execute(
                    "SELECT capacity FROM shifts WHERE id = ?", (request["shift_id"],)
                ).fetchone()
                count = conn.execute(
                    "SELECT COUNT(*) FROM requests WHERE shift_id = ? AND status = 'Confirmed'",
                    (request["shift_id"],),
                ).fetchone()[0]
                if count >= shift["capacity"]:
                    raise DomainError(
                        "shift_full",
                        "This shift is full (2/2 confirmed). The request remains Pending review; no place is reserved.",
                        409,
                    )
                status = CONFIRMED
            conn.execute("UPDATE requests SET status = ? WHERE id = ?", (status, request_id))
            return self._request(conn, request_id)


class Handler(BaseHTTPRequestHandler):
    server_version = "HarborHelpers/1.0"
    sys_version = ""

    @property
    def store(self) -> Store:
        return self.server.store

    def _headers(self, status: int, content_type: str, length: int):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(length))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
            "img-src 'self' data:; connect-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'",
        )
        self.end_headers()

    def _json(self, status: int, value: dict):
        body = json.dumps(value, ensure_ascii=False).encode("utf-8")
        self._headers(status, "application/json; charset=utf-8", len(body))
        if self.command != "HEAD":
            self.wfile.write(body)

    def _error(self, error: DomainError):
        self._json(error.status, {"error": {"code": error.code, "message": error.message}})

    def _check_host(self):
        try:
            host = urlsplit("//" + self.headers.get("Host", ""))
            allowed = host.hostname in ("localhost", "127.0.0.1") and (host.port or 80) == self.server.server_port
        except ValueError:
            allowed = False
        if not allowed:
            raise DomainError("invalid_host", "Open this local demo using its localhost address.", 403)

    def _body(self) -> dict:
        self._check_host()
        origin = self.headers.get("Origin")
        allowed_origins = {
            f"http://127.0.0.1:{self.server.server_port}",
            f"http://localhost:{self.server.server_port}",
        }
        if (origin and origin not in allowed_origins) or self.headers.get("Sec-Fetch-Site") == "cross-site":
            raise DomainError("invalid_origin", "Submit actions from the local Harbor Helpers app.", 403)
        if self.headers.get_content_type() != "application/json":
            raise DomainError("invalid_content_type", "Send this action as JSON.", 415)
        if self.headers.get("Transfer-Encoding"):
            raise DomainError("invalid_body", "This action needs a JSON body with a known length.")
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            raise DomainError("invalid_body", "The request body length is invalid.") from None
        if not 1 <= length <= 16_384:
            raise DomainError("invalid_body", "Send a small JSON request body.")
        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            raise DomainError("invalid_json", "The request body must contain valid JSON.") from None
        if not isinstance(payload, dict):
            raise DomainError("invalid_body", "The request body must be a JSON object.")
        return payload

    def do_GET(self):
        try:
            self._check_host()
            path = urlsplit(self.path).path
            if path == "/api/state":
                self._json(200, self.store.state())
                return
            match = re.fullmatch(r"/api/requests/(HH-[A-F0-9]{12})", path)
            if match:
                self._json(200, {"request": self.store.get_request(match.group(1))})
                return
            assets = {
                "/": ("index.html", "text/html; charset=utf-8"),
                "/index.html": ("index.html", "text/html; charset=utf-8"),
                "/styles.css": ("styles.css", "text/css; charset=utf-8"),
                "/app.js": ("app.js", "text/javascript; charset=utf-8"),
            }
            if path == "/favicon.ico":
                self._headers(204, "image/x-icon", 0)
                return
            if path not in assets:
                raise DomainError("not_found", "That page or request could not be found.", 404)
            name, content_type = assets[path]
            body = (ROOT / "static" / name).read_bytes()
            self._headers(200, content_type, len(body))
            if self.command != "HEAD":
                self.wfile.write(body)
        except DomainError as error:
            self._error(error)
        except (sqlite3.Error, OSError):
            self.log_error("Could not read application data or assets")
            self._error(DomainError("storage_error", "The app could not read its saved data. Check the server window.", 500))

    def do_HEAD(self):
        self.do_GET()

    def do_POST(self):
        try:
            path = urlsplit(self.path).path
            if path != "/api/requests" and not re.fullmatch(r"/api/requests/HH-[A-F0-9]{12}/decision", path):
                raise DomainError("not_found", "That action could not be found.", 404)
            body = self._body()
            if path == "/api/requests":
                request = self.store.create_request(body.get("volunteer_label"), body.get("shift_id"))
                self._json(201, {
                    "request": request,
                    "message": "Request saved as Pending review. No place is reserved until confirmation.",
                })
                return
            request_id = path.split("/")[3]
            request = self.store.decide_request(request_id, body.get("decision"))
            message = (
                "Confirmed. One place is now allocated for this volunteer."
                if request["status"] == CONFIRMED
                else "Declined. No place is allocated for this request."
            )
            self._json(200, {"request": request, "message": message})
        except DomainError as error:
            self._error(error)
        except sqlite3.Error:
            self.log_error("Could not save application data")
            self._error(DomainError("storage_error", "The app could not save this action. Refresh before trying again.", 500))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765, help="Local port (default: 8765)")
    parser.add_argument("--db", type=Path, default=ROOT / "data" / "harbor-helpers.sqlite3", help="SQLite database file")
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("--port must be between 1 and 65535")
    store = Store(args.db)
    try:
        httpd = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    except OSError as error:
        parser.exit(1, f"Could not start Harbor Helpers on port {args.port}: {error}\nTry a different --port.\n")
    httpd.store = store
    print(f"Harbor Helpers local demo: http://127.0.0.1:{args.port}", flush=True)
    print(f"Saved data: {store.db_path}", flush=True)
    print("Trusted coordinator demo · synthetic data only · Ctrl+C stops the server.", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped Harbor Helpers. Saved requests remain in SQLite.", flush=True)
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
