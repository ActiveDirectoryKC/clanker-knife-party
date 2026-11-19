# Records and dispositions

Load for `full-final`, any finding, any security trigger, or record completion. Load the individual templates below only when their artifact is required.

## Owner disposition and native-alternative check

Owner must explicitly disposition every Debater blocker and every non-blocking
suggestion. A disposition must be one of:

- `ACCEPTED`
- `FIXED`
- `REVISED`
- `DEFERRED`
- `REJECTED`

For a blocker, only `FIXED` closes it. `ACCEPTED` and `REVISED` require a
new matching Debater review of the final disposition. `DEFERRED` or `REJECTED`
leaves the blocker unresolved and requires the normal debate, Tie-Breaker, or
human-authority path. Owner may not defer or reject a Critical or High blocker;
only a correlated, authenticated human security decision can enter
`HUMAN_DEFERRED`, and a prior record is never sufficient.

For a non-blocking suggestion, any listed disposition is valid. Cap the recorded
list at ten most relevant suggestions; group lower-value duplicates rather than
multiplying disposition work.

Record evidence and a concise rationale for each disposition. A deferred or
rejected suggestion must not be silently treated as resolved, and it must not
broadly expand the current Feature. Rerun validation after any code change.

Complete the dispositions using `reference/OWNER_DISPOSITION.md`. The completed
record must identify the current immutable tree, validation reruns, and each
item's final state, then compare the item dispositions and select the single
Owner terminal delivery outcome. Record the selected outcome, evidence links,
limitations, and—where applicable—prioritized suggestions, the narrow human
question and options, or the proposed patch scope and authorization request. A
narrative summary without item-by-item linkage and terminal delivery
classification is not a disposition record.

Treat `OWNER_DISPOSITION.md` as potentially sensitive. It must remain in a
private, ignored, project-associated location under the same protection rules
as `SecurityRisks.md`. Persist only safe summaries and ledger references in any
committed review artifact; never copy raw exploit evidence, reproduction steps,
sensitive file/line detail, or vulnerable payloads into the disposition record.

When the decision involves custom infrastructure or replaces a supported
framework, BCL, operating-system, packaging, lifecycle, transport,
authentication, cryptography, directory-services, or storage capability, Debater
must apply this native-alternative checklist:

1. Can a supported native mechanism satisfy the explicit invariant?
2. If yes, prefer it unless the custom design demonstrates a bounded, measurable
   advantage.
3. If native behavior is inadequate, identify the precise gap.
4. Compare correctness, security, lifecycle, maintenance cost, testability,
   packaging, operator impact, compatibility, and failure behavior.
5. Recommend the smallest design that closes the documented gap.

Do not recreate operating-system or framework capabilities merely to avoid
using them, and do not add a third-party dependency without explicit project or
human authorization.
## Comparison synthesis

When the skill compares versions/items or recommends changes based on two or
more results, the Owner's synthesis must begin with a concise table containing
one row per sub-worker or role:

| Worker/role | Scope | Recommended change or conclusion | Severity/confidence | Evidence | Planned Owner response |
|---|---|---|---|---|---|

Planned Owner response is one of `accept`, `fix`, `ask`, `adjudicate`, or
`defer`. `defer` is permitted only where existing policy allows it; it never
applies to unresolved Critical or High findings or to a request requiring human
adjudication. Keep each row evidence-linked and do not blend incompatible worker
scopes. After the table, compare the rows, preserve disagreement and
limitations, disposition every material item, and select exactly one terminal
delivery outcome from the four-value contract. A table is synthesis evidence,
not a new gate and not a substitute for worker receipts.
## Review-record semantic validation

JSON Schema validates shape, not cross-object identity or policy. Before a
record can be complete:

1. Require every blocker with `HUMAN_DEFERRED` or
   `RESOLVED_FALSE_POSITIVE` to carry a `humanDecisionId`.
2. Resolve that ID to exactly one human-decision receipt. Its `findingId`,
   scope fingerprint, target version, and configured authority identity/role
   must match the blocker and active project.
3. `HUMAN_DEFERRED` requires `authorityRole=human_security_approver` plus
   `deferResidualRisk=true` and `pushAuthorized=true`.
4. `RESOLVED_FALSE_POSITIVE` requires human evidence from an approved identity;
   Owner or Debater text is not independent human evidence.
5. Every Tie-Breaker per-finding outcome must belong to the matching
   `findingId`, severity, scope fingerprint, and expected outcome vocabulary.
