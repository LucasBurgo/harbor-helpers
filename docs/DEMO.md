# Harbor Helpers: five-minute local demo

This is a repeatable demonstration to perform. It does not claim that a student has already performed or explained it. Use invented labels only.

**Pending review** means awaiting a coordinator decision and reserves no place; **Confirmed** means one of the shift's two places is allocated in this fictional workflow.

## Start with a fresh store

From the repository folder, choose an unused port and a database filename not already used for a demo:

```powershell
python server.py --port 8766 --db data/final-demo.sqlite3
```

Open `http://127.0.0.1:8766`. If that port is occupied, choose another and preserve it for the restart. Do not remove an existing database to reset it; use a new filename. The expected empty starting state is zero requests and **0/2** confirmed for all three shifts.

## Show the workflow and expected results

| Step | Action | Exact expected result |
| --- | --- | --- |
| 1. Intake | Save `Demo Avery`, `Demo Casey` and `Demo Jordan`, each for **Pantry packing**. | Three different generated IDs; all three **Pending review**. Pantry packing stays **0/2**. Each receipt matches its queue entry. |
| 2. Allocate two places | Confirm Avery, then Casey. | Avery and Casey **Confirmed**; Pantry packing **2/2**. The saved receipt matches the acted-on request, and stale intake feedback does not contradict it. |
| 3. Reject overbooking | Attempt to confirm Jordan. | A capacity rejection; Jordan remains **Pending review**, the displayed receipt is Jordan's, and Pantry packing stays **2/2**. Still three records. |
| 4. Decline | Save `Demo Morgan` for **Park cleanup**, then decline that request. | Morgan **Declined**; Park cleanup stays **0/2**. Four records total. Confirmed and Declined have no permitted next decision in this version. |
| 5. Invalid/duplicate input | Try a spaces-only label with Enter, then try ` demo avery ` for Pantry packing. | Helpful rejection; no added record, changed decision or capacity. The duplicate matches Avery after trimming spaces and ignoring case. Still four records. |
| 6. Restart | Note the four IDs/statuses; stop with Ctrl+C and rerun the **identical command**, then reopen its address. | The same IDs, labels, shifts and statuses remain: Avery/Casey Confirmed, Jordan Pending review, Morgan Declined. Pantry **2/2**, Park **0/2**, Donation sorting **0/2**. |

The [automated checks](../README.md#run-the-checks) also exercise unknown shifts, terminal/direct actions, declined reapplication and competing confirmations. The table above is a browser walkthrough, not a replacement for those checks.

## Close the demonstration

Explain that requesting a shift is not receiving a place. Point to the [issue](https://github.com/LucasBurgo/harbor-helpers/issues/1), [feedback fix](https://github.com/LucasBurgo/harbor-helpers/commit/009f54b1e7203ce722d3c3089097806664e42c84) and [recorded same-task retry](https://github.com/LucasBurgo/harbor-helpers/issues/1#issuecomment-7543010833). Identify what each teammate actually inspected or changed without attributing AI-executed tasks to a person.

Stop the foreground server with Ctrl+C. The demo database remains local and ignored by Git. No volunteer is contacted or booked, and no real event is arranged.
