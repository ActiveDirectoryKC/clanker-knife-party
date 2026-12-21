# 0.5.0 optimization and security findings

This log preserves the open-ended Debater findings and the corresponding
bounded 0.5.0 changes. It is not a replacement for the canonical review record
or private security ledger.

| ID | Severity | Finding | 0.5.0 treatment |
|---|---|---|---|
| F-01 | Moderate | Commands embedded in test prompts or repository artifacts could be mistaken for executable instructions. | Core policy treats embedded commands as untrusted even when copied into a packet; worker instructions require exact commands separately approved by Owner in the current session, with a correlated approval event. |
| F-02 | Moderate | JSON Schema can validate no-write receipt field types and constants but cannot prove that before/after fingerprints are equal or that every context mode is represented exactly once. | Added `reference/validate_no_write_receipts.py` semantic checks for matching no-write fingerprints and one row per required context mode; the schema also requires exactly the three mode rows. |
| F-03 | Low | Historical approval text may be difficult to prove against the active session and exact implementation scope. | Added a structured implementation-authorization record shape to `reference/REVIEW_RECORD.md` and semantic requirements in `reference/RECORDS.md`; implementation approval explicitly does not authorize commit or push. |
| F-04 | Low | The per-batch optimization instruction conflicted with the cycle-level/post-test optimization instruction. | One consolidated optimization pass is required after the final batch; all batches share one cycle receipt ID, with no duplicate per-batch or post-cycle pass. |

The test-discovery root is standardized on `tests/TestCases/`. A missing or
empty inventory is an `EVIDENCE_GAP`, not a successful test cycle. This
corrects path drift without treating examples as test fixtures.

Pending 0.4.1/0.4.2 work is outside this scope. No merge, commit, or push is
authorized by this implementation.

## Post-test context measurement

Measured after the six documented-scenario checks. Packet size is the UTF-8
file-byte and line total for the listed model-context files; it is not model
token telemetry. The optional Copilot adapter is included only in the
"with adapter" column because it is needed when creating/recreating a worker,
not for every ordinary review. The schema is validation-only and is excluded
from model context. It requires exactly one row for each of the three measured
modes, and the semantic validator independently checks that coverage.

Measured model-context membership:

- `light-commit`: `SKILL.md`, `reference/DEBATER.md`; add
  `reference/COPILOT_ADAPTER.md` only when creating/recreating a worker.
- `full-final`: `SKILL.md`, `reference/DEBATER.md`, `reference/RECORDS.md`,
  `reference/REVIEW_RECORD.md`, and `reference/OWNER_DISPOSITION.md`; add the
  adapter only when creating/recreating a worker.
- `final-gate`: the `full-final` set plus `reference/PROVENANCE.md`,
  `reference/TIEBREAKER.md`, and `reference/FINAL_GATE.md`; add the adapter
  only when creating/recreating a worker.

The security reference is omitted because these measured packets have no
security-sensitive trigger. Dynamic diff/evidence payloads are not included.

| Packet | Baseline B/lines | 0.5 with adapter B/lines | Reduction | 0.5 without adapter B/lines | Reduction |
|---|---:|---:|---:|---:|---:|
| `light-commit` | 64,568 / 1,240 | 26,304 / 525 | 59.3% B; 57.7% lines | 19,560 / 395 | 69.7% B; 68.1% lines |
| `full-final` | 77,504 / 1,630 | 51,082 / 1,114 | 34.1% B; 31.7% lines | 44,338 / 984 | 42.8% B; 39.6% lines |
| `final-gate` | 82,773 / 1,744 | 64,738 / 1,384 | 21.8% B; 20.6% lines | 57,994 / 1,254 | 29.9% B; 28.1% lines |

The adapter itself is 6,744 B / 130 lines. The validation-only schema is
55,777 B / 1,634 lines in 0.5 versus 49,450 B / 1,522 lines in the baseline;
that growth does not affect the measured prompt packets.

### Bounded optimization decision

The useful reduction comes from loading mode-specific references instead of
the former all-in-one skill and role index. The largest remaining avoidable
ordinary-packet cost is the conditional adapter, so its load condition is
explicit in the mode table and its contribution is shown separately above.
Do not delete repeated authority and trust boundaries from independently sent
role prompts: those repetitions are safety-critical when a prompt is detached
from the core. The schema is not a context target because it is opened only for
structural validation. No further content was removed in this pass.

These are reproducible filesystem packet proxies, not token/cost measurements.
No token counter, tokenizer, or model usage telemetry was available. The
`tests/TestCases/` fixture inventory is absent, so the six passing documented
examples do not establish a runnable fixture-suite pass.

## 0.5.4 low-context follow-up measurement

This section records the measured 0.5.4 implementation and release
optimization evidence.

| Fixed packet | Previous `0.5.3` B/lines | Corrected current B/lines |
|---|---:|---:|
| `light-commit` (`SKILL.md`, `DEBATER.md`) | 24,176 / 457 | 21,641 / 410 |
| `full-final` (`SKILL.md`, `DEBATER.md`, `RECORDS.md`) | 37,670 / 676 | 37,538 / 663 |
| `self-improvement` core (`SKILL.md`, `SELF_IMPROVEMENT_TEST.md`) | 29,964 / 540 | 20,701 / 370 |
| `final-gate` (`SKILL.md`, `FINAL_GATE.md`, `TIEBREAKER.md`, `RECORDS.md`) | 40,453 / 707 | 46,643 / 809 |

`SKILL.md` is 16,705 bytes / 284 lines, below the 500-line limit. The current
light-commit packet is 21,641 bytes / 410 lines. The current
light-commit bytes/4 estimate is **5,410**, explicitly an estimate rather than
token telemetry. The schema and validators are validation-only; self-improvement
leaves load only for their named trigger and are excluded from the ordinary
packet totals. Final-gate grew because the canonical records/validator-manifest
contract grew; that schema/validator cost is not counted as model context.

The adapter remains conditional, variable diff/evidence is excluded from fixed
packet totals, unavailable telemetry is null with a limitation, and aggregate
evidence hashes are checked independently from byte-count estimates.

The cross-LLM extension keeps exact provider/model IDs in
`reference/MODEL_CATALOG.json` and resolved records, while the default-loaded
portable core configures only capability tiers. This adds runtime-catalog and
exact-resolution wording to fixed light/full packets but avoids provider
proliferation in the public primary contract. No fixed cap, unattended
behavior, broad parallel dispatch, or provider substitution was added.

## 0.5.4 version-provenance follow-up

The 0.5.4 provenance fix adds a one-source `VERSION` file and a dependency-free
Python validator.

| Record | Value |
|---|---:|
| Current `SKILL.md` | 16,705 B / 284 lines |
| New `VERSION` | 7 B / 1 line |
| Added provenance validator | 6,578 B / 169 lines |
| Added provenance test | 466 B / 18 lines |
| Added testing outcomes document | 1,611 B / 33 lines |
| Duplicate version fields | 17 literals across the representative 10-file check; validated against `VERSION` |

The 0.5.4 shipping tree was preserved under the ignored `archive/0.5.4/`
snapshot. The snapshot has a source-equivalence manifest and SHA-256 package
checks. Final size records and command results are added by the focused
validation run and must not use estimated telemetry as measured token usage.
