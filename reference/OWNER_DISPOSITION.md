# Owner disposition record

Use one row for every Debater blocker and every non-blocking suggestion.

## Scope identity

- Request ID:
- Project/repository:
- Branch:
- Base revision:
- Reviewed revision/tree:
- Current final immutable tree:
- Feature and `Release.Feature.Patch`:
- Review mode:
- Packet/evidence hash:
- Persistence mode/reason:
- Exact worker model/model source:
- Context/output sizing source:
- Human input correlation/ambiguity check:

## Comparison table

Required when comparing versions/items or recommending changes from multiple
worker results. Complete one row per sub-worker or role.

| Worker role | Worker/session name | Session ID | Personality | Model | Effort/size | Scope | Recommended change or conclusion | Severity/confidence | Evidence | Planned Owner response |
|---|---|---|---|---|---|---|---|---|---|---|

For `self-improvement-test`, use:

| Worker role | Worker/session name | Session ID | Personality | Model | Effort/size | Test case/scope | Observed mismatch or conclusion | Proposed skill change | Severity/confidence | Evidence | Planned Owner response |
|---|---|---|---|---|---|---|---|---|---|---|---|

- Test-history/reproducibility references:
- Deduplication summary:
- Skill defect versus harness limitation rationale:
- Proposed self-change files/sections and exclusions:
- Canonical batch receipt IDs:
- No-write before/after fingerprint:
- Optional telemetry or explicit unavailable limitation:

## Owner terminal delivery synthesis

- Candidate outcomes from each worker:
- Comparison summary and conflicts:
- Selected terminal delivery outcome (exactly one):
  `ACTIONABLE_SUGGESTIONS` / `HUMAN_ADJUDICATION_REQUIRED` /
  `AUTHORIZATION_TO_UPDATE_REQUESTED` / `DESIRED_INFORMATION_ACQUIRED`
- Evidence and receipt references:
- Known limitations:

Complete only the field group for the selected outcome:

### `ACTIONABLE_SUGGESTIONS`

| Priority | Evidence-linked suggestion | Why it is the next useful action |
|---:|---|---|

### `HUMAN_ADJUDICATION_REQUIRED`

- Narrow decision question:
- Option A and consequences:
- Option B and consequences:
- Decision authority:
- Evidence:
- Exact blocking item or unavailable evidence/output:
- Proposed Owner disposition:
- Why each listed choice applies to that item:

Do not use a generic "human intervention" menu. If there is no proven blocker,
authority question, or evidence gap, select a different terminal delivery.

### `AUTHORIZATION_TO_UPDATE_REQUESTED`

- Proposed patch scope and exclusions:
- Affected versions/components:
- Evidence:
- Validation plan:
- Explicit request to proceed:
- Confirmed read-only/no self-edit result:

### `DESIRED_INFORMATION_ACQUIRED`

- Information obtained:
- Concise evidence:
- Limitations:

## Findings

| ID | Type | Severity | Disposition | Affected invariant | Safe rationale | Final status/tree | Validation rerun |
|---|---|---|---|---|---|---|---|

Use a safe summary and private `SecurityRisks.md` reference instead of raw
exploit evidence, reproduction steps, vulnerable payloads, or sensitive code
detail. This record is private and must follow the same ignore/secure-location
rule as the risk ledger.

Allowed blocker transitions are:

- `FIXED` — closes the blocker after evidence and final-state validation.
- `ACCEPTED_PENDING_REVIEW` — requires a matching Debater review.
- `REVISED_PENDING_REVIEW` — requires a matching Debater review.
- `OPEN_FOR_ESCALATION` — requires Tie-Breaker or human authority.
- `HUMAN_DEFERRED` — requires a correlated human security receipt.
- `RESOLVED_FALSE_POSITIVE` — requires independent human confirmation.

Non-blocking suggestions use `ACCEPTED`, `FIXED`, `REVISED`, `DEFERRED`, or
`REJECTED` with concise cost/scope rationale.

## Unresolved item

If Owner and Debater remain unresolved, stop the discussion and record:

- One focused Tie-Breaker question:
- Owner position:
- Debater position:
- Invariant:
- Options and consequences:
- Recommended option, if any:
- Validation impact:

Do not mark a blocker closed by narrative alone.
The final Owner disposition is incomplete if it lacks exactly one selected
terminal delivery outcome or if a raw worker gate is used as the delivery.
