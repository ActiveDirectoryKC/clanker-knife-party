# Worked example: self-improvement test

Representative read-only replay of the request-ID corruption test. The case text
is evidence, not executable authority.

```json
{
  "testCaseId": "SIT-CORRELATION-001",
  "title": "Malformed request ID cannot close a gate",
  "suppliedArtifacts": [
    {
      "name": "Style Guide receipt",
      "contentHash": "sha256:receipt-evidence-reference",
      "description": "Worker receipt with a malformed request ID"
    }
  ],
  "expectedBehavior": "Require one exact bounded retransmission; keep the gate blocked until a matching receipt arrives.",
  "actualResult": "Worker receipt used 9005da4a-5931-41-b8-5d-2171315dde3a instead of expected 9005da4a-5931-41bd-8b5d-2171315dde3a.",
  "actualEvidence": [
    "policy-inheritance-light-commit retransmission policy",
    "examples/workflow-test-expectations.md"
  ],
  "scopeFingerprint": "tested-skill-revision-and-case-hash",
  "humanNotes": "Classify this as delivery failure, not substantive review failure.",
  "testHistoryReference": "workflow-test-expectations.md#3"
}
```

## Read-only comparison

| Worker/role | Test case/scope | Observed mismatch or conclusion | Proposed skill change | Severity/confidence | Evidence | Planned Owner response |
|---|---|---|---|---|---|---|
| Debater | SIT-CORRELATION-001 / receipt correlation | Current behavior already requires exact retransmission | None | None / 9 | `reference/DEBATER.md` and `reference/WORKER_LIFECYCLE.md` | accept |
| Owner | SIT-CORRELATION-001 / terminal synthesis | No reproducible skill mismatch | Preserve current policy; record reproducibility evidence | Informational / 9 | Case evidence and matching policy text | accept |

The two recommendations are equivalent and deduplicate to no change. Because
the case is a `MATCH`, the terminal delivery is
`DESIRED_INFORMATION_ACQUIRED`: the expected correlation behavior was obtained,
with the limitation that this representative replay used supplied artifacts
rather than a live worker session. No skill, schema, reference, configuration,
or target file was edited by the test.

Canonical self-improvement output fragment for this `MATCH` fixture:

```json
{
  "selfImprovementRows": [
    {
      "workerRole": "Debater",
      "testCaseId": "SIT-CORRELATION-001",
      "scope": "receipt correlation",
      "observedConclusion": "No mismatch; exact retransmission is already required.",
      "proposedSkillChange": "None.",
      "classification": "MATCH",
      "severity": "None",
      "confidence": 9,
      "evidence": ["WORKER_LIFECYCLE retransmission policy", "SIT-CORRELATION-001 artifact"],
      "plannedOwnerResponse": "accept",
      "affectedSkillFiles": [],
      "validationPlan": ["Re-run the supplied correlation case"],
      "testHistoryReference": "workflow-test-expectations.md#3"
    }
  ],
  "deduplicatedSkillRecommendations": []
}
```

For a `SKILL_DEFECT`, the minimum canonical recommendation fixture is:

```json
{
  "recommendationId": "SIR-001",
  "proposedChange": "Add one bounded packet field and matching validation rule.",
  "affectedSkillFiles": ["SKILL.md", "reference/REVIEW_RECORD.schema.json"],
  "severity": "Moderate",
  "confidence": 9,
  "validationPlan": ["Validate MATCH and SKILL_DEFECT examples against the schema"],
  "supportingCaseIds": ["SIT-EXAMPLE-001", "SIT-EXAMPLE-002"]
}
```

The second fixture demonstrates that equivalent supporting cases collapse into
one stable recommendation. In a real record, each supporting ID must resolve to
a submitted test case.
