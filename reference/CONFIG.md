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
  owner: current
  debater: same-as-owner
  tie_breaker: claude-haiku-5.5
  helper: mai-code-2-flash

review:
  rebaseline_after: 10
  stall_minutes: 10
  polling_seconds: [5, 15, 30, 50]
  worker_lifecycle: ephemeral
  max_default_rounds: 1

budgets:
  light_commit_input: 8000
  light_commit_output: 1500
  full_final_input: 20000
  full_final_output: 3000
  tie_breaker_input: 6000
  tie_breaker_output: 1500
  security_specialist_input: 6000
  security_specialist_output: 1500

authorities:
  human_tie_breaker: null
  human_security_approver: null

major_change_triggers:
  # Add project-specific security or operational triggers here.
```

## Rules for overrides

- Resolve model identifiers against the active harness.
- Do not allow Debater to use a model different from Owner.
- Tie-Breaker should be a different model family from Owner.
- `worker_lifecycle` must be `ephemeral` or `persistent`.
- `max_default_rounds` must be the integer `1` unless a current-session human
  choice explicitly allows a bounded second round for this review.
- Token budget values must be positive integers no greater than 100000.
  They are defaults: exceeding one requires a recorded reason and named
  chunking manifest, never silent truncation.
- `rebaseline_after` must be an integer from 1 through 100.
- `stall_minutes` must be an integer from 1 through 60.
- `polling_seconds` must contain 1 through 8 integers, be strictly
  nondecreasing, begin at 5 or greater, and never contain a value above 50.
- `major_change_triggers` must be a list of one or more nonempty strings when
  present.
- Project-specific major-change triggers can add risk coverage, not remove the
  mandatory security triggers.
- Allowed top-level keys are exactly `models`, `review`, `budgets`,
  `authorities`, and `major_change_triggers`.
- Allowed nested model keys are exactly `owner`, `debater`, `tie_breaker`, and
  `helper`.
- Allowed review keys are exactly `rebaseline_after`, `stall_minutes`, and
  `polling_seconds`, `worker_lifecycle`, and `max_default_rounds`.
- Allowed budget keys are `light_commit_input`, `light_commit_output`,
  `full_final_input`, `full_final_output`, `tie_breaker_input`,
  `tie_breaker_output`, `security_specialist_input`, and
  `security_specialist_output`.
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
- Overrides cannot authorize workers to edit, commit, push, accept risk, or
  defer Critical/High findings.
- The workflow itself, not configuration, defines push authorization and human
  approval requirements.
