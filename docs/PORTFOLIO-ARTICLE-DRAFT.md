# Harbor Helpers: keeping volunteer requests and confirmed places distinct

**Draft to personalize before publishing.** Replace bracketed fields with actual work and links. Harbor Helpers and its records are fictional; the customer comes from the IS218 simulation kit.

## The problem

Harbor Helpers' prepared scenario describes a coordinator who needs to review volunteer shift requests without overbooking. Each of three synthetic shifts has two places. A request must remain clearly different from a confirmed place.

## What we built

The local demo uses coordinator-assisted intake: enter an invented volunteer label and shift, find the saved request in a queue, and confirm or decline it. Pending review reserves no place. A third confirmation for a full shift must be rejected while preserving its pending state and the confirmed count.

The implementation uses a browser interface, a local Python server, and SQLite. Status and capacity decisions are handled in a central stored workflow operation, so the same rules apply to the interface and direct requests. The December 9, 2026 automated checks verified saved requests and decisions across an actual server stop/restart with the same database. All 14 tests passed; [the project record](PROJECT-RECORD.md#actual-check-evidence) separates these AI engineering checks from pending human feedback and personal contributions.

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
- **Real peer's issue:** [GitHub issue URL and their observed difficulty].
- **Our useful change:** [what changed and code/PR link].
- **Peer's retry:** [same task, actual result, and evidence link].

The simulated customer conversation is recorded separately in `customer-kit/CUSTOMER-NOTES.md`. Its scope feedback does not replace a real classmate's review or an executed technical check.

## AI help and limits

An AI assistant proposed and generated the starter implementation, tests, interface, and documentation from the prepared scenario. [Explain what you verified, changed, rejected, or learned.] The demo is for one trusted coordinator on the local machine. Public deployment would require coordinator sign-in, server-side permissions, and a private queue. Scheduling, real volunteer contacts, messaging, payments, and cancellations are outside this version.

## What I learned

[Explain one concrete lesson using a request, code change, issue, or test you can demonstrate.]
