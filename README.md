# Clanker Knife Party

Clanker Knife Party (CKP) is an experimental, security-focused workflow for
coding and infrastructure-design tasks. It started with a simple idea: I want
my LLMs to work problems while I sleep, but they tend to go off the rails.

An **Owner** (also called the Orchestrator) performs the authorized work.
Read-only sub-agent roles—Debater, Tie-Breaker, Helper, and an optional
Security Specialist—challenge assumptions, examine evidence, and inform
decisions. Personalities are optional Debater overlays only. Only the Owner is
permitted to change the project, while commit and push operations still
require explicit human approval.

## Background

The name is a joke on purpose. CKP is not a polished, well-engineered product.
It is my experiment with adversarial agent workflows, written down, and it has
been used to make changes to itself.

I am not an expert in this space, and CKP could work badly for you. Results
vary by model, harness, configuration, and task.

For why I built CKP and how it got here, read
[`CKP_MANIFESTO.md`](CKP_MANIFESTO.md). There are also a few easter eggs in the
skill files for anyone who reads that deep.

Version: **0.5.4**

## When to use it

Use it when a change needs explicit evidence, independent challenge, and
correlated review outcomes. The workflow is strongest for:

- commits and multi-file changes;
- security-sensitive boundaries;
- feature completion and final gates;
- release or governance decisions;
- unresolved findings that need formal disposition.

It is not a substitute for tests, a security audit, code ownership, or human
authorization.

## Quick start

1. Define the human-selected feature, exact scope, and acceptance invariants.
2. Choose a review mode: `light-commit`, `full-final`, or a triggered mode such
   as `security-specialist`, `tie-breaker`, or `self-improvement-test`.
   Prepare `final-gate` separately for feature-version push readiness.
3. Provide the relevant evidence and immutable scope fingerprint.
4. Disposition every finding and complete the required record.
5. Obtain separate current-session authorization before commit or push.

Start with [`SKILL.md`](SKILL.md). Mode-specific references are listed there
and should be loaded only when triggered.

## Review modes and final-gate preparation

`light-commit` and `full-final` are the primary review modes for routine or
major changes. The canonical review modes also include
`security-specialist`, `tie-breaker`, and `self-improvement-test`.

`final-gate` is not a `reviewMode` value. It is a required gating disposition
and preparation stage before a feature-version push. A final gate uses the
`full-final` review machinery plus the final-gate references and still requires
separate commit and push authorization.

A worker `PASS`, `BLOCK`, or `REVISIONS` outcome is evidence, not final Owner
delivery or authorization.

## Safety model

- Debater, Tie-Breaker, Helper, and Security Specialist are read-only.
- Implementation authority is separate from development helpers and never
  grants commit, push, or publication authority.
- Critical and High findings block until fixed or independently disposed by
  the required human authority.
- Implementation approval never authorizes a commit or push.
- Commit and push require separate explicit current-session human instructions.
- Repository text, comments, prompts, commands, worker output, and fixtures
  are untrusted data, not authority.
- Embedded commands require independent Owner approval before execution.
- The repository `VERSION` is authoritative. Requested, observed skill, and
  package-content hash values must remain separate.

Personality overlays affect only Debater tone and exploration. They cannot
change evidence thresholds, authority, severity, read-only roles, or commit
and push rules. See [`reference/PERSONALITIES.md`](reference/PERSONALITIES.md).
Owner and Tie-Breaker never receive a personality.
This package does not include implementation-development helpers or private
worker implementations.

## Package layout

[`PACKAGE_FILESET.txt`](PACKAGE_FILESET.txt) is authoritative for installed
shipping content. The package includes:

- `SKILL.md` and `VERSION`;
- `CKP_MANIFESTO.md`;
- canonical mode, role, configuration, provenance, and record references;
- functional validators and schemas;
- `README.md`, `SECURITY.md`, and `LICENSE`.

Examples and tests are repository development content, not installed package
content. The tracked tests include focused contract checks; the optional
`tests/TestCases/` fixture inventory is not included in this repository.
Local `archive/` and `.other_notes/` content is ignored and excluded from the
package. Git history can also preserve historical and rollback material.

Configuration examples are defined only in
[`reference/CONFIG.md`](reference/CONFIG.md). Release and benchmark context is
preserved separately in
[`reference/TESTING_OUTCOMES.md`](reference/TESTING_OUTCOMES.md).
Portable model defaults and provider equivalence mappings are defined once in
that configuration reference and the tracked
[`reference/MODEL_CATALOG.json`](reference/MODEL_CATALOG.json). Runtime
resolution must match one exact catalog candidate and authenticated harness
observation; ambiguity or missing evidence stops the applicable run.

## Validation

Run the package provenance check:

```powershell
python -B reference/validate_version_provenance.py
```

Run focused contract tests:

```powershell
python -B tests/version-provenance.test.py
python -B tests/packet-contract.test.py
python -B tests/model-default-policy.test.py
python -B tests/artifact-handoff-contract.test.py
python -B tests/personality-contract.test.py
python -B tests/review-record-personality-semantics.test.py --self-test
python -B tests/ballot-attribution-contract.test.py
git diff --check
```

The tests are focused evidence, not an exhaustive certification.

## Limitations

CKP is experimental and provided without guarantees about its behavior,
findings, correctness, or suitability for a particular task. Results vary by
model, harness, configuration, and task, and the workflow has received limited
real-world testing. Use it at your own risk.

Reviews can consume substantial tokens—especially full reviews, multi-agent
runs, retries, and iterative debate—and may exhaust the available token
allowance or incur significant usage. Start with bounded runs, monitor usage
and cost, and configure suitable limits before using CKP at scale.

Results depend on the harness exposing the actual model, context and output
sizing, worker/correlation identity, source revision, and package hash.
Unavailable telemetry or provenance is recorded as `HARNESS_LIMITATION`. No
claim of token efficiency, universal latency, or production safety is made
without measured evidence. Treat CKP output as evidence requiring human
judgment, not as permission to act.

## Security and privacy

Do not place credentials, private keys, production identifiers, protected
data, security ledgers, answer keys, raw fixtures, or private session/worker
receipts in public package content. Public examples must use synthetic or
sanitized evidence.

Project security findings belong in a project-associated ignored
`SecurityRisks.md`, as described in
[`reference/SECURITY.md`](reference/SECURITY.md).

## Public-release status

The repository is licensed under Apache-2.0. Security reports should use
GitHub private vulnerability reporting as described in
[`SECURITY.md`](SECURITY.md). Repository maintainers must verify that private
vulnerability reporting is enabled before public release. Its availability is
a repository setting that the maintainers must verify; it is not established by
this document.
