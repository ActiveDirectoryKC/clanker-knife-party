# Optional Clanker Knife Party configuration

Formal workflow alias: Adversarial review.

The workflow defaults are defined in `SKILL.md`. A harness, user, or project may
override supported operational values without changing role policy.

Configuration precedence is:

1. Current-session explicit human choice.
2. `.github/copilot/clanker-knife-party.yml`.
3. `$COPILOT_HOME/clanker-knife-party.yml`.
4. Legacy `.github/copilot/adversarial-review.yml`.
5. Legacy `$COPILOT_HOME/adversarial-review.yml`.
6. Skill defaults.

```yaml
models:
  owner_tier: baseline-efficient
  catalog: reference/MODEL_CATALOG.json
  owner_effort: medium
  subagent_tier: subagent-efficient
  subagent_effort: low
  debater_tier: subagent-efficient
  creative_tier: creative
  creative_strong_tier: creative-strong
  tie_breaker_tier: adjudicator-challenger
  helper_tier: subagent-efficient
  security_specialist_tier: subagent-efficient

review:
  rebaseline_after: 10
  stall_minutes: 10
  polling_seconds: [5, 15, 30, 50] # Non-Project default
  worker_lifecycle: ephemeral
  max_default_rounds: 1
  worker_personalities:
    debater: null

budgets:
  input: inherit-current-session
  output: inherit-current-session

authorities:
  human_tie_breaker: null
  human_security_approver: null

major_change_triggers:
  # Add project-specific security or operational triggers here.
```

## Capability-tier resolution

- Portable configuration contains tier aliases only. Resolve them at runtime
  from the exact catalog named by `models.catalog`.
- `baseline-efficient` is the provider-independent Owner/Orchestrator default
  at medium effort. `subagent-efficient` is the low-effort default for every
  ordinary sub-agent role. `creative` is the default for `fuckoff` and
  `sycophant`. `creative-strong` is an explicit current-session human override
  tier, not a silent fallback.
- Debater, Helper, and Security Specialist use `subagent-efficient` for their
  ordinary baseline. Tie-Breaker uses `adjudicator-challenger`, a distinct
  catalog-resolved model perspective from both Owner and the triggering
  Debater. If the active harness cannot expose that distinct candidate, stop
  and ask the human; do not reuse a role model or change authority/evidence
  rules. Roles inherit only context/output sizing from the current session,
  not another role's provider/model/effort. A provider-specific ID in portable
  YAML is invalid.
- Concrete provider mappings and first-class cross-harness equivalents live
  only in the exact catalog named by `models.catalog`. The portable
  configuration and role policy never hard-code a product/vendor identifier.
- The catalog lists configured provider entries, exact provider/model
  candidates, priority, and a revision. `configured=true` is membership, not
  runtime availability. Obtain separate host-authenticated runtime evidence
  for the exact provider/model/effort with source, timestamp, and reference.
  Resolve only when exactly one catalog candidate and runtime observation
  match. Never choose a fallback or priority substitute automatically. A
  missing/stale catalog, unknown tier, ambiguous candidate, unavailable
  observation, or harness mismatch stops the applicable run and requires
  human confirmation. Persist the confirmed mapping as the unambiguous
  provider/tier default in the catalog before retrying; do not treat the
  one-time answer as runtime evidence or fabricate a substitution.
- Packets, receipts, participants, worker ballots, and override decisions carry
  the requested tier plus exact resolved provider/model/effort, catalog path,
  revision, SHA-256, and runtime evidence. A tier alias alone is not proof.
- The tracked catalog is configuration, not authorization. Catalog mapping
  edits follow normal skill-change implementation/review; unchanged catalog
  use does not itself require a human override receipt.

## Rules for overrides

- Only a current-session explicit human role-model override may choose the
  `creative-strong` tier. No other override tier is defined. Record approver,
  role, requested/resolved tier, exact provider/model/effort, scope, catalog
  path/revision/SHA-256, decision/event IDs, timestamp, exact reason and
  approval-text evidence in one authenticated decision receipt. Mismatch or
  unavailable runtime evidence stops.
