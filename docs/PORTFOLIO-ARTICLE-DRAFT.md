# Harbor Helpers: keeping volunteer requests and confirmed places distinct

**Draft to personalize before publishing.** Replace bracketed fields with actual work and links. Harbor Helpers and its records are fictional; the customer comes from the IS218 simulation kit.

## The problem

Harbor Helpers' prepared scenario describes a coordinator who needs to review volunteer shift requests without overbooking. Each of three synthetic shifts has two places. A request must remain clearly different from a confirmed place.

## What we built

The local demo uses coordinator-assisted intake: enter an invented volunteer label and shift, find the saved request in a queue, and confirm or decline it. Pending review reserves no place. A third confirmation for a full shift must be rejected while preserving its pending state and the confirmed count.

The implementation uses a browser interface, a local Python server, and SQLite. Status and capacity decisions are handled in a central stored workflow operation, so the same rules apply to the interface and direct requests. The December 9, 2026 automated checks verified saved requests and decisions across an actual server stop/restart with the same database. All 14 tests passed; [the project record](PROJECT-RECORD.md#actual-check-evidence) separates technical checks, the subsequent AI-assisted review, and pending personal contributions.

## My contribution

- **I personally designed or implemented:** [specific feature or decision; code/change link].
- **I reviewed a teammate's change:** [teammate, change link, what I checked, and finding].
- **I tested:** [actual action, expected result, observed result, test/evidence link].
- **A tradeoff I can explain:** [your reason for the selected scope or design and an alternative you considered].

Do not claim AI-generated code as work you personally authored. Describe how you inspected, changed, integrated, or tested it.

## Evidence and improvement

- **Working app / setup:** [Local demo setup instructions](https://github.com/LucasBurgo/harbor-helpers#run-the-application), readable in the public repository. The application runs locally; it is not publicly deployed.
- **Code:** [LucasBurgo/harbor-helpers](https://github.com/LucasBurgo/harbor-helpers), public for anyone to read and review. Teammates need collaborator write access to push changes; personal contributions must still be recorded above.
- **Technical checks:** [recorded test results, full-capacity rejection, and restart evidence](PROJECT-RECORD.md#actual-check-evidence). Add links to evidence retained in your team's repository when publishing.
- **AI-assisted review issue:** [#1](https://github.com/LucasBurgo/harbor-helpers/issues/1). Actual browser execution found a stale Pending review intake notice after confirming that request, and a different volunteer's Confirmed receipt remaining visible after a full-capacity rejection.
- **Useful change:** [fix `009f54b`](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84) clears stale intake feedback and selects the acted-on request's receipt even when a decision is rejected.
- **Same-task retry:** [executed observations and issue closure](https://github.com/LucasBurgo/harbor-helpers/issues/1#issuecomment-7543010833). The AI assistant repeated the same task: Cedar's stale notice cleared after confirmation; Brook's rejected confirmation displayed Brook Pending review with capacity still 2/2. Actual server stop/restart preserved the full API state, and the browser and keyboard retry remained consistent. [Full review record](PEER-REVIEW.md#accepted-fix-and-retry-record).

The browser review and same-task retry were executed by an AI assistant, and a separate AI agent inspected the baseline code and ran its automated checks. All 14 post-fix tests passed in 3.109 seconds, and JavaScript syntax verification passed. The project owner reports in-person course permission for this method and Momo Sacko's consent as the review partner; no human task execution or quotations are claimed. The AI-assisted issue/fix/retry loop is completed; personal contribution fields above still need actual student evidence. [Method and evidence](PEER-REVIEW.md).

The simulated customer conversation is recorded separately in `customer-kit/CUSTOMER-NOTES.md`. Its scope feedback and final acceptance remain separate from the executed review and technical checks.

## AI help and limits

An AI assistant proposed and generated the starter implementation, tests, interface, and documentation from the prepared scenario. [Explain what you verified, changed, rejected, or learned.] The demo is for one trusted coordinator on the local machine. Public deployment would require coordinator sign-in, server-side permissions, and a private queue. Scheduling, real volunteer contacts, messaging, payments, and cancellations are outside this version.

## What I learned

[Explain one concrete lesson using a request, code change, issue, or test you can demonstrate.]
