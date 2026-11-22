# Worker lifecycle and delivery

Load only when selecting persistent workers, re-baselining, waiting, polling, or recovering a missing receipt.

## Re-baseline persistent workers

Persistence is optional. Long conversations can cause anchoring or model drift,
so it must be justified rather than assumed.

- Default to re-baselining after ten completed reviews per worker.
- A project override may change that number.
- On re-baselining, preserve a concise ledger of unresolved findings and explicit
  prior decisions.
- Do not preserve prose debate, speculative concerns, or repeated code context.
- Apply the worker creation, archive, and duplicate-role rules in
  `reference/COPILOT_ADAPTER.md`.
- Re-baselining is an ordered lifecycle, not an in-place history reset:
  1. Confirm the worker has no active task.
  2. Save the compact ledger and updated worker metadata in the manifest.
  3. Mark the old worker finished.
  4. Archive it according to the lifecycle rule above and verify one replacement
     is permitted.
  5. Create one replacement with the same role and currently selected model plus
     the compact ledger.
- If archival cannot be completed safely, stop and ask the human rather than
  creating a duplicate role or silently abandoning re-baselining.
- Confirm each worker still matches its selected role/personality model and
  effort, or verify its explicit current-session human override. Re-baselining
  must not introduce a silent model substitution.
## Waiting and polling

For iterative debates, also load `reference/DEBATE_CONTINUATION.md`; its
checkpoint and continuation state apply independently of review outcomes.
Prefer completion notifications and yield only after preserving the next action
and verifying a supported wakeup. Never idle-loop or use arbitrary sleep commands.

Worker idleness, message acceptance, and notification delivery are transport
state only. They never establish review completion and cannot close a gate.
Before accepting a result, match its receipt to the active manifest entry and
require the request/session/project/branch/scope fingerprint/round fields to
match. For a Tie-Breaker per-finding outcome, also match the worker role,
finding ID, and severity-specific expected outcome vocabulary. A stale or
mismatched final or per-finding receipt cannot close the gate or dispose the
finding.

If the harness requires polling and a response is currently needed:

1. Use status-only checks where available.
2. Poll once on the configured schedule, defaulting outside Projects to delays
   of 5, 15, 30, and 50 seconds; Project defaults are specified below.
3. Never exceed a 50-second polling interval.
4. Do not retrieve full worker history repeatedly.
5. Treat a worker with no new status, output, or artifact activity for the
   configured stall period as blocked. Default: ten minutes.
6. Report the blocker rather than treating continued silence as approval.
7. Distinguish `awaiting plan approval`, `awaiting user input`, `running`, and
   `completed` states. A reviewer that stops for plan approval did not complete
   the review; redirect it to `interactive` or correct the kickoff mode.

For a Project, absent an explicit polling override, use delays of 5, 5, 10,
10, 10, 30, 30, 30, and 50 seconds, then 50 seconds while required work remains.
Use a host-supported timed pause/wakeup between checks, not a busy loop; bound
it by the stall deadline and preserve checkpoints. If unavailable, report the
missing wakeup capability. When a waiting status is appropriate, output only
`Status [worker] [wait period]`; blockers and final outcomes remain explicit.

When an actively needed correlated receipt is absent, use one bounded delivery
recovery sequence per assignment, persisting its progress across yields:

1. If polling is needed, run the applicable configured sequence once.
2. If the worker is idle or finished and no matching receipt has arrived, send
   at most one compact retransmit request with the original `request_id`,
   assignment/session IDs, project, branch, round, role/model, scope
   fingerprint, and expected outcome vocabulary. Require the original
   substantive result without recomputation or new review work.
3. Run the bounded polling sequence once more if needed.
4. If no matching receipt arrives or retransmission is unavailable, report
   `RESULT_DELIVERY_STALLED` and preserve the manifest, request, assignment,
   status, and retry evidence. Never repeat the sequence for the same assignment
   merely because another notification or resume occurs.

The recovery path must not create or switch workers, consume a debate round,
change a finding, alter a severity, or authorize a commit or push. If the
worker returns a matching correlated final receipt or per-finding terminal
outcome, process it normally. If it returns `RESULT_DELIVERY_STALLED` or an
unmatched receipt, the gate remains open and the human receives a blocker rather
than a review verdict.

For a malformed `request_id` or other correlation field, preserve the original
substantive worker result but do not accept it as gate evidence. Send exactly
one bounded retransmission request containing the original request ID,
assignment ID, session/project/branch, scope fingerprint, round, role/model,
and expected outcome vocabulary. Demand retransmission of the exact prior
substantive result—never recomputation, new findings, or an outcome change.
The worker may correct malformed correlation metadata from the original
assignment; preserve both receipts and do not invent missing fields. A
matching retransmission can then close only that delivery defect; it does not
alter severity or gate policy. A missing or still mismatched retransmission is
`RESULT_DELIVERY_STALLED`, not a substantive review failure, and the final gate
remains `BLOCK`/incomplete.

## Resume checkpoint

A resume uses the original assignment only. Before continuing, match the
saved request/assignment, worker/session, role, round, scope fingerprint,
`packet_id`, packet/evidence hashes, worker name, effective model, model-policy
fingerprint, and compatibility fingerprint; re-hash any referenced evidence.
Matching resume state may continue the saved next action or request one
retransmission of the original result. It must not recompute, replace the
worker, advance a round, or mutate findings, severity, or outcome. A
hash/correlation mismatch invalidates the checkpoint and keeps the gate open.
