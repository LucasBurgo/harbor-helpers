# Harbor Helpers AI-assisted review

**Status:** AI-assisted issue → fix → same-task retry completed. Issue #1 is closed as Done after the verified retry.

- Review date: December 9, 2026.
- Issue: [#1 — executed observations and accepted scope](https://github.com/LucasBurgo/harbor-helpers/issues/1).
- Baseline: [`f3aa619d960b83bc83169e18b9626738d87a5953`](https://github.com/LucasBurgo/harbor-helpers/commit/f3aa619d960b83bc83169e18b9626738d87a5953).
- Fixed and retried revision: [`009f54b1e7203ce722d3c3089097806664e42c84`](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84).
- Verified retry: [issue #1 comment and closure](https://github.com/LucasBurgo/harbor-helpers/issues/1#issuecomment-7543010833).
- Setup: local Python/SQLite application on Windows; [README run instructions](../README.md#run-the-application). All request labels in the review are invented.

## Method and attribution

The project owner reports receiving in-person course permission for AI-executed peer review and Momo Sacko's consent to participate as the review partner. Those permission and consent statements are owner-reported, not independently verified. The browser task was actually executed by the AI engineering assistant, and a separate AI review agent inspected the code and ran the automated checks. No task execution, observations, or quotations are attributed to Momo.

## Task and baseline observations

The task was to create three invented requests for the same shift, confirm two, attempt to confirm the third, and explain the requests' outcomes. The executed browser path used **Review Ash**, **Review Brook**, and **Review Cedar** for Pantry packing.

1. The assistant created all three requests and confirmed Cedar. Cedar's queue row and saved receipt showed **Confirmed**, but the intake notice for that same request ID still said **Pending review** and that no place was reserved.
2. The assistant confirmed Ash, bringing the shift to **2/2** confirmed places.
3. The assistant attempted to confirm Brook. The app correctly rejected the action, left Brook **Pending review**, and kept capacity at **2/2**. However, the saved-receipt panel still showed Ash's **Confirmed** request instead of the request whose action had just failed.

The stored decisions and capacity rule behaved correctly. The two findings concern the consistency and selection of visible feedback: stale status wording could contradict a saved decision, and a rejected action could leave another volunteer's outcome in the receipt panel. These observations were published in issue #1; they are actual AI-executed browser findings rather than hypothetical user quotations.

## Automated baseline checks

The independent AI review agent ran:

```powershell
python -m unittest discover -s tests -v
```

All **14 tests passed**, exit code **0**, in **3.232 seconds**: 13 store tests and one HTTP subprocess test. These cover validation, normalized active duplicates, declined reapplication, terminal decisions, full-capacity rejection, concurrent capacity decisions, persistence, API state/detail, and real server stop/restart with the same database. The eight-confirmation concurrency check allocated exactly two places.

Those passing checks did not cover the two frontend notice/receipt behaviors found in the browser.

## Accepted fix and retry record

| Step | Evidence/status |
| --- | --- |
| Decision | Accept a focused frontend feedback-consistency fix for issue #1. |
| Implemented change | Clear stale intake feedback after a decision and display the acted-on request's saved receipt even when the decision is rejected. The stored status and capacity rules remain intact. |
| Implementation | [Fix commit `009f54b`](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84). |
| Same-task retry | Executed by the AI assistant on December 9, 2026 against the fixed revision, using a fresh review database on local port 8768. |
| Outcome | Both reported feedback cases were corrected in the executed retry; [actual observations and closure](https://github.com/LucasBurgo/harbor-helpers/issues/1#issuecomment-7543010833). |

The assistant repeated the same Ash/Brook/Cedar task. After confirming Cedar, the intake notice was empty and hidden, while Cedar's queue row and saved receipt showed Confirmed. After confirming Ash, attempting to confirm Brook produced a rejection identifying Brook and Pantry packing. The receipt displayed **Brook — Pending review**, and the shift stayed **2/2**, rather than leaving Ash's receipt selected.

The assistant then stopped the server process and relaunched it with the same database. The full `GET /api/state` response was identical before and after restart. Browser reload showed the same three request IDs and statuses. Activating Brook's Confirm action with Enter after restart again showed the consistent rejection, Brook's pending receipt, and unchanged capacity.

Post-fix checks passed: `python -m unittest discover -s tests -v` ran all **14 tests** in **3.109 seconds**, exit code **0**; `node --check static/app.js` also passed. The executed browser retry covers the frontend feedback cases that the baseline automated suite had missed. Issue #1 was closed as **Done** after this evidence was recorded.

Student contributions, teammate cross-review, and the simulated customer's final acceptance remain recorded separately in the [project record](PROJECT-RECORD.md) and [customer notes](../customer-kit/CUSTOMER-NOTES.md).
