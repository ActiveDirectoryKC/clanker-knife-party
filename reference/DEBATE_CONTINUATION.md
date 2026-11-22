# Debate continuation contract

This contract applies to a bounded, iterative debate in any project or
harness. It does not depend on invoking a particular skill. The host must
provide a coordinator capable of persisting state, receiving a completion
notification or checking status, and dispatching the next authorized step.
This document alone cannot create a background process or wake a stopped host.

## Plan and checkpoint

Before dispatch, persist the requested goal, scope and exclusions, acceptance
criteria, iteration limit and allowed early stops, current iteration and
phase, required roles, pending work, and applicable authority and safety
gates. Distinguish an outer iteration from a negotiation round: completing a
review round does not consume all remaining iterations. A requested maximum
is a cap, not evidence that the goal has been achieved; do not stop early
unless the request permits the observed stop condition. Preserve an explicit
human pause or stop.

For each assignment persist a unique request ID, assignment ID when available,
worker/session identity, role, iteration and phase, scope/evidence fingerprint,
expected receipt and outcome vocabulary, and a compact next-action ledger.
Where applicable include project, branch or revision, review round, model,
finding ID and severity. Persist the checkpoint before yielding, dispatching,
or reporting; update it after each accepted receipt and before advancing.
Use durable host-supported state, not an unsaved final message.

A resume uses the saved continuation state, not a fresh request. Require the
same assignment, request, role, phase, scope fingerprint, round, `packet_id`,
and `evidence_hash`; re-hash referenced evidence. Resume may continue the saved
next action or retransmit the original result, but never recompute, replace a
worker, consume a round, or mutate finding evidence, severity, or outcome.

## Continue on every completed turn

Subscribe to completion notifications when supported. A notification,
message admission, worker idleness, or a completed worker turn is a transport
event, not a result or approval. On every completion, wake the coordinator
through the host's supported mechanism, collect the result once, validate its
receipt against the active assignment and process its evidence. Ignore
duplicate or stale events; never advance the same phase twice. If a necessary
result is absent or mismatched, use the bounded recovery below.

After each valid result, update the checkpoint and deterministically choose
the next permitted action: collect other required results, resolve a finding,
run the next authorized phase or iteration, or finalize only when the goal or
an allowed stop condition is actually met. A progress report, worker handoff,
empty response, lack of output, or unchanged status is not a stop condition,
a deadlock, a passing review, or evidence that the iteration cap was reached.
An independent task may continue while another result is pending only if it
does not rely on that result or cross a gate. Do not start a later phase that
requires an incomplete earlier phase.

If work remains and an authorized next action can run, dispatch it without
waiting for another human prompt. If it is already running, retain the
checkpoint and a verified host-supported completion wakeup and, where a stall
deadline applies, a deadline wakeup. If no wakeup or continuation
mechanism is available, report a concrete harness blocker and a resumable
checkpoint; do not claim the workflow is running in the background. Never
promise recovery across a host restart unless the host actually supports it.

## Bounded receipt recovery

Apply one recovery sequence per affected assignment, not a fresh sequence on
every notification or resume. Persist its phase and each attempt, including a
retransmission-intent marker before sending. If send admission is uncertain
after a crash or transport failure, inspect the original worker and saved
state; do not blindly resend or use another transport to bypass the limit.

1. Prefer a completion notification; when status polling is needed, use
   status-only checks on the configured schedule, or delays of 5, 15, 30 and
   50 seconds by default outside Projects, once. The Project default is below.
   Each configured delay is at least 5 seconds,
   at most 50 seconds, and nondecreasing. Do not repeatedly retrieve full
   history or busy-wait. A still-running worker with observed activity remains
   pending; use a supported wakeup and the configured stall deadline rather
   than treating activity as failure.
2. If the worker has finished or is idle and the required receipt is absent or
   mismatched, send at most one retransmission request to that same worker,
   using the original assignment identity and all applicable correlation
   fields. Request the original substantive result, not a new review. A
   malformed receipt may correct its correlation metadata only from the
   original assignment; preserve the substantive result and record both
   versions. If an earlier substantive result is available, compare it with
   the retransmission and reject changes; otherwise accept only a result the
   original worker can substantiate as its original output. Do not fabricate
   missing identity or findings.
3. Use the same bounded status schedule once more as needed. Accept one
   correlated result only if all required identity, scope, phase and outcome
   fields match the active assignment. Record the original and recovery
   evidence; duplicate receipts do not advance work twice.
4. If the receipt remains absent or mismatched, retransmission is unavailable,
   or the worker cannot be safely reached, mark `RESULT_DELIVERY_STALLED` and
   report the exact missing evidence, attempted recovery, remaining work and
   safe next action. Do not create a replacement, recompute the review, consume
   a negotiation round, or infer a verdict in this recovery sequence.

For Project execution, the default status schedule is 5, 5, 10, 10, 10, 30,
30, 30, and 50 seconds, then 50 seconds while required work remains. Use a
host-supported timed pause/wakeup, bounded by the stall deadline. If no such
capability exists, report a resumable blocker. Waiting status output is limited
to `Status [worker] [wait period]`; do not suppress blockers or final outcomes.

An actively running worker that exceeds the configured no-activity stall
deadline is a blocker; the default is ten minutes. If polling or deadline
wakeup is unavailable, report the harness limitation rather than waiting
silently. A pending human question, reserved decision, authorization, explicit
pause, hard deadline, or unavailable required capability is a blocker, not
permission to continue past it. Do not auto-answer a human question or approve
a plan.

## Workflow state and gates

On every yield and final handoff, report exactly one workflow state, separate
from worker verdicts and any existing Owner delivery classification:

- `COMPLETE`: the requested goal or an explicitly allowed terminal stop is
  evidenced, all required work and receipts are accounted for, and applicable
  gates and final delivery are satisfied.
- `INCOMPLETE_WITH_PENDING_WORK`: authorized work remains and the next action
  is running or a verified continuation/wakeup is registered, including a
  deadline wakeup where needed. Identify the iteration, phase, next action,
  and wakeup mechanism.
- `INCOMPLETE_WITH_BLOCKER`: progress cannot safely continue or no verified
  wakeup exists. Identify the blocker, last completed iteration and phase,
  remaining work, preserved checkpoint, and exact action or authority needed.

These states never replace a review outcome or grant authority. Missing or
uncorrelated evidence cannot close a gate. Preserve read-only role limits,
Critical/High disposition and human security authority, and separate
current-session commit and push authorization. A completed iteration does not
authorize a subsequent edit, commit, push, risk acceptance, or merge outside
the approved scope. If an allowed early stop leaves a gate unresolved, report
the blocker rather than `COMPLETE`.

## Artifact and result handoff

Before reporting `COMPLETE`, create or update the exact completion artifact.
Record its specific kind and destination, exact path, SHA-256, and final
revision. Verify that the path resolves, the current bytes match the hash, and
the artifact revision equals the completed scope revision. Deliver the verified
artifact to the Owner or the execution thread and record that destination and
handoff result; a worker result or a message that merely says an artifact is
available is not the handoff.

If a needed credential, destination path, verification capability, or publish
capability is unavailable, record the corresponding capability-specific
blocker and use `INCOMPLETE_WITH_BLOCKER`. A failed requested publish is never
successful completion, even if the artifact was created locally. Do not infer
that a local artifact was published or received.