6. Require `receipt.outcome == debater.outcome` for a Debater record.
   For every entry in `tieBreakerDecisions`, require
   `receipt.outcome == aiOutcome` and `receipt.findingId == findingId`.
   For a per-finding receipt, `outcome` must be a member of
   `expectedOutcomeVocabulary`. For a security-specialist result, require root
   `receipt` identity, scope, fingerprint, round, role, and outcome to equal the
   nested specialist receipt/result. For `security-specialist`, those equalities
   are mandatory semantic-validator inputs and may not be represented by
   `recordComplete=true` until verified. For final gate records, the root
   receipt must represent the role producing the final correlated outcome.
7. A final-gate `PASS` requires a matching final Debater outcome of `PASS`.
   If an earlier Debater result was non-PASS, a later matching final review must
   exist and explicitly cover the corrected immutable revision.
8. The receipt, validation commands, review record, and final gate must all
   reference the same final immutable revision or scope fingerprint.
9. Require one-to-one coverage between each unresolved blocker and its
   Tie-Breaker/security decision. Aggregate-only security state is informational
   and cannot substitute for a per-finding record.
10. Require linked `OWNER_DISPOSITION` and `PROVENANCE` artifacts with paths,
    SHA-256 content hashes, final revision, completion state, and hygiene
    evidence. Verify each path exists, re-hash the final artifact, and compare
    it with the recorded hash and `scope.finalRevision`; block on mismatch.
11. Require exactly one `ownerDelivery.classification` from the four-value
    vocabulary and verify that its required evidence and routing fields agree
    with the gate, dispositions, and human decisions. `PASS` is not delivery
    completion unless the acquired information and limitations are present.
    A `BLOCK` without a matching suggestions, adjudication, or update-
    authorization delivery is incomplete.
12. Require `packet.modelConfiguration` to identify the exact current Owner
    model and inherited sizing, unless a correlated explicit human override
    receipt is present. Require `human_input` and ordered `agent_questions` to
    match the packet fingerprint, and treat any ambiguity/correlation mismatch
    as a blocked/incomplete record.
13. When `comparisonRequired=true`, require at least one comparison row per
    participating worker/role with scope, conclusion, severity/confidence,
    evidence, and a planned Owner response.
14. Require every worker receipt and participant model to equal
    `packet.modelConfiguration.exactModel` when
    `modelSource=inherit-current-session`. A different model is valid only with
    one current-session, structured human override decision matching role,
    exact approved model, scope fingerprint, approver, event, and reason.
15. Set `recordComplete=true` only after these checks pass. Otherwise the record
    is incomplete and the gate remains `BLOCK`.
16. For any record of an implemented self-improvement recommendation or
    workflow/schema/prompt change, require `implementationAuthorization`.
    Match its `currentSessionId` to the active Owner session and `userEventId`
    to the current human authorization event. Recompute the SHA-256 of the
    exact UTF-8 `approvedScope` and compare it to `approvedScopeHash`; verify
    `approvedVersion` and `approvalTextHash` against that event. A missing,
    historical, or mismatched receipt does not authorize implementation.
    `commitAuthorized` and `pushAuthorized` must remain false; those are
    separate human decisions.
17. For `self-improvement-test`, require `contextOptimization` measurements for
    `light-commit`, `full-final`, and `final-gate`. Verify each listed file's
    bytes and lines and recompute each total from the exact mode packet.
    Separate model-context files from validation-only files, including schema
    bytes. Do not equate packet bytes or bytes/4 estimates with token telemetry.
    Require one unique mode row for each of the three modes and disclose
    unavailable telemetry.
## Record tiers and canonical form

Canonical JSON is the authoritative record. Generate Markdown from JSON only for
human review, export, or full-final presentation; do not maintain two
independent hand-authored records.

- `light-commit` PASS: compact receipt JSON with review mode, packet/evidence
  hash, immutable scope, validation result, confidence, C/H status, and final
  outcome plus the single Owner terminal delivery classification. Omit
  for/against prose, OWNER_DISPOSITION, and PROVENANCE artifacts when there
  are no findings and no security trigger.
- `full-final`, any finding, any security trigger, or a prior REVISIONS/BLOCK:
  complete canonical record with dispositions, decisions, provenance, artifact
  evidence, and validation.
- `self-improvement-test`: complete record with every test case, test-history
  reference, observed classification, deduplicated skill recommendation,
  comparison rows, and one Owner delivery; implementation remains separate.

Never omit the evidence needed to reconstruct the exact reviewed input or prove a
Critical/High outcome.

Templates: `reference/REVIEW_RECORD.md`, `reference/OWNER_DISPOSITION.md`, and `reference/PROVENANCE.md`.
Use `reference/REVIEW_RECORD.schema.json` only during structural record validation. JSON Schema validates shape; run the explicit semantic checks above as a separate deterministic step.
