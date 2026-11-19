# Clanker Knife Party review record

Formal workflow alias: Adversarial review.

## Identity and scope

- Skill version: 0.5.3
- Review mode: light-commit / full-final / security-specialist / tie-breaker /
  self-improvement-test
- Review request ID:
- Assignment ID:
- Worker session ID:
- Worker role/model:
- Project/repository:
- Branch:
- Decision or Feature:
- Base revision:
- Reviewed revision/tree:
- Final immutable revision/tree:
- Review-scope fingerprint:
- Packet ID/evidence hash:
- Input/output budget and override reason:
- Persistence mode/reason:
- Review depth: light / full / final gate
- Round:
- Comparison required: yes / no
- Exact worker model/model source:
- Context/output sizing source:
- Human input/agent-question correlation result:
- Terminal delivery outcome vocabulary:
  `ACTIONABLE_SUGGESTIONS` / `HUMAN_ADJUDICATION_REQUIRED` /
  `AUTHORIZATION_TO_UPDATE_REQUESTED` / `DESIRED_INFORMATION_ACQUIRED`
- Usage telemetry available: yes / no
- Telemetry source and input/output/token/cost observations:
- Telemetry limitations (when unavailable):

## Context optimization evidence

For self-improvement records, include `contextOptimization` in the canonical
JSON record and report one row for each mode:

| Mode | Model-context files/bytes/lines | Validation-only files/bytes/lines | Baseline bytes/lines | Current bytes/lines | Telemetry/limitation |
|---|---|---|---|---|---|
| `light-commit` |  |  |  |  |  |
| `full-final` |  |  |  |  |  |
| `final-gate` |  |  |  |  |  |

List exact files and count schema/record templates only when loaded for that
mode. Keep variable diff/evidence size separate from fixed references.

## Provenance

- Source package/repository:
- Source revision/date:
- Source scope:
- Transformation summary:
- Intentional exclusions:
- Authority configuration source/revision hash:
- Authority mapping approval event:
- Implementation authorization (when applying a skill self-change):
  - Authorization ID:
  - Authenticated identity:
  - Current session ID and user-event ID:
  - Exact approved scope and SHA-256 scope hash:
  - Approved `Release.Feature.Patch`:
  - Approval-text hash and timestamp:
  - Commit authorized by this receipt: **no**
  - Push authorized by this receipt: **no**

## Participants and authority

- Owner/session:
- Debater/session/model:
- Tie-Breaker/session/model (if required):
- Helper/session/model (if used):
- Human Tie-Breaker and authority:
- Human security authority:
- Human input preserved verbatim:
- Ordered agent questions:
- Input/agent-question source event and scope:
- Ambiguity status and required clarification:
- Model override approval ID/reason, if any:
- Matching structured model override decision ID, if any:

## Worker delivery candidates

Every ballot/result row must identify the worker and execution context. Normalize
an unused personality to `baseline` (`fuck_off` to `fuckoff`); record the model
when exposed, or `not_exposed`, and effort/size when exposed, or `null`.

| Worker role | Worker/session name | Session ID | Personality | Model | Effort/size | Receipt/result | Recommended terminal delivery outcome | Evidence |
|---|---|---|---|---|---|---|---|---|

## Self-improvement test results

| Case ID/title | Tested scope/fingerprint | Expected | Actual/evidence | Classification | Test-history reference |
|---|---|---|---|---|---|

| Deduplicated recommendation | Affected skill files/sections | Severity/confidence | Validation plan | Supporting cases |
|---|---|---|---|---|

## Self-improvement batch history

| Batch | Seed/PRF input | Persisted size sequence | Selected case IDs | Before/after no-write fingerprint | Optimization receipt | Telemetry |
|---:|---|---|---|---|---|---|

Also record worker role/name, session ID, normalized personality, model,
effort/size, context/output sizing, and whether each batch is a normal 3-5 case
batch or an explained remainder. The final semantic check
must compare before/after fingerprints exactly; differing values cannot have
`noWriteComplete=true` or `noWriteTargetDelta=none`.

Every case must appear once per cycle unless a concrete retry receipt explains
the exception. Batch request, assignment, number, size, scope, model/sizing,
selected cases, and processed ledger must match the persisted cycle plan.

## Comparison synthesis

Required for version/item comparisons and multi-result change recommendations.

| Worker role | Worker/session name | Session ID | Personality | Model | Effort/size | Scope | Recommended change or conclusion | Severity/confidence | Evidence | Planned Owner response |
|---|---|---|---|---|---|---|---|---|---|---|---|

For self-improvement tests, use:

| Worker role | Worker/session name | Session ID | Personality | Model | Effort/size | Test case/scope | Observed mismatch or conclusion | Proposed skill change | Severity/confidence | Evidence | Planned Owner response |
|---|---|---|---|---|---|---|---|---|---|---|---|

Planned response: accept / fix / ask / adjudicate / defer. Defer only where
existing policy permits it; never for unresolved Critical or High findings.

## Debater result

- Outcome: PASS / BLOCK / REVISIONS
- Confidence: /10
- Strongest argument for:
- Strongest argument against:
- Blocked by correlation or evidence mismatch: yes / no

## Blockers

| ID | Invariant | Severity | Confidence | Safe summary | Owner disposition | Private ledger reference |
|---|---|---|---:|---|---|---|

