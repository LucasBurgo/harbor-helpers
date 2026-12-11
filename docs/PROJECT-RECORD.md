# Harbor Helpers project record

This is the evolving record for a local, fictional volunteer-coordination application. The prepared scenario is a simulation; it is not an interview with a real organization. [Customer notes](../customer-kit/CUSTOMER-NOTES.md) are the single authority for scope decisions and the customer conversation.

Shared code repository: [LucasBurgo/harbor-helpers](https://github.com/LucasBurgo/harbor-helpers). Team members are **Lucas Burgo and Momo Sacko**, confirmed by Lucas on December 10, 2026. The repository is public, so teammates, peer reviewers, the instructor, and anyone else can read and review the code. Teammates need collaborator write access to push changes; feature-specific contributions and cross-review are recorded below as evidence becomes available.

## Problem and scope

Harbor Helpers needs to distinguish a request for a shift from a confirmed place, and prevent its coordinator from filling more than two places per shift. The user selected this scenario and authorized the proposed local coordinator-assisted demo. The team still needs to review the design and provide its own tradeoff explanation.

| Option | Benefit | Additional responsibility | Current selection |
| --- | --- | --- | --- |
| A: coordinator-assisted intake | One local coordinator enters and decides requests in one workspace | Coordinator performs intake | Authorized local-demo proposal |
| B: volunteer intake | Volunteers enter their own requests | Separate intake/receipt experience; hosted queue and decisions require tested server permissions | Outside this version |

The AI recommendation was Option A because it gives a small, demonstrable stored workflow. **Team-authored reason and comparison: Pending.** This statement is not a substitute for that explanation.

## Implemented stories and checks

The application implements these four scenario-derived stories. Technical evidence is linked below; student agreement on the wording and simulated customer approval remain unrecorded.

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

**Implemented AI design:** centralize validation and decisions in a store/service boundary. For a confirmation, perform the pending-state check, persisted capacity check, and update as one transaction. Derive counts from Confirmed records. This keeps the UI and direct API actions subject to the same rules.

**Simpler alternative considered by the AI assistant:** disable Confirm when the displayed count is two and update browser state. This is shorter, but displayed counts can be stale, direct requests bypass buttons, and browser state alone cannot preserve the workflow across a server restart. The meaningful comparison is correctness under direct/repeated/concurrent actions, not the number of classes.

**Observed comparison and limit:** recorded direct, repeated and concurrent-action checks exercise the implemented boundary; the eight-confirmation check allocated exactly two places. The UI-only alternative was considered by the AI assistant, not implemented as a second experiment. Team inspection and its own explanation remain to be recorded.

## Team ownership and cross-review

Lucas confirmed the two-person team and Momo's authorization to help maintain this record with AI assistance. Lucas reports the professor permitted AI use. AI-assisted work is credited explicitly; using AI does not imply that either member manually authored the generated implementation or personally executed an automated check.

| Team member | Confirmed role or contribution | Evidence and execution | Detail still needed |
| --- | --- | --- | --- |
| **Lucas Burgo** | Repository owner; selected Harbor Helpers and authorized the coordinator-assisted local demo; coordinates this team record and requested AI-directed finalization. | [Repository](https://github.com/LucasBurgo/harbor-helpers), [scope record](../customer-kit/CUSTOMER-NOTES.md#discovery-and-scope), and Lucas's confirmed team information. Implementation, tests, and the recorded review/fix/retry used AI assistance. | The particular code, design decision, or app behavior Lucas personally inspected, changed, or checked, and the teammate change he reviewed. |
| **Momo Sacko** | Team member and consenting partner for the AI-assisted review; authorized Lucas to help complete the team record with AI. | [Issue #1](https://github.com/LucasBurgo/harbor-helpers/issues/1) and [review attribution](PEER-REVIEW.md#method-and-attribution). The AI assistant executed the recorded browser review and retry on the partner's behalf. | Any feature-specific design, implementation, inspection, or check Momo actually performed, plus the teammate change he reviewed. No personal task execution or quotation is attributed to him without that information. |

The implementation, automated tests, feedback-consistency fix, and technical retry are existing AI-assisted project evidence. Feature ownership and teammate cross-review for intake/validation, queue/storage and integration/handoff have not been supplied; the confirmed roles above do not fill those gaps.

## First Working Slice

- Demonstrated on December 9, 2026: a valid request became a stored Pending review record in the coordinator queue; invalid input and a normalized active duplicate were rejected. Browser reload preserved a saved request; the HTTP subprocess test verified a real server stop/restart with the same database.
- App/setup: [README](../README.md#run-the-application).
- Relevant implementation: [server.py](../server.py), [interface](../static/index.html).
- Actual checks: [check evidence](#actual-check-evidence).
- AI-assisted review completed: [issue #1](https://github.com/LucasBurgo/harbor-helpers/issues/1), [fix `009f54b`](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84), and [verified retry/closure](https://github.com/LucasBurgo/harbor-helpers/issues/1#issuecomment-7543010833). [Method and evidence](PEER-REVIEW.md) identify AI execution and owner-reported permission/consent.
- Feature-specific contribution evidence: **Pending.** Confirmed team roles are recorded in the ownership section above.
- What changed: the AI-assisted intake, stored queue, receipt, and validation were implemented.
- What checked: automated intake/duplicate/persistence checks passed; browser checks confirmed the saved receipt and usable invalid-label feedback. [Actual evidence](#actual-check-evidence).
- What's next: team members inspect the implementation and completed review evidence, record their own work, and explain what they kept or changed.

## Integrated Build

- Initial checks on December 9, 2026 demonstrated correct stored decisions and capacity: two Pantry packing requests were confirmed; a third confirmation was rejected while the count remained 2/2 and the request remained Pending review. A declined Park cleanup request left that shift at 0/2. Subsequent [AI-assisted review](PEER-REVIEW.md) found two visible notice/receipt consistency issues on baseline `f3aa619`; [fix `009f54b`](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84) corrected both in the executed same-task retry.
- Actual checks: [check evidence](#actual-check-evidence).
- Simulated customer change: the kit's **shift filter is not introduced, agreed or implemented**. During December 10 finalization, the assistant recommends deferral and freezes new scope so the checked workflow can be finished. This engineering recommendation still needs customer review; no change conversation or customer agreement is invented.
- Teammate cross-review: **Pending.** The separate AI-assisted review loop is completed in [issue #1](https://github.com/LucasBurgo/harbor-helpers/issues/1), with a linked fix and [verified same-task retry](https://github.com/LucasBurgo/harbor-helpers/issues/1#issuecomment-7543010833).
- What changed: the AI-assisted decision workflow, transactional capacity boundary, and stored outcome were integrated with the interface.
- What checked: 14 automated tests passed, including terminal/direct actions, concurrent confirmations, and actual process restart; the normal and rejected paths were also tried in the browser. [Actual evidence](#actual-check-evidence).
- What's next: teammates cross-review the code and explain their actual decisions. Keep new scope frozen and complete the separate customer conversation without claiming acceptance in advance.

## Improve and Hand Off

- Setup and one repeatable task: [five-minute demonstration with exact outcomes](DEMO.md) and [README setup](../README.md#run-the-application).
- AI-assisted review issue: [#1](https://github.com/LucasBurgo/harbor-helpers/issues/1), closed as Done after the verified retry; [execution method and baseline findings](PEER-REVIEW.md).
- Useful fix: [commit `009f54b`](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84) clears stale intake feedback and keeps the saved receipt on the acted-on request, including rejected decisions.
- Same-task retry: actually executed by the AI assistant on the fixed revision. Cedar's confirmation cleared the stale notice; Brook's full-capacity rejection displayed Brook's Pending review receipt and retained 2/2 capacity. [Observed retry and closure](https://github.com/LucasBurgo/harbor-helpers/issues/1#issuecomment-7543010833).
- Simulated customer acceptance conversation: **Pending**, separate from real peer review and technical checks.
- Feature-specific contribution and teammate cross-review evidence: **Pending.** Confirmed team roles and AI-assisted review attribution are recorded above.
- Handoff preparation completed: local launchers, setup instructions, a repeatable review task, checkpoint sections, and a portfolio draft are included. Initial AI engineering checks covered desktop and narrow layouts, saved receipts, and keyboard submission; the later AI-assisted review surfaced the feedback issues recorded in issue #1.
- Completed handoff check: the AI assistant stopped/relaunched the server with the same review database; the full API state response was identical, browser reload preserved the same IDs/statuses, and keyboard retry of Brook's confirmation remained consistent. Next: team members record their own contributions and complete the separate simulated customer acceptance conversation.
- Remaining limits: trusted local coordinator only; fictional records; no public volunteer intake, cancellations, scheduling, or external messages.

## Actual check evidence

### Finalization checks — December 10, 2026

The AI engineering assistant ran all **14 tests** with **Python 3.12.14**: **PASS**, **0.474 seconds**. `node --check static/app.js` also passed. Actual Chromium execution created three Pantry packing requests, confirmed two, and rejected the third while Jordan's receipt/queue remained Pending review and capacity stayed 2/2. Normalized duplicate and spaces-only keyboard submissions added no record; Morgan's Park cleanup request became Declined at 0/2.

Browser reload and an actual server stop/restart with the same database preserved identical full API state. Keyboard retry of the full-capacity action retained the correct rejection and receipt. Widths **1280, 390 and 320** had no horizontal overflow. There were no JavaScript runtime errors, failed requests or unexpected console errors; the three expected HTTP 409 rejections were observed. These are executed AI technical checks, not student play, human peer execution or simulated customer acceptance.

### Earlier implementation and review evidence — December 9, 2026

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
| Receipt/detail and queue consistency | Initial receipt checks passed; the later review exposed stale intake feedback and another request's receipt after rejection. Fix `009f54b` was verified by repeating the same task: Cedar's stale notice cleared, and rejected Brook displayed Brook's Pending review receipt with capacity still 2/2. |
| Browser keyboard, narrow layout, and usable errors | Keyboard receipt access and Enter submission checked. Viewport widths 320, 390, and 1280 had document scroll widths 305, 375, and 1265 respectively, with no horizontal overflow. Desktop 1280 and mobile 320 screenshots were visually inspected. Browser console showed no errors. |

The later independent AI review-agent run on baseline `f3aa619` also passed all 14 tests, exit code 0, in **3.232 seconds**. The executed browser review exposed two feedback-consistency cases outside that automated coverage. After [fix `009f54b`](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84), the AI assistant executed the same task again and verified both corrections, an actual server stop/restart with identical API state, browser reload, and keyboard rejection feedback. The post-fix automated run passed all **14 tests** in **3.109 seconds**, exit code **0**; `node --check static/app.js` passed. [The review record](PEER-REVIEW.md) and [issue comment](https://github.com/LucasBurgo/harbor-helpers/issues/1#issuecomment-7543010833) contain the completed method/findings/fix/retry chain. Student contributions and simulated final acceptance remain separate.

## AI-assisted review and retry record

Review task: **Create three invented requests for one shift, confirm two, attempt the third, and explain the requests' outcomes.** Baseline browser execution used Review Ash, Review Brook, and Review Cedar. [Full method and evidence](PEER-REVIEW.md).

| Field | Actual evidence |
| --- | --- |
| Partner, executor, and date | Momo Sacko is the owner-reported consenting partner; AI assistant executed the browser task on December 9, 2026. A separate AI review agent ran checks and inspected code. |
| Issue URL and observed difficulty | [Issue #1](https://github.com/LucasBurgo/harbor-helpers/issues/1): confirmed Cedar retained a pending/no-place intake notice; rejected Brook left Ash's confirmed receipt selected. |
| Accepted decision and useful change | Fixed stale status feedback and selected the request whose decision was attempted. |
| Change/commit or pull-request link | [Commit `009f54b`](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84). |
| Same-task retry | AI assistant repeated Ash/Brook/Cedar on the fixed revision in a fresh local database, then stopped/restarted with that same database. |
| Actual retry result | Cedar's notice cleared after confirmation; Brook's rejected confirmation showed Brook Pending review and 2/2 capacity. Full API state matched across restart; browser IDs/statuses and keyboard feedback remained consistent. [Verified comment and Done closure](https://github.com/LucasBurgo/harbor-helpers/issues/1#issuecomment-7543010833). |

## Final engineering assessment

The recorded evidence supports the **local Option A core workflow** at the checked revision: validated intake, consistent stored queue/detail, two-place capacity decisions, forbidden-action rejection, and persistence across restart. The review found a real feedback gap beyond the passing baseline tests; fix `009f54b` and the executed retry address that gap. This is a conditional engineering assessment for the bounded local demo, not simulated customer acceptance or a claim that all course requirements are met.

New scope is frozen. The unagreed shift filter is deferred for this finalization on the assistant's recommendation; customer-reviewed agreement remains outstanding. Public hosting, public intake and real volunteer operations remain outside scope.

## Final outstanding items

1. Lucas and Momo record their own scope/design explanation, actual feature-specific inspection or implementation, and teammate cross-review with evidence. Their confirmed coordination/consent roles do not establish personal coding or understanding.
2. Complete the separate simulated customer conversation using the implemented stories, success/rejection/restart evidence and shift-filter deferral; record conditional acceptance and any gaps without inventing a prior discovery conversation.
3. Confirm collaborator write access if Momo needs to push. The AI-assisted review/fix/retry is already recorded; permission and partner consent are owner-reported, and human task execution is not implied.

## AI assistance

The assistant read the prepared scenario and proposed the local Python/SQLite design, implementation, tests, interface, and handoff materials. Students should inspect and run the work, make their own design/revision decisions, and explain those decisions using actual code and evidence.

The AI-assisted review issue/fix/retry loop is completed in issue #1. Team membership is confirmed as Lucas Burgo and Momo Sacko. The remaining learner evidence is listed above; no transcript or additional reflection document is required.
