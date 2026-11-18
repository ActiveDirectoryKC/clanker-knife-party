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
terminal receipt without recomputation or changed findings/outcome. Until an
exact match arrives, the final gate remains `BLOCK`/incomplete. If retransmission
does not produce the exact receipt, classify the delivery state as
`RESULT_DELIVERY_STALLED`; do not classify it as a substantive review failure.