- Resolve and record actual model and effort, not just requested values. If the
  harness cannot verify or apply either, fail closed instead of silently
  substituting. `not_exposed`, `unknown`, or an absent runtime provider/model/
  effort is not resolution evidence and must not inherit the requested catalog
  model. Record the explicit unavailable runtime limitation/blocker and do not
  dispatch or close a gate. `not_exposed` may label historical/non-executed
  ballots only; it is invalid in a resolved packet/receipt.
- `worker_lifecycle` must be `ephemeral` or `persistent`.
- `max_default_rounds` must be the integer `1` unless a current-session human
  choice explicitly allows a bounded second round for this review.
- `worker_personalities` is optional. Omission of the map or a null
  `debater` value selects the ordinary baseline Debater; there is no default
  personality. A user enables one personality explicitly for the worker.
- The only personality-enabled role is `debater`. Its accepted values
  are `fuckoff`, `fuck_off`, `sycophant`, `chaotic`, and `gatekeeper`.
  `fuck_off` is an input alias normalized to `fuckoff` in packets and receipts.
- `owner`, `tie_breaker`, `helper`, and `security_specialist` are not accepted
  personality targets. Naming one, assigning a personality to one, or
  duplicating/conflicting a canonical personality and alias fails closed.
- A `chaotic` Debater always requires an independent, baseline `light-commit`
  reviewer over the same immutable scope. Chaotic output cannot close a gate or
  authorize any action.
- Personality selection affects tone, exploration and the two stated creative
  model defaults only. It cannot change role authority, evidence thresholds,
  outcome vocabulary, context/output sizing inheritance, read-only rules, or
  commit/push/human authorization.
- `budgets.input` and `budgets.output` must be
  `inherit-current-session`. Fixed role caps and smaller role-specific sizes
  are invalid defaults. Resolve and record the current harness-supported sizing;
  if unavailable or ambiguous, fail closed.
- `rebaseline_after` must be an integer from 1 through 100.
- `stall_minutes` must be an integer from 1 through 60.
- `polling_seconds` must contain 1 through 9 integers, be
  nondecreasing, begin at 5 or greater, and never contain a value above 50.
- In a Project, absent an explicit polling override, use
  `[5, 5, 10, 10, 10, 30, 30, 30, 50]`, then 50 seconds while required
  work remains, with the stall deadline and bounded recovery still enforced.
- `major_change_triggers` must be a list of one or more nonempty strings when
  present.
- Project-specific major-change triggers can add risk coverage, not remove the
  mandatory security triggers.
- Allowed top-level keys are exactly `models`, `review`, `budgets`,
  `authorities`, and `major_change_triggers`.
- Allowed nested model keys are exactly `owner_tier`, `catalog`, `owner_effort`,
  `subagent_tier`, `subagent_effort`, `debater_tier`, `creative_tier`,
  `creative_strong_tier`, `tie_breaker_tier`, `helper_tier`, and
  `security_specialist_tier`.
- Allowed review keys are exactly `rebaseline_after`, `stall_minutes`, and
  `polling_seconds`, `worker_lifecycle`, `max_default_rounds`, and
  `worker_personalities`.
- Allowed `worker_personalities` keys are exactly `debater`.
- Allowed budget keys are exactly `input` and `output`.
- Allowed authority keys are exactly `human_tie_breaker` and
  `human_security_approver`.
- Authority values must be either null or a nonempty identity string.
- A configured authority identity is not approval. Each human decision still
  requires a correlated current-session decision receipt.
- Project-local authority mappings require a separate human approval of the
  mapping before activation. Record the configuration source revision/hash.
- A trusted user-level authority mapping may be reused only when its source and
  identity are verifiable; otherwise ask for current-session confirmation.
- Unknown keys or invalid types/ranges fail closed and require clarification;
  they are never ignored.
- See [`CONFIG.schema.json`](CONFIG.schema.json) for the machine-readable
  configuration shape and [`PERSONALITIES.md`](PERSONALITIES.md) for behavior.
- `self-improvement-test` is an available review mode, not a configuration
  permission to edit the skill. It requires read-only case processing and a
  separate update authorization after recommendations.
- Overrides cannot authorize workers to edit, commit, push, accept risk, or
  defer Critical/High findings.
- The workflow itself, not configuration, defines push authorization and human
  approval requirements.
