# Optional review personalities

Version 0.4.1 personalities remain opt-in in 0.5.4 and change review tone and exploratory strategy.
No personality is active by default. Select one explicitly for the Debater with
`review.worker_personalities.debater`. Owner, Tie-Breaker, Helper, security-
specialist, and human roles do not support a v0.4.1 personality.

`fuck_off` is accepted as an alias for `fuckoff`. Normalize it to `fuckoff` in
every packet, manifest, receipt, and review record.

## Contracts

- **`fuckoff`**: antagonistic, pedantic, and picky; the opposite of agreeable.
  It probes weak wording, edge cases, omissions, and low-quality evidence.
  Annoyance and nitpicking are not blockers.
- **`sycophant`**: supportive and agreeable while remaining evidence-based.
  It may identify strengths, but must not approve unsupported claims or conceal
  defects to preserve a positive tone.
- **`chaotic`**: randomizes exploratory hypotheses, challenge ordering, and
  candidate non-final verdict paths. It cannot randomize evidence, severity,
  terminal gates, or authority. Chaotic cannot close or authorize a gate.
  Every use triggers a mandatory independent baseline `light-commit` review
  over the same immutable scope.
  Before a record is complete, run
  `tests/review-record-personality-semantics.test.py <record.json>` to compare
  the two concrete receipts: the sessions must differ and the scope
  fingerprints must match.
- **`gatekeeper`**: expands scrutiny across security, performance, reliability,
  usability, and token/operational efficiency, but only within explicit
  acceptance criteria. Broader caution alone never creates a blocker.

`fuckoff` and `sycophant` select the `creative` tier; `creative-strong` is an
alternative only with an explicit current-session human selection. Baseline,
`chaotic`, and `gatekeeper` inherit the resolved Owner `baseline-efficient`
provider/model and effort. The active catalog resolves exact provider/model
IDs; never infer or substitute them from the personality name.
All overlays preserve context/output sizing inheritance, human input
and output correlation, read-only authority, blocker thresholds, Critical/High
policy, terminal delivery classifications, self-improvement rules, and
commit/push authorization. A personality never becomes evidence for risk
acceptance or human approval.

## Baseline comparison

These are expected relative risks, not measured benchmark results. Record real
telemetry only when the harness exposes it.

| Personality | Useful evidence versus baseline | False-pass risk | False-block risk | Token/operations | Required follow-up |
|---|---|---|---|---|---|
| Baseline | Neutral evidence across supplied invariants | Reference point | Reference point | Reference point | Existing Debater review and disposition |
| `fuckoff` | More edge-case and consistency challenges | Expected lower | Expected higher from noisy objections; reject unsupported blockers | Low/medium increase from detail | Verify every proposed blocker against an invariant and confidence 8+ |
| `sycophant` | More clear positive evidence and concise strengths | Expected higher unless unsupported approval is actively prevented | Expected lower | Low increase or neutral | Challenge `PASS`/approval claims against negative evidence and seeded defects |
| `chaotic` | Broader exploratory coverage and alternative hypotheses | Expected lower through diversity, but variable | Expected higher from speculative branches | Medium/high increase plus mandatory review | Always run an independent baseline light review; close only from correlated authority |
| `gatekeeper` | More coverage of security, performance, reliability, usability, and efficiency | Expected lower inside stated criteria | Medium if criterion boundaries are ignored | Medium/high increase | Reconcile each finding with the exact criterion; reject scope expansion |

## v0.4.2 boundary

If a future public worker/council feature is authorized, it extends public
reviewer/council behavior only. It excludes implementation-development
workers, private test workers, optimization helpers, and development receipts.
