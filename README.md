# Harbor Helpers

A local coordinator workspace for a fictional volunteer organization. Enter a volunteer shift request, review it, and confirm or decline it without overbooking. All shift names and volunteer labels are synthetic.

## Run the application

Requires Python 3.11 or newer. No third-party packages or API keys are needed.

From this folder, run:

```powershell
python server.py
```

Open [http://127.0.0.1:8765](http://127.0.0.1:8765). Keep the terminal open while using the app; press **Ctrl+C** there to stop it. On Windows, you can also double-click `start.bat`, or run `.\start.ps1` in PowerShell if your script policy permits it. The launcher runs the same server in the foreground.

The default database is `data/harbor-helpers.sqlite3`. Restarting with the same database preserves requests and decisions. For a separate, fresh demonstration database:

```powershell
python server.py --port 8766 --db data/fresh-demo.sqlite3
```

Then open `http://127.0.0.1:8766`. Keep the original database if it contains evidence you need.

## The bounded workflow

This implements the **coordinator-assisted intake** proposal: one trusted coordinator enters requests received in person and reviews one queue. There are three fixed synthetic shifts, each with two places:

| ID | Display label | Capacity |
| --- | --- | --- |
| `pantry-packing` | Pantry packing | 2 |
| `park-cleanup` | Park cleanup | 2 |
| `donation-sorting` | Donation sorting | 2 |

Every new request is **Pending review**. A coordinator may change it to **Confirmed** or **Declined**. Both destination states are terminal in this version. Only Confirmed requests consume places. Pending review does not reserve a place or promise a waitlist position.

Volunteer labels must contain 1–40 nonblank characters. A volunteer can have at most one active request for the same shift; surrounding whitespace and capitalization are ignored for this comparison. Pending review and Confirmed requests are active. A declined request remains in the record, and a later new request for that volunteer/shift pair is allowed.

## Demonstrate the important behavior

1. Use a fresh demo database and enter three invented labels, such as `Demo Avery`, `Demo Casey`, and `Demo Jordan`, for Pantry packing.
2. Show each request's ID and Pending review receipt in the queue.
3. Confirm the first two. The shift should show **2/2** confirmed places.
4. Attempt to confirm the third. Show the rejection: the count remains **2/2**, and the third request remains Pending review.
5. Try a duplicate active request with different capitalization or surrounding spaces; show that it is rejected.
6. Stop and restart the server using the same database. Show the same requests, statuses, and capacity.
7. Explain that a confirmed place is the recorded outcome of this workflow. This demo does not contact volunteers or arrange a real event.

Reviewers should also try invalid labels, unknown shifts through the API, declining a request, and attempts to change a terminal request.

## Run the checks

```powershell
python -m unittest discover -s tests -v
```

Tests use their own temporary data. The December 9, 2026 post-fix run passed all **14 tests** in **3.109 seconds**, including an actual server stop/restart and concurrent capacity decisions; JavaScript syntax verification also passed. [AI-assisted review](docs/PEER-REVIEW.md) found two frontend feedback-consistency issues, which were corrected in [fix `009f54b`](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84) and verified by an actual same-task browser retry. [Issue #1 is closed as Done](https://github.com/LucasBurgo/harbor-helpers/issues/1#issuecomment-7543010833). Full test and browser evidence is in the [project record](docs/PROJECT-RECORD.md#actual-check-evidence).

## Design and code map

- `server.py`: local HTTP server, validation, workflow operations, and SQLite storage.
- `static/`: the coordinator interface and browser-to-server requests.
- `tests/`: repeatable checks for the stored workflow and HTTP behavior.
- `customer-kit/CUSTOMER-NOTES.md`: the single customer-scope record.
- `docs/PROJECT-RECORD.md`: proposed stories, architecture, checkpoint evidence, and remaining work.
- `docs/PEER-REVIEW.md`: actual AI-assisted review method, issue #1, baseline observations, and fix/retry status.
- `docs/PORTFOLIO-ARTICLE-DRAFT.md`: a draft to personalize with actual contributions and peer-review links.

The proposed design keeps status decisions in one workflow boundary rather than scattering them across buttons. A stored confirmation operation checks that a request is still pending and capacity remains before changing it. SQLite transactions serialize competing changes; counts come from stored Confirmed records. See the project record for the comparison with a simpler UI-only approach and actual verification evidence.

## Local-use boundary

The server binds to `127.0.0.1` for a trusted coordinator's local demo. This version has no public volunteer portal or coordinator account system. Any publicly reachable version needs server-side coordinator authentication and authorization, a private full queue, and tested permission boundaries before it can satisfy the hosted scenario.

Shift creation, calendars, cancellation/reopening, email, reminders, payments, real opportunities, and external integrations are outside this version. Use invented volunteer labels rather than personal contact information.

## Evidence and authorship

The user selected Harbor Helpers and authorized the proposed local demo. The stack, architecture, implementation, and documentation are AI-assisted work for the team to inspect and explain. Each student must record what they actually designed, changed, reviewed, or tested. The [AI-assisted review issue/fix/retry loop is completed](docs/PEER-REVIEW.md#accepted-fix-and-retry-record), with actual browser and restart evidence and issue #1 closed as Done. [The review record](docs/PEER-REVIEW.md#method-and-attribution) labels AI execution and the project owner's reported course permission and partner consent. Team membership, individual ownership, teammate cross-review, and simulated final acceptance remain Pending. No Canvas submission has been made by this package.

Source: the course's [Harbor Helpers scenario](https://keithwilliams.org/is218-studio/kits/fde-customer/scenarios/volunteer-coordination.md) and [Group Customer Studio brief](https://keithwilliams.org/is218-studio/projects/group.html).