Committed records must not contain exploit details, sensitive evidence, raw
impact, or instructions for reproducing the vulnerability. Store those only in
the private `SecurityRisks.md` entry.

For a `HUMAN_DEFERRED` or `RESOLVED_FALSE_POSITIVE` blocker, record the
corresponding human decision ID. The final record is incomplete until that ID
resolves to exactly one matching authority receipt.

## Non-blocking suggestions

| ID | Suggestion | Disposition | Rationale | Follow-up target |
|---|---|---|---|---|

Every blocker and non-blocking suggestion must have a disposition. Blockers use
`FIXED`, `ACCEPTED_PENDING_REVIEW`, `REVISED_PENDING_REVIEW`,
`OPEN_FOR_ESCALATION`, `HUMAN_DEFERRED`, or `RESOLVED_FALSE_POSITIVE`.
Non-blocking suggestions use `ACCEPTED`, `FIXED`, `REVISED`, `DEFERRED`, or
`REJECTED`.

## Native-alternative assessment

Applicable: yes / no

1. Supported native mechanism considered:
2. Exact native gap:
3. Measurable advantage of custom behavior:
4. Correctness, security, lifecycle, maintenance, testability, packaging,
   operator, compatibility, and failure comparison:
5. Smallest sufficient design:

## Tie-Breaker or human escalation

- Required: yes / no
- Per-finding Tie-Breaker decisions:

| Finding ID | AI outcome | Receipt ID/fingerprint | Human decision ID | Status |
|---|---|---|---|---|

For each finding, record the complete receipt fields required by the schema:
request ID, assignment ID, session ID, worker role/model, project, branch,
scope fingerprint, finding ID, round, expected outcome vocabulary, and outcome.

- Decision authority:
- Authority configuration source kind:
- Authority configuration revision hash:
- Authority mapping approval event:
- Human decision ID:
- Human decision source session/event:
- Scope/revision fingerprint:
- Approval text hash:
- Approval timestamp:
- Target `Release.Feature.Patch`:
- Residual-risk deferral approved: yes / no
- Push separately authorized: yes / no
- Decision rationale:
- Residual risk:
- Current-session approval confirmed: yes / no

## Security ledger

- `SecurityRisks.md` entry/reference:
- Critical/High disposition:
- Human security approver:
- `HUMAN_DEFERRED` or `RESOLVED_FALSE_POSITIVE` evidence:

Do not copy vulnerability details into a committed review record. Reference the
private ignored ledger entry instead.

## Validation

| Validation | Exact command | Result/exit code | Final revision covered | Limitations |
|---|---|---|---|---|
| Build |  |  |  |  |
| Focused tests |  |  |  |  |
| Full tests |  |  |  |  |
| Security checks |  |  |  |  |
| Publish/smoke |  |  |  |  |

## Delivery

- Final gate: PASS / BLOCK
- Push explicitly authorized in current session: yes / no
- Rollback material verified: yes / no
- Review record complete: yes / no
- Pre-delivery hygiene complete: yes / no
- Owner disposition artifact path/hash/revision:
- Provenance artifact path/hash/revision:
- Hash algorithm: SHA-256
- Provenance record complete: yes / no
- Follow-up record:
- Owner terminal delivery classification (exactly one):
  `ACTIONABLE_SUGGESTIONS` / `HUMAN_ADJUDICATION_REQUIRED` /
  `AUTHORIZATION_TO_UPDATE_REQUESTED` / `DESIRED_INFORMATION_ACQUIRED`
- Owner comparison/synthesis evidence:
- Known limitations:
- Prioritized actionable suggestions, or narrow human question/options, or
  proposed patch scope and authorization request, or acquired-information
  confirmation:

## Artifact handoff

Every completed record identifies and verifies the exact completion artifact.
Do not treat a worker receipt or a publish attempt as the artifact handoff.

- Artifact kind (one exact kind):
- Exact custom artifact kind when kind is `other`:
- Artifact destination type:
- Artifact destination reference:
- Artifact path:
- SHA-256 of artifact bytes:
- Artifact revision (must equal `scope.finalRevision`):
- Change before completion: created / updated
- Path/hash/revision verification: verified / blocked
- Owner or execution-thread recipient/reference:
- Handoff status: delivered / blocked
- Publish status: not_requested / published / failed
- Capability-specific blocker (missing credential/path/verification/publish/handoff), if any:

For a completed artifact, verify that the path exists, recompute its SHA-256,
resolve relative paths from the record's directory, require a
`workspace-path` destination to resolve to that exact path, and match the
recorded revision to the final scope revision. A required
credential, path, verification, handoff, or publish capability that is
unavailable is a blocker. A failed requested publish cannot accompany a
success-shaped terminal delivery or `finalGate.outcome=PASS`. Run
`python -B reference/validate_artifact_handoff.py <record.json>` for
deterministic path/hash/revision and failure-state validation.

For `light-commit` PASS with no findings and no security trigger, the canonical
record may stop after the compact receipt, immutable evidence hash, validation,
C/H status (`none`), and final outcome. Generate this Markdown only on request.
Every compact or full record must still include one Owner terminal delivery
classification with its required evidence; a raw worker gate alone is
incomplete.
