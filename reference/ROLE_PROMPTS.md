# Role prompt index

Read only the prompt needed by the selected mode:

- Debater: `reference/DEBATER.md`
- Tie-Breaker: `reference/TIEBREAKER.md`
- Security Specialist: `reference/SECURITY.md`
- Helper: `reference/HELPER.md`

For `self-improvement-test`, also load `reference/SELF_IMPROVEMENT_TEST.md`.
The core workflow defines shared authority, model, and delivery policy; role
prompts use the packet and may not override it.
Dispatch only with the requested capability tier and the exact catalog
resolution in the packet. Owner/Orchestrator use `baseline-efficient` at
medium effort; ordinary sub-agents use `subagent-efficient` at low effort.
Tie-Breaker uses `adjudicator-challenger` and must differ from both Owner and
the triggering Debater. Creative overlays use their catalog tier. Sizing is
inherited from the current session, while provider/model/effort are role-
specific catalog resolutions. A missing, ambiguous, non-distinct, or changed
resolution blocks dispatch.

Optional Debater personalities are normalized `none`, `fuckoff`, `sycophant`,
`chaotic`, or `gatekeeper`. The default is `none`. A `chaotic` Debater requires
a separate independent baseline. The input alias `fuck_off` is normalized to `fuckoff`.
Use explicit acceptance criteria for gatekeeper scrutiny.
Do not apply a personality overlay to Tie-Breaker, Helper, Security Specialist, or Owner.

An optional personality is a Debater-only tone/exploration overlay. It must
state that it cannot alter role authority, evidence thresholds, correlation,
severity policy, read-only rules, the selected model policy, context/output
sizing inheritance, terminal
vocabulary, human gates, or commit/push authorization. Record the normalized
personality and source in the receipt.
