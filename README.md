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

Use the [five-minute demo](docs/DEMO.md) to show a saved request, two confirmations, a rejected third confirmation, a decline, invalid input, and restart persistence. It gives exact expected results; it is a walkthrough to perform, not a claim that either student performed it.

**Pending review** means awaiting a coordinator decision and reserves no place; **Confirmed** means one of that shift's two places is allocated in this fictional workflow.

## Run the checks

```powershell
python -m unittest discover -s tests -v
```

Tests use their own temporary data. The December 10, 2026 AI-executed finalization run passed all **14 tests** with **Python 3.12.14** in **0.474 seconds**; JavaScript syntax verification passed. Real Chromium checks covered valid/invalid intake, two confirmations and a rejected third, decline, saved receipt consistency, keyboard use, reload, actual restart with identical API state, and 1280/390/320 layouts without overflow. [Full check evidence](docs/PROJECT-RECORD.md#actual-check-evidence) distinguishes these checks from learner explanation and customer acceptance.

Earlier [AI-assisted review](docs/PEER-REVIEW.md) found two frontend feedback-consistency issues, corrected in [fix `009f54b`](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84) and verified in an actual same-task retry. [Issue #1 is closed as Done](https://github.com/LucasBurgo/harbor-helpers/issues/1#issuecomment-7543010833).

## Design and code map

- `server.py`: local HTTP server, validation, workflow operations, and SQLite storage.
- `static/`: the coordinator interface and browser-to-server requests.
- `tests/`: repeatable checks for the stored workflow and HTTP behavior.
- `customer-kit/CUSTOMER-NOTES.md`: the single customer-scope record.
- `docs/PROJECT-RECORD.md`: implemented stories, architecture, checkpoint evidence, ownership, and final outstanding items.
- `docs/PEER-REVIEW.md`: actual AI-assisted review method, issue #1, baseline observations, and fix/retry status.
- `docs/PORTFOLIO-ARTICLE-DRAFT.md`: an account of the confirmed roles, AI help, actual evidence, and remaining course evidence.
- `docs/DEMO.md`: a five-minute local demonstration with exact expected outcomes.

The implemented design keeps status decisions in one workflow boundary rather than scattering them across buttons. A stored confirmation operation checks that a request is still pending and capacity remains before changing it. SQLite transactions serialize competing changes; counts come from stored Confirmed records. The [architecture comparison](docs/PROJECT-RECORD.md#architecture-and-pattern-comparison) explains the AI recommendation and its limits.

## Local-use boundary

The server binds to `127.0.0.1` for a trusted coordinator's local demo. This version has no public volunteer portal or coordinator account system. Any publicly reachable version needs server-side coordinator authentication and authorization, a private full queue, and tested permission boundaries before it can satisfy the hosted scenario.

Shift creation, calendars, cancellation/reopening, email, reminders, payments, real opportunities, and external integrations are outside this version. Use invented volunteer labels rather than personal contact information.

## Evidence and authorship

Team members are **Lucas Burgo and Momo Sacko**. Lucas selected the scenario, authorized local Option A, coordinates the repository and requested AI-assisted finalization. Momo is the consenting AI-assisted review partner and authorized record help, as reported by Lucas with the professor's permission. Implementation, tests, browser review and retry are credited to the AI assistance actually used; no personal coding or task execution is invented. See [ownership](docs/PROJECT-RECORD.md#team-ownership-and-cross-review) and the [completed review/fix/retry](docs/PEER-REVIEW.md#accepted-fix-and-retry-record).

The recorded checks support the bounded local workflow. [Final outstanding items](docs/PROJECT-RECORD.md#final-outstanding-items) are the members' own explanation and feature/cross-review evidence, and the separate simulated customer scope/acceptance conversation. New scope is frozen: the unagreed shift filter is recommended for deferral, with customer agreement still unrecorded. This package does not claim full course completion or a Canvas submission.

Source: the course's [Harbor Helpers scenario](https://keithwilliams.org/is218-studio/kits/fde-customer/scenarios/volunteer-coordination.md) and [Group Customer Studio brief](https://keithwilliams.org/is218-studio/projects/group.html).
