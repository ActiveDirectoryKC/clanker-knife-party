# Records and dispositions

Load for `full-final`, any finding, any security trigger, or record completion. Load the individual templates below only when their artifact is required.

## Semantic validator manifest

JSON Schema validates shape only. Run each validator only for its trigger, in
this order:

| Trigger | Validator | Coverage |
|---|---|---|
| Completed canonical record | `reference/REVIEW_RECORD.schema.json` | Shape, enums, required and conditional fields |
| Packet/evidence/tier or resume record | `reference/validate_packet_contract.py` | Mode/tier shape, canonical evidence aggregate and scope, tracked context path containment/hashes/totals/exclusions, and cross-role/model/worker/receipt resume correlation |
| Triggered self-improvement batch/no-write receipt | `reference/validate_no_write_receipts.py` | Equal authenticated no-write fingerprints, conditional optimization mode rows, batch/case invariants |
| Completion artifact requested | `reference/validate_artifact_handoff.py` | Path/hash/revision, handoff, publish and capability blockers |
| Completed record or final gate | The semantic checklist below | Cross-object receipt identity, C/H gate, authority, model/sizing, evidence and disposition correlation |

Structural validation does not replace semantic validation. Record the exact
commands, exit codes, loaded validator files, and limitations. Passing one
validation class does not close another triggered class.

The automated validators cannot independently prove content behind an
unavailable external artifact, authenticate a human decision event, inspect a
private `SecurityRisks.md` ledger, or establish host availability. Those
remain explicit manual/host checks with receipts and must not be represented
as having run unless their command or host evidence is recorded.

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
12. Require `packet.modelConfiguration` to identify the exact role-resolved
    model and inherited sizing, unless a correlated explicit human override
    receipt is present. Require `human_input` and ordered `agent_questions` to
    match the packet fingerprint, and treat any ambiguity/correlation mismatch
    as a blocked/incomplete record.
13. When `comparisonRequired=true`, require at least one comparison row per
    participating worker/role with scope, conclusion, severity/confidence,
    evidence, and a planned Owner response.
14. Require each worker receipt and participant to match the actual selected
    role/personality tier and catalog resolution. Owner/Orchestrator use
    `baseline-efficient`; ordinary sub-agents use `subagent-efficient`;
    Tie-Breaker uses `adjudicator-challenger` and must differ from both Owner
    and the triggering Debater.
    `fuckoff` and `sycophant` require the `creative` tier. `creative-strong`
    or another non-default selection requires one current-session structured
    human override decision matching role, requested/resolved tier, exact
    provider/model, catalog revision, scope fingerprint, approver, event, and
    reason. A tier alias or requested default alone is not resolution evidence.
    Require catalog path/revision/SHA-256 byte equality plus explicit
    host-authenticated runtime provider/model/effort availability. `not_exposed`
    cannot close or satisfy this check.
    A `creative-strong` override must also match decision role, requested and
    resolved tier, provider/model/effort, catalog metadata/hash, runtime
    evidence, scope, decision/event IDs, timestamp, identity, exact reason, and
    approval-text hash. Any mismatch blocks.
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
18. Require `ownerDelivery.artifactHandoff` to identify one exact artifact
    kind and destination, its create/update state, path, SHA-256, final
    revision, Owner/execution-thread recipient, and publish status. For a
    passing record, verify the artifact was created or updated before
    completion, the path exists, its bytes hash to the recorded SHA-256, and
    its revision equals `scope.finalRevision`; a relative path is resolved from
    the record's directory, and a `workspace-path` destination must resolve to
    the same path. Run
    `python -B reference/validate_artifact_handoff.py <record.json>`; do not
    accept a claim of verification as proof. Missing credentials, path access,
    verification, handoff, or publish capability must name the exact blocker
    and capability. A requested publish failure requires a blocked final gate
    and cannot use `DESIRED_INFORMATION_ACQUIRED`; never report it as success.
    Record an unrequested publish as `not_requested`.
19. Require every worker ballot/result row (`workerCandidates`,
    `comparisonRows`, `selfImprovementRows`, and self-improvement batch
    receipts) to identify `workerRole`, `workerName`, `sessionId`, normalized
    `personality` (`baseline` when no overlay is active), `model`, and
    `effortSize`, plus catalog and runtime-resolution metadata for a resolved
    model. `not_exposed` may describe a blocked historical/unexecuted
    limitation, but cannot be a resolved packet/receipt or close a gate.
    Record `null` for unavailable effort/size; never infer omitted fields.
20. Require host-authenticated event resolution for every human decision,
    model override, commit authorization, and push authorization. Cross-check
    event ID, authenticated status, identity, scope fingerprint, and exact
    revision/ref. A worker-supplied or copied event string is not resolution.
## Record tiers and canonical form

Canonical JSON is the authoritative record. Generate Markdown from JSON only for
human review, export, or full-final presentation; do not maintain two
independent hand-authored records.

- `light-commit` PASS: compact receipt JSON with review mode, tier,
  packet/evidence hash, immutable scope, validation result, confidence, C/H
  status, and final outcome plus the single Owner terminal delivery
  classification. Omit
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

## Completion artifact and result handoff

The Owner owns completion even when a worker produced the content. Select the
exact artifact kind and destination; create or update it before completion;
verify its exact path, SHA-256, and revision against the final scope; then
deliver it to the Owner session or execution thread and record the precise
recipient/reference. A worker's result, a message admission, a successful
local write, and a publish attempt are distinct events and none implies the
others.

Report missing credentials, paths, verification support, recipient/handoff
support, and publish capability as separate blockers. If a requested publish
fails, preserve that failure in the artifact handoff, keep `finalGate.outcome`
at `BLOCK`, and select a non-success terminal delivery outcome. Do not mask a
publish failure by describing local file creation or Owner handoff as publish
success.

Templates: `reference/REVIEW_RECORD.md`, `reference/OWNER_DISPOSITION.md`, and `reference/PROVENANCE.md`.
Use `reference/REVIEW_RECORD.schema.json` only during structural record validation. JSON Schema validates shape; run the explicit semantic checks above as a separate deterministic step.
