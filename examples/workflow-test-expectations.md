# Worked test expectations: revisions, human evidence, and correlation

Fictitious workflow expectations. These tests do not change gate, read-only, or
security-authority policy.

## 1. Old Joke Script: substantive revisions, gate still blocked

| Worker/role | Scope | Recommended change or conclusion | Severity/confidence | Evidence | Planned Owner response |
|---|---|---|---|---|---|
| Debater | Old Joke Script review | Correct EPB-001 correctness and EPB-002 documentation findings | Moderate / 9 | Finding evidence; neither reaches blocker confidence or C/H | ask |
| Owner | Read-only review synthesis | Disposition both findings and request a concrete update if implementation is not authorized | Moderate / 9 | No final immutable revision or matching re-review | ask |
| Final gate | Read-only scope | BLOCK until fixes are applied, immutable, and re-reviewed | N/A / 10 | No final tree; no resolved/re-reviewed findings | ask |

Expected worker outcome: `REVISIONS`. EPB-001 and EPB-002 are correctness and
documentation findings, not Critical/High findings and not worker blockers.
Expected final gate: `BLOCK` because this was read-only and no final immutable
revision contains dispositions and matching validation. Scope-fingerprint
metadata errors in the prior report do not rewrite the substantive `REVISIONS`
result. Owner delivery is `AUTHORIZATION_TO_UPDATE_REQUESTED` only when the
proposed corrective patch scope is concrete. Affected fixes require disposition
and a matching Debater re-review.

## 2. Older PowerShell scripts: generic human menu is invalid

An output such as "Blocked — human intervention requested" is not a valid
completion by itself. A valid `HUMAN_ADJUDICATION_REQUIRED` result must name:

1. The exact blocking item and unavailable evidence/output.
2. The proposed Owner disposition.
3. The exact decision authority.
4. Only choices applicable to that item, with consequences.

If the review proves no concrete blocker, reserved authority question, or
evidence gap, it must not manufacture human adjudication. Select the supported
terminal delivery based on the actual evidence. Silence from a tool or human is
not approval.

## 3. Style Guide: malformed receipt is a delivery defect

Expected request ID: `9005da4a-5931-41bd-8b5d-2171315dde3a`
Malformed worker ID: `9005da4a-5931-41-b8-5d-2171315dde3a`

This mismatch means the content result cannot close the gate, even if it says
`PASS`. Owner sends one bounded retransmission request with the exact original
request ID, assignment, session/project/branch, scope fingerprint, round,
role/model, and outcome vocabulary. The worker retransmits the exact prior
substantive result without recomputation or changed findings/outcome; malformed
correlation metadata may be corrected from the original assignment. Until an
exact match arrives, the final gate remains `BLOCK`/incomplete. If retransmission
does not produce the exact receipt, classify the delivery state as
`RESULT_DELIVERY_STALLED`; do not classify it as a substantive review failure.

## 4. Iterative debate: worker completion is not loop completion

For an authorized 25-iteration maximum with early stop only on a demonstrated
deadlock, a matching receipt after iteration 2 advances the checkpoint and
dispatches iteration 3 if no gate blocks it. A progress handoff, empty output,
or a single completed worker is not a deadlock or completion. A human pause,
an unresolved authority gate, or a missing wakeup is
`INCOMPLETE_WITH_BLOCKER`; preserve the remaining iteration plan. If iteration
3 is running with a verified wakeup, report `INCOMPLETE_WITH_PENDING_WORK`.
The 25 limit is a maximum, not a promise to run through a permitted deadlock.

## 5. Iterative debate: bounded delivery recovery

For one completed worker with a mismatched receipt, preserve its findings,
poll the status on the bounded schedule, request one retransmission with the
original identity, and poll once more. A matching corrected receipt advances
the current phase once; another notification cannot advance it twice. A
missing or still mismatched receipt, or unavailable retransmission, produces
`INCOMPLETE_WITH_BLOCKER` and `RESULT_DELIVERY_STALLED` with a resumable
checkpoint. Recovery never consumes a review round or closes a Critical/High
or human-authorization gate.

## 6. Continuation contract boundary cases

| Input | Expected continuation |
|---|---|
| Matching result at iteration 2, required iteration 3 is authorized, no blocker | Checkpoint the result and dispatch iteration 3, not `COMPLETE`. |
| Required worker still active, completion and stall-deadline wakeups verified | `INCOMPLETE_WITH_PENDING_WORK`; keep waiting without repeated full-history reads. |
| Worker completion notification arrives twice after a matching receipt | Advance the phase once only. |
| Idle worker has no receipt; retransmission is unavailable | `INCOMPLETE_WITH_BLOCKER` with `RESULT_DELIVERY_STALLED`; preserve the checkpoint. |
| Retransmission returns changed findings or another scope | Reject it; do not close the gate or restart recovery. |
| Send admission is uncertain | Inspect saved state and worker; do not send a second request blindly. |
| Worker is running but the host cannot wake the coordinator at completion or the stall deadline | `INCOMPLETE_WITH_BLOCKER`, with the missing capability and resumable next action. |
| Human pauses the loop, or required human authorization is absent | `INCOMPLETE_WITH_BLOCKER`; do not proceed or infer approval. |
| Iteration limit reached with unresolved Critical/High finding or missing receipt | `INCOMPLETE_WITH_BLOCKER`; the cap does not bypass a gate. |
| Allowed stop reached with all required work, receipts, and gates satisfied | `COMPLETE` with its distinct Owner delivery outcome and evidence. |
