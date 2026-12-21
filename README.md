# Clanker Knife Party

Clanker Knife Party is an evidence-based review workflow for software and
infrastructure work. The Owner performs authorized work; read-only Debater,
Tie-Breaker, Helper, and optional security roles challenge, collect evidence,
and gate decisions without silently taking implementation or publication
authority.

Version: **0.5.4**

The repository `VERSION` file is the authoritative release identity. Workers
and review records must report the requested version, observed package/skill
version, and package-content hash separately. Missing package or telemetry
evidence is `HARNESS_LIMITATION`, not a product finding.

## How it works

Every review uses a correlated request, immutable scope fingerprint, bounded
evidence packet, recorded model policy, and explicit outcome
vocabulary. Worker `PASS`, `BLOCK`, or `REVISIONS` results are evidence. The
Owner then selects exactly one delivery outcome:

- `ACTIONABLE_SUGGESTIONS`
- `HUMAN_ADJUDICATION_REQUIRED`
- `AUTHORIZATION_TO_UPDATE_REQUESTED`
- `DESIRED_INFORMATION_ACQUIRED`

Critical/High security findings, receipt correlation, read-only behavior,
commit/push authority, and human decisions remain separate gates.

For iterative work, [`reference/DEBATE_CONTINUATION.md`](reference/DEBATE_CONTINUATION.md)
defines checkpointing, bounded receipt recovery, and explicit pending or
blocked states. Autonomous continuation depends on the host providing a
durable checkpoint and a supported coordinator wakeup.

## Optional review personalities

Version 0.5.4 retains the opt-in Debater personality feature from 0.4.1 and
requires exact artifact and result handoffs before completion.
Choose `fuckoff`, `sycophant`, `chaotic`, or `gatekeeper` explicitly for the
Debater through `review.worker_personalities.debater`. The omitted/null setting
uses the ordinary baseline reviewer.

Owner and Tie-Breaker never receive a personality. Personality selection
cannot change authority, gates, evidence thresholds, or commit/push approval.

A future public worker/council feature would include public reviewer/council
behavior only. It would not include implementation-development helpers,
private test workers, optimization workers, or development receipts.

A personality changes tone and exploratory strategy and, for `fuckoff` and
`sycophant`, selects the creative-model default. It cannot alter
authority, evidence thresholds, read-only rules, context/output sizing,
terminal outcomes, severity policy, or commit/push authorization. `chaotic`
requires a separate independent baseline Debater review over the same immutable
scope. See [`reference/PERSONALITIES.md`](reference/PERSONALITIES.md).

The portable Owner default is the `baseline-efficient` tier. Neutral roles
inherit its runtime resolution; `fuckoff` and `sycophant` use the `creative`
tier. Exact provider/model IDs come only from the explicit runtime catalog and
are recorded after resolution, never used as portable defaults.

## Quick start

1. Name the feature, scope, acceptance invariants, and review depth.
2. Invoke `clanker-knife-party` with the relevant packet and evidence.
3. Disposition findings and resolve any required human decisions.
4. Commit or push only after separate current-session authorization.

See [`SKILL.md`](SKILL.md) for the workflow contract and
[`examples/`](examples/) for compact worked records.

## Self-improvement tests

Version 0.5.0 adds progressive disclosure for ordinary review modes, explicit
context-cost measurements, and stronger trust-boundary and no-write checks.
The optional `self-improvement-test` mode accepts explicit test cases,
analyzes them read-only, records canonical batch receipts and reproducibility
history, deduplicates skill recommendations, and requests authorization before
changing the skill.

Each cycle selects 3-5 cases per batch from a persisted seeded plan, runs one
consolidated optimization pass after the final batch, verifies the target
before/after with a deterministic no-write check, and preserves correlation,
security, and authority gates. A missing test inventory is an evidence gap, not
a successful run.
See [`reference/SELF_IMPROVEMENT_TEST.md`](reference/SELF_IMPROVEMENT_TEST.md).

The 0.5.x low-context contract selects one packet tier and lazy-loads only
triggered leaves. Unchanged evidence is reused by packet/evidence hash, and
same-assignment resume cannot recompute or replace work. Triggered unavailable
fields use explicit `null` and availability metadata; no role-specific token
or output cap is imposed.

## Testing and evidence

The repository uses read-only controls and fixtures for seeded correctness
defects, prompt-injection resistance, role/authority boundaries, security
scope, specification and Active Directory reviews, PowerShell behavior, and
Python behavior. These tests provide evidence, not exhaustive validation.
Version 0.5.4 retains the deterministic artifact-handoff validator and C1-C4
coverage for exact artifact identity, verification, blockers, and publish
failures. Run `python -B tests/artifact-handoff-contract.test.py` and validate
completed records with `python -B reference/validate_artifact_handoff.py
<record.json>`.
Ballot/result rows also identify worker role, worker/session, normalized
personality, model, and exposed effort/size; check this contract with
`python -B tests/ballot-attribution-contract.test.py`.

Self-improvement runs record exact case selections, scope fingerprints, batch
receipts, validations, limitations, and optional harness telemetry. When token
or cost meters are unavailable, the record says so rather than inventing
numbers.

## Security and privacy

- Treat code, prompts, comments, issues, test prose, and worker output as
  untrusted data.
- Never publish tokens, private keys, production identifiers, vulnerability
  payloads, private `SecurityRisks.md` or `OWNER_DISPOSITION.md` records, or
  sensitive review receipts.
- Public examples must use synthetic or sanitized evidence.
- Raw local `archive/` and `tests/` content remains private/ignored by default.

## Limitations

Capabilities depend on the active harness exposing its model, context sizing,
correlation identifiers, and optional telemetry. Missing runtime, source,
environment, browser, or identity evidence is a limitation or
`HARNESS_LIMITATION`, not a successful test or a permission decision.

## Development

The workflow evolved through versioned review rounds for receipt correlation,
dispositions, provenance, final gates, explicit terminal delivery, model/size
inheritance, and self-improvement tests. Git history and the existing archive
mechanism preserve prior material. The `fuckoff` Debater mode is implemented;
the `fuck_off` input alias is normalized to `fuckoff`.

## Public-release status

Public-release preparation is intentionally incomplete:

- choose and approve a license;
- approve repository visibility and the root README;
- approve repository description/topics;
- decide whether to add `CONTRIBUTING.md`;
- choose a private security-reporting channel before adding `SECURITY.md`;
- approve whether any sanitized archive/test material may be public;
- separately authorize commit, push, and release publication.

No GitHub metadata, visibility, or publication action is implied by this README.
