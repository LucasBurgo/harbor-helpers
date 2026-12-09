"""HTTP acceptance smoke test, including a real server stop and restart."""

from pathlib import Path
import json
import os
import socket
import subprocess
import sys
import tempfile
import time
import unittest
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


PROJECT = Path(__file__).resolve().parents[1]
SHIFT = "pantry-packing"


class HttpAcceptanceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="harbor-helpers-http-")
        self.addCleanup(self.temp.cleanup)
        self.db_path = Path(self.temp.name) / "http.sqlite3"
        self.log_path = Path(self.temp.name) / "server.log"
        self.log = self.log_path.open("ab")
        self.addCleanup(self.log.close)
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            self.port = sock.getsockname()[1]
        self.base = f"http://127.0.0.1:{self.port}"
        self.process = None
        self.addCleanup(self.stop_server)
        self.start_server()

    def start_server(self):
        environment = os.environ.copy()
        environment["PYTHONDONTWRITEBYTECODE"] = "1"
        self.process = subprocess.Popen(
            [sys.executable, str(PROJECT / "server.py"), "--port", str(self.port),
             "--db", str(self.db_path)],
            cwd=PROJECT,
            env=environment,
            stdin=subprocess.DEVNULL,
            stdout=self.log,
            stderr=subprocess.STDOUT,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        deadline = time.monotonic() + 12
        while time.monotonic() < deadline:
            if self.process.poll() is not None:
                self.fail("Server exited during startup: " + self.log_path.read_text(errors="replace"))
            try:
                status, _ = self.call("GET", "/api/state")
                if status == 200:
                    return
            except (URLError, ConnectionError, TimeoutError, OSError):
                pass
            time.sleep(0.05)
        self.fail("Server did not become ready: " + self.log_path.read_text(errors="replace"))

    def stop_server(self):
        if self.process is not None:
            self.process.terminate()
            try:
                self.process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait(timeout=5)
            self.process = None

    def call(self, method, path, payload=None):
        data = None if payload is None else json.dumps(payload).encode("utf-8")
        request = Request(
            self.base + path, data=data, method=method,
            headers={"Content-Type": "application/json"},
        )
        try:
            response = urlopen(request, timeout=3)
        except HTTPError as error:
            response = error
        with response:
            return response.status, json.loads(response.read().decode("utf-8"))

    def create(self, label):
        status, result = self.call(
            "POST", "/api/requests", {"volunteer_label": label, "shift_id": SHIFT}
        )
        self.assertEqual(status, 201, result)
        return result["request"]

    def test_http_rules_detail_and_actual_process_restart(self):
        status, state = self.call("GET", "/api/state")
        self.assertEqual(status, 200)
        self.assertEqual(state["requests"], [])

        status, invalid = self.call(
            "POST", "/api/requests", {"volunteer_label": " ", "shift_id": SHIFT}
        )
        self.assertEqual(status, 400)
        self.assertTrue(invalid["error"]["code"])
        self.assertTrue(invalid["error"]["message"])

        requests = [self.create(f"HTTP Volunteer {number}") for number in range(3)]
        self.assertTrue(all(row["status"] == "Pending review" for row in requests))
        for request in requests[:2]:
            status, result = self.call(
                "POST", f"/api/requests/{request['id']}/decision", {"decision": "confirm"}
            )
            self.assertEqual(status, 200, result)
            self.assertEqual(result["request"]["status"], "Confirmed")

        _, full_state = self.call("GET", "/api/state")
        status, rejected = self.call(
            "POST", f"/api/requests/{requests[2]['id']}/decision", {"decision": "confirm"}
        )
        self.assertEqual(status, 409, rejected)
        self.assertTrue(rejected["error"]["code"])
        _, after_rejection = self.call("GET", "/api/state")
        self.assertEqual(after_rejection, full_state)

        status, terminal = self.call(
            "POST", f"/api/requests/{requests[0]['id']}/decision", {"decision": "decline"}
        )
        self.assertEqual(status, 409, terminal)
        status, duplicate = self.call(
            "POST", "/api/requests",
            {"volunteer_label": " HTTP VOLUNTEER 0 ", "shift_id": SHIFT},
        )
        self.assertEqual(status, 409, duplicate)

        status, detail_before = self.call("GET", f"/api/requests/{requests[2]['id']}")
        self.assertEqual(status, 200)
        self.assertEqual(detail_before["request"]["status"], "Pending review")

        # Stop the OS process, then launch a new process against the same database.
        self.stop_server()
        self.start_server()
        status, after_restart = self.call("GET", "/api/state")
        self.assertEqual(status, 200)
        self.assertEqual(after_restart, full_state)
        status, detail_after = self.call("GET", f"/api/requests/{requests[2]['id']}")
        self.assertEqual(status, 200)
        self.assertEqual(detail_after, detail_before)

        status, still_full = self.call(
            "POST", f"/api/requests/{requests[2]['id']}/decision", {"decision": "confirm"}
        )
        self.assertEqual(status, 409, still_full)
        status, declined = self.call(
            "POST", f"/api/requests/{requests[2]['id']}/decision", {"decision": "decline"}
        )
        self.assertEqual(status, 200)
        self.assertEqual(declined["request"]["status"], "Declined")
        new_request = self.create("HTTP VOLUNTEER 2")
        self.assertNotEqual(new_request["id"], requests[2]["id"])
        self.assertEqual(new_request["status"], "Pending review")


if __name__ == "__main__":
    unittest.main()
