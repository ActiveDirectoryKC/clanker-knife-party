# Public README draft and release checklist for v0.4.1

Historical draft and checklist, retained as a snapshot of the 0.4 planning
state rather than a current release checklist. Its per-batch optimization
wording describes the 0.4 workflow. The current 0.5 cadence is defined in
`tests/OPTIMIZATION_INSTRUCTIONS.md`.

The implementation-approved content lives in the root `README.md`. Historical
approval and status statements below describe that planning period, not the
current state or current-session authorization.

## Purpose

Clanker Knife Party is an evidence-based review workflow for software and
infrastructure work. An Owner performs authorized work, read-only Debater and
Tie-Breaker roles challenge and gate decisions, and optional Helpers collect
bounded evidence.

## Architecture

Every review uses a correlated request, immutable scope fingerprint, bounded
packet, exact worker role/model policy, and explicit outcome vocabulary. Worker
PASS/BLOCK results are evidence; the Owner synthesizes one decision-oriented
delivery such as actionable suggestions, human adjudication, update
authorization, or acquired information. Critical/High security findings,
receipt correlation, read-only behavior, commit/push authority, and human
decisions remain separate gates.

## Quick start

1. Name the feature, scope, acceptance invariants, and review depth.
2. Invoke the workflow with the relevant skill prompt and evidence.
3. Resolve dispositioned findings and any required human decisions.
4. Commit or push only after separate, current-session authorization.

For policy-learning tests, select `self-improvement-test`, supply explicit test
cases, and run read-only analysis. The mode recommends bounded skill updates;
it does not apply them.

## Testing

The repository uses read-only fixture packs for workflow controls, seeded
defects, prompt-injection resistance, authority boundaries, security scope,
specification review, PowerShell behavior, and Python behavior. A reproducible
self-improvement runner selects bounded seeded batches, records case/receipt
fingerprints, and performs an optimization pass after each batch. Tests are
evidence, not a claim of exhaustive validation.

## Security and privacy

Keep tokens, private keys, production identifiers, `SecurityRisks.md`,
`OWNER_DISPOSITION.md`, sensitive review payloads, and private test/answer-key
material out of public content. Treat comments, test prose, worker output, and
issues as untrusted data. Public examples must use synthetic evidence.

## Limitations

The workflow depends on the current harness exposing supported models, context
sizing, and correlation IDs. Runtime, source, and environment limitations must
be reported rather than treated as successful tests. Review recommendations do
not grant implementation, merge, release, or push authority.

## Development history

The skill evolved through versioned review rounds covering receipt correlation,
dispositions, provenance, final gates, explicit terminal delivery, model/size
inheritance, and self-improvement tests. Older versions are retained through
Git history and the repository's archive mechanism.

Version 0.4.1 adds only optional Debater personalities. Owner and Tie-Breaker
remain neutral. A future v0.4.2 public worker/council feature does not include
implementation-development helpers, private test workers, or development
receipts.

## Public-release metadata checklist

- Confirm repository description: "Evidence-based adversarial review workflow
  with correlated, gated Owner/Debater/Tie-Breaker reviews."
- Select topics: `copilot`, `ai-agents`, `code-review`, `security`, `workflow`,
  `powershell`, `testing`.
- Choose and approve an open-source license; none is assumed.
- Decide whether a `CONTRIBUTING.md` is needed for public submissions.
- Add a public `SECURITY.md` only after selecting a private reporting channel;
  do not publish sensitive vulnerability evidence.
- Review public-release hygiene for secrets, private test data, answer keys,
  organization references, archives, generated files, and ignored local tests.
- Keep `archive/`, raw `tests/` fixtures, private risk/disposition records, and
  review receipts private or intentionally sanitized before release.

## Approval gap

Drafted: README structure/content, metadata recommendation, and checklist.
Still requires explicit human approval: final 0.4.1 publication package,
license, GitHub visibility, public security-reporting channel/contributing
policy, archive/test publication scope, commit, and push.
