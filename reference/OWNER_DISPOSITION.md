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
