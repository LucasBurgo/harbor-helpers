# Harbor Helpers project record

This is the evolving record for a local, fictional volunteer-coordination application. The prepared scenario is a simulation; it is not an interview with a real organization. [Customer notes](../customer-kit/CUSTOMER-NOTES.md) are the single authority for scope decisions and the customer conversation.

Shared code repository: [LucasBurgo/harbor-helpers](https://github.com/LucasBurgo/harbor-helpers). It is public, so teammates, peer reviewers, the instructor, and anyone else can read and review the code. Teammates need collaborator write access to push changes; actual team ownership and contributions remain Pending.

## Problem and scope

Harbor Helpers needs to distinguish a request for a shift from a confirmed place, and prevent its coordinator from filling more than two places per shift. The user selected this scenario and authorized the proposed local coordinator-assisted demo. The team still needs to review the design and provide its own tradeoff explanation.

| Option | Benefit | Additional responsibility | Current selection |
| --- | --- | --- | --- |
| A: coordinator-assisted intake | One local coordinator enters and decides requests in one workspace | Coordinator performs intake | Authorized local-demo proposal |
| B: volunteer intake | Volunteers enter their own requests | Separate intake/receipt experience; hosted queue and decisions require tested server permissions | Outside this version |

The AI recommendation was Option A because it gives a small, demonstrable stored workflow. **Team-authored reason and comparison: Pending.** This statement is not a substitute for that explanation.

## Proposed stories and checks

These are implementation design proposals derived from the scenario. The team must review and agree them; this document does not invent student decisions or an AI customer's approval.

| Story | Observable success | Observable failure check |
| --- | --- | --- |
| As coordinator, enter a request for an invented volunteer and known shift | A generated ID is saved with Pending review status | Blank/overlong label, unknown shift, or duplicate active label/shift adds no record |
| As coordinator, review the saved queue and capacity | Requests show the correct shift, state, and confirmed count out of two | Reload/restart cannot lose records or change capacity |
| As coordinator, confirm or decline a pending request | Confirmation allocates one place; declining allocates none | A third confirmation at 2/2 is rejected without changing state/count; terminal requests cannot be changed |
| As coordinator, explain the outcome consistently | Receipt/detail and queue reflect the same stored request | Pending review wording must not promise a place or waitlist position |

## Data and state rules

- Three stable synthetic shift IDs: `pantry-packing`, `park-cleanup`, and `donation-sorting`; each has capacity 2.
- A request has a generated ID, volunteer label, shift ID, status, creation order, and timestamp.
- Trim surrounding whitespace from labels. Use a case-insensitive normalized label with the shift ID to check active duplicates. Preserve meaningful display text.
- Allowed transitions: **Pending review → Confirmed** and **Pending review → Declined**.
- Confirmed and Declined are terminal. Pending review and Confirmed are active for duplicate checks; Declined is inactive.
- Only Confirmed requests consume capacity. The capacity decision belongs inside the stored operation, including when actions are called directly.
- Records, decisions, creation order, duplicate checks, and capacity must survive restart.

## Architecture and pattern comparison

```text
Coordinator browser
    │ JSON request
    ▼
Local Python HTTP server
    │ validation and one workflow decision boundary
    ▼
SQLite records and transaction
    │ stored result
    ▼
Receipt and refreshed coordinator queue
```

**Selected design proposal:** centralize validation and decisions in a store/service boundary. For a confirmation, perform the pending-state check, persisted capacity check, and update as one transaction. Derive counts from Confirmed records. This keeps the UI and direct API actions subject to the same rules.

**Simpler alternative considered by the AI assistant:** disable Confirm when the displayed count is two and update browser state. This is shorter, but displayed counts can be stale, direct requests bypass buttons, and browser state alone cannot preserve the workflow across a server restart. The meaningful comparison is correctness under direct/repeated/concurrent actions, not the number of classes.

**Team inspection and decision:** Pending. Record what the team kept or changed, who inspected it, and links to the relevant implementation/checks. Do not describe this AI proposal as a student's original design decision.

## Team ownership and cross-review

| Slice | Actual owner | Different reviewer | Evidence |
| --- | --- | --- | --- |
| Intake, validation, and success/error presentation | Pending | Pending | Pending |
| Queue, decisions, and persistent storage | Pending | Pending | Pending |
| Integration, tests, setup, and handoff | Pending | Pending | Pending |

Suggested slices are planning aids. Fill names and responsibilities only after real team decisions; every member needs meaningful implementation and review work.

## First Working Slice

- Demonstrated on December 9, 2026: a valid request became a stored Pending review record in the coordinator queue; invalid input and a normalized active duplicate were rejected. Browser reload preserved a saved request; the HTTP subprocess test verified a real server stop/restart with the same database.
- App/setup: [README](../README.md#run-the-application).
- Relevant implementation: [server.py](../server.py), [interface](../static/index.html).
- Actual checks: [check evidence](#actual-check-evidence).
- Real classmate observations / GitHub issue: **Pending.**
- Each teammate's actual contribution: **Pending.**
- What changed: the AI-assisted intake, stored queue, receipt, and validation were implemented.
- What checked: automated intake/duplicate/persistence checks passed; browser checks confirmed the saved receipt and usable invalid-label feedback. [Actual evidence](#actual-check-evidence).
- What's next: team members inspect the implementation, record their own work, and give the task to a real classmate.

## Integrated Build

- Demonstrated on December 9, 2026: the stored queue, decisions, capacity counts, and saved receipt agree. Two Pantry packing requests were confirmed; a third confirmation was rejected while the count remained 2/2 and the request remained Pending review. A declined Park cleanup request left that shift at 0/2.
- Actual checks: [check evidence](#actual-check-evidence).
- Simulated customer change: **Not introduced.** New scope is not part of this implementation; follow the kit's staged conversation and finishing-week boundary.
- Teammate review and real peer observations: **Pending.**
- What changed: the AI-assisted decision workflow, transactional capacity boundary, and stored outcome were integrated with the interface.
- What checked: 14 automated tests passed, including terminal/direct actions, concurrent confirmations, and actual process restart; the normal and rejected paths were also tried in the browser. [Actual evidence](#actual-check-evidence).
- What's next: teammates cross-review the code and explain their actual decisions. Keep new scope frozen and complete the separate customer conversation without claiming acceptance in advance.

## Improve and Hand Off

- Setup and one repeatable task: [README demo walkthrough](../README.md#demonstrate-the-important-behavior).
- Real peer's GitHub issue: **Pending.**
- Team's useful fix/decision and code link: **Pending.**
- Same peer's retry and observed result: **Pending.**
- Simulated customer acceptance conversation: **Pending**, separate from real peer review and technical checks.
- Each teammate's actual contribution and cross-review: **Pending.**
- Handoff preparation completed: local launchers, setup instructions, a repeatable peer task, checkpoint sections, and a portfolio draft are included. Browser inspection covered desktop and narrow layouts, saved receipts, and keyboard submission. These were AI engineering checks, not a real peer session.
- Next actual task: have a real classmate follow the setup and task below without coaching, record their GitHub issue, make a useful change, and ask the same person to retry.
- Remaining limits: trusted local coordinator only; fictional records; no public volunteer intake, cancellations, scheduling, or external messages.

## Actual check evidence

Run:

```powershell
python -m unittest discover -s tests -v
```

**Recorded execution results — December 9, 2026:** the AI engineering test agent ran the command above on Windows with Python 3.14.3. **All 14 tests passed**, exit code 0, in **3.639 seconds**: 13 store/workflow tests in [test_workflow.py](../tests/test_workflow.py) and one HTTP subprocess test in [test_http.py](../tests/test_http.py). The HTTP test terminated and restarted the real server with the same database. The concurrency check submitted eight confirmations in parallel: exactly two were confirmed and six rejected.

JavaScript syntax verification passed after the final typography/resilience update:

```powershell
node --check static/app.js
```

The AI engineering assistant also exercised the app through the browser using a separate QA database outside the deliverable. The default application database starts fresh. These are executed technical checks, separate from a human peer review or simulated customer acceptance.

The [saved API state snapshot](DEMO-CHECK-SNAPSHOT.json) retains the four fictional browser-QA records: Avery and Casey Confirmed for Pantry packing, Jordan Pending review for that shift, and Morgan Declined for Park cleanup. It records the resulting state; the rejection and restart claims are supported by the browser observations and executed tests described separately below, rather than by the snapshot alone.

| Check group | Evidence/status |
| --- | --- |
| Valid/invalid intake and normalized active duplicates | Automated checks passed. Browser created Demo Avery, Demo Casey, and Demo Jordan for Pantry packing; ` demo avery ` was rejected as a duplicate. A spaces-only label submitted with Enter was rejected and focus returned to the label field. |
| Allowed and terminal-state decisions | Automated checks passed. Browser confirmed Avery and Casey. A Park cleanup request for Morgan was declined; its saved receipt showed Declined and the shift remained at 0/2. |
| Two confirmations and rejected third confirmation | Automated and browser checks passed. Jordan's third confirmation was rejected; the request remained Pending review and Pantry packing remained at 2/2. |
| Direct/repeated/concurrent action protection | Automated checks passed, including direct and terminal actions. Eight parallel confirmations produced exactly two Confirmed records and six rejections. |
| Store and real server restart survival | Store reload and actual HTTP server terminate/restart checks passed using the same database. Browser reload after creating Avery preserved the request. |
| Receipt/detail and queue consistency | HTTP checks passed. In the browser, activating View saved request with Enter opened the matching Pending review receipt; Morgan's receipt reflected the saved Declined state. |
| Browser keyboard, narrow layout, and usable errors | Keyboard receipt access and Enter submission checked. Viewport widths 320, 390, and 1280 had document scroll widths 305, 375, and 1265 respectively, with no horizontal overflow. Desktop 1280 and mobile 320 screenshots were visually inspected. Browser console showed no errors. |

No human review or simulated final acceptance has been completed. These results establish the observed local-demo behavior; they do not certify a public deployment or fill the pending student-contribution fields.

## Real peer task and feedback record

Give a real classmate the setup instructions and this task without coaching: **Create three invented requests for one shift, confirm two, attempt the third, and explain whether the third volunteer has a place.** Ask them to record what happened in a GitHub issue.

| Field | Actual evidence |
| --- | --- |
| Reviewer and session date | Pending |
| Issue URL and observed difficulty | Pending |
| Team decision and useful change | Pending |
| Change/commit or pull-request link | Pending |
| Reviewer retry of the same task | Pending |
| Actual retry result and remaining difficulty | Pending |

Do not fill this table with a simulated classmate, invented issue, or AI-generated observation.

## AI assistance and remaining decisions

The assistant read the prepared scenario and proposed the local Python/SQLite design, implementation, tests, interface, and handoff materials. Students should inspect and run the work, make their own design/revision decisions, and explain those decisions using actual code and evidence.

Pending: team members and collaborator write access, team-authored scope rationale, agreed stories, individual ownership, human cross-review, real peer issue/change/retry, and simulated final acceptance. Preserve the agreed scope during finishing; do not silently introduce later scenario changes.
