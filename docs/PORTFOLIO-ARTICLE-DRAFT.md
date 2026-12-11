# Harbor Helpers: a request is not a confirmed place

Harbor Helpers is a fictional IS218 Customer Studio scenario. Our team is **Lucas Burgo and Momo Sacko**. The application is a trusted coordinator's local demo, not a live volunteer service.

## The problem and working workflow

Three synthetic shifts have two places each. A coordinator enters an invented volunteer label and shift, finds the saved request in one queue, and confirms or declines it. **Pending review** awaits a decision and reserves no place; **Confirmed** allocates one place. A third confirmation at capacity must fail without changing the pending request or the count.

The browser interface uses a local Python server and SQLite. A stored operation checks the pending state and remaining capacity before changing a request. Queue and receipt use the same saved record, and requests and decisions survive a server restart.

## My contribution and our use of AI

I selected Harbor Helpers, authorized the coordinator-assisted local scope, coordinate the repository and team record, and requested AI-assisted finalization. Momo is my consenting AI-assisted review partner and authorized help with the record. I reported our professor's permission for AI use. These are our confirmed roles; they do not imply that either of us personally wrote the generated code or executed the recorded browser checks.

AI assistance proposed and implemented the Python/SQLite workflow, interface, tests, documentation and feedback fix. The browser review and same-task retry were executed by an AI assistant; a separate AI agent inspected the baseline code and ran checks. Feature-specific personal implementation, inspection and teammate cross-review details have not yet been supplied.

## A design tradeoff

The AI recommendation was local coordinator-assisted intake rather than a separate volunteer-facing portal: it keeps one coherent stored workflow and avoids adding a hosted permission system to this version. Within that scope, the implementation puts decisions in a transactional workflow boundary instead of relying on a disabled button or browser counter. A stale display or direct request cannot bypass the stored capacity check. Eight parallel confirmation attempts in the recorded automated check allocated exactly two places.

That is the technical rationale and observed implementation evidence. It is not presented as a student-authored design explanation or as an experiment that implemented both alternatives. Our own inspection and explanation remain to be recorded.

## Review, improvement and actual evidence

- **Run the app:** [local setup](https://github.com/LucasBurgo/harbor-helpers#run-the-application) and [five-minute demo](DEMO.md). The application is not publicly hosted.
- **Code:** [LucasBurgo/harbor-helpers](https://github.com/LucasBurgo/harbor-helpers).
- **Checks:** the December 10 finalization run passed **14 automated tests** with **Python 3.12.14** in **0.474 seconds**, plus JavaScript syntax verification. Actual Chromium checks confirmed intake/rejections, two confirmations and rejected third, decline, keyboard behavior, identical API state after a real restart, and 1280/390/320 layouts without overflow. [The project record](PROJECT-RECORD.md#actual-check-evidence) distinguishes AI execution, earlier concurrency checks and customer acceptance.
- **Observed problem:** [issue #1](https://github.com/LucasBurgo/harbor-helpers/issues/1) records two actual AI-executed browser findings: a stale Pending review notice after confirmation, and another volunteer's Confirmed receipt remaining selected after a rejected action.
- **Useful change:** [fix `009f54b`](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84) clears stale intake feedback and selects the request whose decision was attempted, including a rejected decision.
- **Same-task retry:** [verified observations and issue closure](https://github.com/LucasBurgo/harbor-helpers/issues/1#issuecomment-7543010833) show Cedar's notice cleared, Brook's rejected confirmation displayed Brook Pending review, and capacity remained 2/2. A real server restart preserved the API state. The [review record](PEER-REVIEW.md#method-and-attribution) credits AI execution and distinguishes our reported permission/consent from human task execution.

## What the evidence shows and what remains

The review demonstrates a concrete engineering lesson: correct stored capacity rules can coexist with misleading interface feedback. Passing the baseline tests did not establish those two visible behaviors; the executed browser task exposed them and the retry checked their correction. This is a conclusion from the recorded evidence, not a claim that either teammate has already explained the code independently.

The recorded evidence supports a local demonstration of the four implemented workflow stories. Customer discovery, team agreement on story wording, personal feature/cross-review evidence, and the simulated final acceptance conversation remain unrecorded. The [customer notes](../customer-kit/CUSTOMER-NOTES.md) keep these distinct from technical checks.

For finishing, the assistant recommends deferring the scenario's unagreed shift-filter change and preserving the checked core workflow. No customer-reviewed change agreement is claimed. The final customer conversation should use the actual successful path, rejected third confirmation and restart evidence.

This version has one trusted local coordinator, synthetic data, and no public intake, accounts, calendars, cancellations, messaging, payments or real opportunities. Public deployment would require tested server-side coordinator permissions and a private queue. No real-client endorsement or full course-completion claim is made.

