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
  owner: mai-code-2-flash
  owner_effort: low
  debater: same-as-owner
  tie_breaker: same-as-owner
  helper: same-as-owner
  security_specialist: same-as-owner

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

## Rules for overrides

- Resolve model identifiers against the active harness.
- Owner defaults to `mai-code-2-flash` at low effort. Baseline Debater and
  neutral roles inherit the actual Owner model and effort. `fuckoff` and
  `sycophant` Debaters default to `claude-haiku-5.5` at low effort.
  `claude-sonnet-5.5` is a stronger creative option only by explicit human
  selection. Context/output sizing remains inherited.
- Only a current-session explicit human role-model override may choose a
  different supported model; record the approver, role, exact model, scope, and
  reason in one structured override decision receipt. Reference its decision ID
  from the packet and require the role, exact model, scope fingerprint,
  approving identity, approval event, and timestamp to match. If the selected
  model is unavailable, stop and ask—do not substitute.
- The default Owner model is `mai-code-2-flash`; `same-as-owner` selects
  inheritance for the other roles, subject to the two personality defaults.
  A concrete model that differs from the applicable default requires an
  explicit current-session human override receipt and must match the active
  harness. `inherit-current-session` for Owner is not proof the actual current
  model is the default; if it differs, the matching human override is required.
- Resolve and record actual model and effort, not just requested values. If the
  harness cannot verify or apply either, fail closed instead of silently
  substituting. Record overrides with exact role, model, scope and evidence.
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
- Allowed nested model keys are exactly `owner`, `owner_effort`, `debater`, `tie_breaker`, and
  `helper`, and `security_specialist`.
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
