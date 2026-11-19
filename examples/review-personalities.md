# Worked example: opt-in review personalities

Fictitious configuration only:

```yaml
review:
  worker_personalities:
    debater: chaotic
```

The accepted input is normalized in the packet:

```json
{
  "workerPersonalities": {
    "debater": "chaotic",
    "owner": "none",
    "tieBreaker": "none",
    "helper": "none",
    "securitySpecialist": "none"
  },
  "personalitySource": "explicit-configuration"
}
```

The chaotic Debater may explore alternative hypotheses and challenge ordering,
but its receipt sets `independentLightReviewRequired: true`. A separate baseline
Debater session must then review the same immutable scope and return its own
correlated outcome. Neither session may weaken the ordinary evidence, severity,
read-only, context/output sizing inheritance, or human authorization requirements.

For the alias form, configuration `debater: fuck_off` becomes canonical
`"debater": "fuckoff"` in the packet and receipt. No configured value means
ordinary baseline behavior, not a public personality.

Use [`reference/PERSONALITIES.md`](../reference/PERSONALITIES.md) to compare all
personalities with baseline for useful evidence, false-pass/block risk, expected
token impact, and required follow-up.
