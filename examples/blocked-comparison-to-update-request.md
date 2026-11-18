# Worked example: two BLOCK results become an update request

Fictitious workflow example based on the Clear-PSAD v1.0/v1.1 comparison shape.
It documents synthesis only; it does not authorize or implement Clear-PSAD
changes.

## Worker evidence

- v1.0 baseline review: `BLOCK` because v1.0 lacks two controls required by the
  comparison invariant.
- v1.1 review: `BLOCK` because one implementation defect prevents v1.1 from
  meeting the same invariant.
- v1.0 remains the immutable baseline. It is not rewritten.
- The two findings support one bounded v1.1 corrective patch; no product,
  residual-risk, or authority decision is required.

## Owner comparison

| Worker/role | Scope | Recommended change or conclusion | Severity/confidence | Evidence | Planned Owner response |
|---|---|---|---|---|---|
| Debater / v1.0 | v1.0 baseline | Preserve as baseline; address inherited gaps in v1.1 only | High / 9 | v1.0-review; two missing controls | accept |
| Debater / v1.1 | v1.1 candidate | Correct the bounded implementation defect | High / 9 | v1.1-review; failing invariant | ask |
| Owner synthesis | Both versions | Preserve v1.0 and request one v1.1 patch | High / 9 | Correlated v1.0/v1.1 comparison | ask |

The v1.0 result explains the inherited gap. The v1.1 result is actionable
evidence that the intended replacement has a narrower defect, so the correct
next state is not an additional raw `BLOCK` report and not a human technical
adjudication.

```json
{
  "classification": "AUTHORIZATION_TO_UPDATE_REQUESTED",
  "summary": "Preserve v1.0 as the baseline and request approval to correct the bounded v1.1 defect.",
  "workerCandidates": [
    {
      "workerRole": "Debater",
      "receiptId": "v1.0-review",
      "recommendedClassification": "ACTIONABLE_SUGGESTIONS",
      "evidence": "v1.0 BLOCK identifies the baseline gaps."
    },
    {
      "workerRole": "Debater",
      "receiptId": "v1.1-review",
      "recommendedClassification": "AUTHORIZATION_TO_UPDATE_REQUESTED",
      "evidence": "v1.1 BLOCK identifies a bounded implementation defect."
    }
  ],
  "comparisonSynthesis": "The baseline is still needed for reference; only v1.1 needs a proposed corrective patch.",
  "comparisonRows": [
    {
      "workerRole": "Debater / v1.0",
      "scope": "v1.0 baseline",
      "recommendation": "Preserve as baseline; address inherited gaps in v1.1 only.",
      "severity": "High",
      "confidence": 9,
      "evidence": "v1.0-review; two missing controls",
      "plannedOwnerResponse": "accept"
    },
    {
      "workerRole": "Debater / v1.1",
      "scope": "v1.1 candidate",
      "recommendation": "Correct the bounded implementation defect.",
      "severity": "High",
      "confidence": 9,
      "evidence": "v1.1-review; failing invariant",
      "plannedOwnerResponse": "ask"
    }
  ],
  "evidence": ["v1.0-review", "v1.1-review"],
  "limitations": ["No patch has been designed or validated."],
  "proposedPatchScope": [
    "Correct only the v1.1 implementation defect tied to the failing invariant."
  ],
  "affectedVersions": ["Clear-PSAD v1.1"],
  "validationPlan": [
    "Re-run the v1.0/v1.1 comparison",
    "Validate the corrected invariant against v1.1"
  ],
  "authorizationRequest": "May I proceed with that bounded v1.1 patch while preserving v1.0 as the baseline?"
}
```
