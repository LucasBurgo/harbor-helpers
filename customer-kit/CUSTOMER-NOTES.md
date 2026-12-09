# Our simulated customer agreement

This is fictional customer practice, not a real client interview. One file per
team. Replace Pending only after a real team decision or observed result.

- Team members: Pending. Shared repository: [LucasBurgo/harbor-helpers](https://github.com/LucasBurgo/harbor-helpers), currently public. Anyone can read and review the code; teammates need collaborator write access to push changes. Actual ownership and contributions remain Pending.
- Selected scenario file and customer: `scenarios/volunteer-coordination.md`; Harbor Helpers, with fictional coordinator Luis Rivera. Selected by the user in chat.
- Current stage / next conversation: The AI-assisted local coordinator demo is implemented and technically checked. The [AI-assisted review](../docs/PEER-REVIEW.md) issue/fix/retry loop is completed: [issue #1](https://github.com/LucasBurgo/harbor-helpers/issues/1), [fix `009f54b`](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84), and [verified retry/Done closure](https://github.com/LucasBurgo/harbor-helpers/issues/1#issuecomment-7543010833). Customer-role discovery and final acceptance have not been conducted; review scope and record real team decisions next.
- Authoritative spec link: [Project record](../docs/PROJECT-RECORD.md).
- Protected finishing week starts: Pending; check the section schedule.

## Discovery and scope

- Customer need / intended user: Prepared fictional need: a coordinator reviews volunteer shift requests without overfilling a shift. Pending review is not a confirmed place or waitlist promise.
- Two scope options compared: A is coordinator-assisted intake in one workspace; B adds volunteer-facing intake and a receipt, plus tested coordinator permissions if publicly hosted. [Comparison](../docs/PROJECT-RECORD.md#problem-and-scope) was proposed by the assistant; team-authored comparison remains Pending.
- Selected option and our reason / tradeoff: User authorized the proposed local Option A demo after selecting Harbor Helpers. Assistant rationale: a small stored workflow that can be run and demonstrated locally. A student's own reason/tradeoff remains Pending; no learner words have been invented.
- Three to five agreed stories and checks: Four [design proposals](../docs/PROJECT-RECORD.md#proposed-stories-and-checks) guide the implementation. Team review/agreement is Pending. Proposed, implemented, and checked are distinct states.
- Status names, allowed transitions and what each status promises: Scenario rules are Pending review → Confirmed or Pending review → Declined. Both destination states are terminal. Only Confirmed reserves a place; each shift has capacity two. [Data/state rules](../docs/PROJECT-RECORD.md#data-and-state-rules).
- Deferred features / synthetic-data boundary: Public volunteer intake, shift creation, calendars, cancellations/reopening, real contact information, email, reminders, payments, real opportunities, and external integrations are outside this local demo. Use only invented labels and synthetic shifts.
- Assumptions explicitly agreed, with who agreed: User authorized the assistant's local-demo proposal. Fixture labels, architecture, and tests are assistant proposals to inspect; no further customer or team agreements are claimed.
- Open questions: Team members and collaborator write access, team-authored rationale, agreed story wording, and individual owners/reviewers remain Pending. The completed [review record](../docs/PEER-REVIEW.md#method-and-attribution) identifies AI execution and owner-reported course permission/Momo Sacko consent.
- Design/development/QA owners and cross-reviewers: Pending; [team plan](../docs/PROJECT-RECORD.md#team-ownership-and-cross-review).

## Change request: Not introduced

- First working slice and actual check links: Implemented and technically checked on December 9, 2026. All 14 automated tests passed, including real HTTP server restart; browser intake, invalid/duplicate input, queue, and saved receipts were exercised. See [check evidence](../docs/PROJECT-RECORD.md#actual-check-evidence). This is technical evidence, not customer acceptance or a human review.
- Change introduced / team impact estimate: Pending.
- Implement / defer decision and reason: Pending.
- Customer's simulated scope agreement: Pending.
- Change-specific implementation / check evidence: Not introduced or implemented. Core workflow evidence is linked above; no later change is claimed.

## Final acceptance: Pending

- Reviewed revision / reproducible setup: [Fix revision `009f54b`](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84) was actually retried; [shared repository](https://github.com/LucasBurgo/harbor-helpers) and [local setup](../README.md#run-the-application) are available. Simulated final acceptance remains Pending.
- Happy path, rejected action and restart evidence: [Technical evidence recorded](../docs/PROJECT-RECORD.md#actual-check-evidence): two confirmations and rejected third at capacity; browser receipt/status consistency; real server terminate/restart with the same database; eight concurrent confirmations yielded two confirmed and six rejected. All 14 automated tests passed on December 9, 2026. Simulated acceptance remains Pending.
- Simulated customer's acceptance / remaining gaps: Pending.
- AI-assisted review issue, meaningful change and retest: Completed. Actual findings in [issue #1](https://github.com/LucasBurgo/harbor-helpers/issues/1) led to [fix `009f54b`](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84). The AI-executed same-task retry verified cleared stale intake feedback, Brook's Pending review receipt after rejection, unchanged 2/2 capacity, identical API state across an actual server restart, and consistent browser/keyboard results. All 14 post-fix tests passed in 3.109 seconds; JavaScript syntax verification passed. [Retry evidence and Done closure](https://github.com/LucasBurgo/harbor-helpers/issues/1#issuecomment-7543010833). [Method/attribution](../docs/PEER-REVIEW.md); no human execution is claimed.
- Each member's actual contribution and AI/starter help: Pending.

Keep proposed, agreed, implemented and checked distinct. A recorded agreement
is not a passing test. A passing test is not evidence of a real human review.
