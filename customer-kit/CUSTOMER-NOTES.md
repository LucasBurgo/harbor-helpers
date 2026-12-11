# Harbor Helpers customer-scope record

This is fictional customer practice, not a real client interview. It is the team's single scope record; no discovery conversation or customer acceptance is invented.

- **Team:** Lucas Burgo and Momo Sacko, confirmed by Lucas on December 10, 2026. Lucas reports Momo's authorization for AI-assisted record help and the professor's permission for AI use.
- **Repository:** [LucasBurgo/harbor-helpers](https://github.com/LucasBurgo/harbor-helpers). Collaborator write access still needs confirmation if Momo is to push.
- **Scenario:** `scenarios/volunteer-coordination.md`; Harbor Helpers and fictional coordinator Luis Rivera. Lucas selected this scenario and authorized the local Option A demo.
- **Current stage:** core workflow implemented and technically checked; AI-assisted review/fix/retry completed. Student explanation, feature/cross-review evidence and simulated final acceptance remain outstanding.
- **Spec and ownership:** [project record](../docs/PROJECT-RECORD.md) and [confirmed roles](../docs/PROJECT-RECORD.md#team-ownership-and-cross-review).

## Discovery and scope

| Item | Recorded state |
| --- | --- |
| Prepared need | Review shift requests without overfilling. Pending review is not a confirmed place or a waitlist promise. |
| Options | A: coordinator-assisted intake in one local workspace. B: separate volunteer intake; public hosting requires tested coordinator permissions and a private queue. |
| Selected scope | Lucas authorized the proposed local Option A demo. The assistant recommended it to keep one stored workflow and avoid adding public access to this version. A team-authored tradeoff explanation is not yet recorded. |
| Four stories | [Intake, review, decision and consistent handoff](../docs/PROJECT-RECORD.md#implemented-stories-and-checks) are implemented and technically checked. Team agreement on wording and simulated customer approval remain unrecorded. |
| States and promises | Pending review → Confirmed or Declined; both destination states terminal. Only Confirmed allocates a place. Each of three fixed synthetic shifts has capacity two. |
| Data rules | Invented labels, 1–40 nonblank characters; normalize surrounding spaces/case for active duplicate checks. Pending and Confirmed are active; Declined permits a later new request. Stored IDs, values, status and counts survive restart. |
| Boundary | Trusted coordinator on `127.0.0.1`; no public intake/accounts, scheduling, cancellations, real contacts, messages, payments, real opportunities or external integrations. |
| Actual roles | Lucas selected/authorized scope, owns and coordinates the repository/record and requested AI-directed finalization. Momo is the consenting AI-assisted review partner and authorized record help. Personal feature work/cross-review is not inferred from consent. |

## Change request and finishing scope

The prepared change is a **filter for one shift or All shifts**, without changing records, capacity, order within a shift or permissions. It has not been introduced in customer mode, agreed or implemented.

During December 10 finalization, the assistant recommends **deferring the unagreed shift filter and freezing new scope** so the checked core workflow can be finished. This is an engineering recommendation, not a customer-reviewed agreement. In the remaining simulated conversation, present that deferral and its reason; record the actual response without inventing a past conversation.

## Technical evidence and conditional assessment

- [Finalization checks](../docs/PROJECT-RECORD.md#actual-check-evidence): December 10, Python 3.12.14, all **14 tests passed in 0.474 seconds**; JavaScript syntax passed. AI-executed Chromium checked intake, duplicate/invalid keyboard rejection, two confirmations and rejected third, decline, receipt consistency, reload/restart and three viewport widths.
- [Review issue #1](https://github.com/LucasBurgo/harbor-helpers/issues/1) led to [fix `009f54b`](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84). The [actual same-task retry and closure](https://github.com/LucasBurgo/harbor-helpers/issues/1#issuecomment-7543010833) checked the cleared stale notice, Brook's Pending review receipt after rejected confirmation, unchanged 2/2 count and identical stored state across restart.
- The [review method](../docs/PEER-REVIEW.md#method-and-attribution) credits AI execution and owner-reported course permission/partner consent. No human task execution, quotation or independent student understanding is inferred.

These checks support the bounded local Option A workflow. They do not establish simulated customer acceptance or complete all course evidence.

## Final customer acceptance: not yet conducted

Use the [five-minute demo](../docs/DEMO.md) and actual [check evidence](../docs/PROJECT-RECORD.md#actual-check-evidence). Show two confirmations, a rejected third at capacity, saved values after restart and the distinction between a request and a confirmed place. Present the shift-filter deferral. Record the demonstrated revision, actual questions/responses, conditional acceptance and remaining gaps.

**Remaining learner evidence:** the members' own rationale and story review; actual feature-specific contributions and teammate cross-review; and this simulated scope/acceptance conversation. Keep these separate from the already completed AI-assisted issue/fix/retry.

