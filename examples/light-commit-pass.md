# Worked example: light-commit PASS

Fictitious example only.

```json
{
  "skillVersion": "0.5.3",
  "reviewMode": "light-commit",
  "receipt": {
    "requestId": "ckp-example-001",
    "assignmentId": null,
    "sessionId": "ephemeral-debater-001",
    "workerRole": "Debater",
    "model": "mai-code-2-flash",
    "personality": "none",
    "independentLightReviewRequired": false,
    "project": "example-project",
    "branch": "feature/example",
    "reviewScopeFingerprint": "sha256:tree-and-diff-hash",
    "round": 0,
    "outcome": "PASS",
    "expectedOutcomeVocabulary": ["PASS", "BLOCK", "REVISIONS"]
  },
  "packet": {
    "packetId": "packet-example-001",
    "evidenceHash": "sha256:evidence-manifest-hash",
    "decision": "Add bounded input validation.",
    "proposal": "Reuse the existing validation framework.",
    "nonGoals": ["No API redesign"],
    "invariants": ["Reject malformed input without changing valid behavior"],
    "changedFiles": ["src/example.ps1"],
    "expectedOutcomeVocabulary": ["PASS", "BLOCK", "REVISIONS"],
    "terminalDeliveryOutcomeVocabulary": [
      "ACTIONABLE_SUGGESTIONS",
      "HUMAN_ADJUDICATION_REQUIRED",
      "AUTHORIZATION_TO_UPDATE_REQUESTED",
      "DESIRED_INFORMATION_ACQUIRED"
    ],
    "humanInput": null,
    "agentQuestions": [],
    "humanInputCorrelation": "no human input supplied",
    "comparisonRequired": false,
    "workerPersonalities": {
      "debater": "none",
      "owner": "none",
      "tieBreaker": "none",
      "helper": "none",
      "securitySpecialist": "none"
    },
    "personalitySource": "baseline-omitted",
    "modelConfiguration": {
      "ownerSessionId": "owner-001",
      "exactModel": "mai-code-2-flash",
      "modelSource": "inherit-current-session",
      "contextSizing": "inherit-current-session",
      "outputSizing": "inherit-current-session",
      "overrideReason": null
    },
    "persistence": { "mode": "ephemeral", "reason": null },
    "budget": {
      "inputCap": "inherit-current-session",
      "outputCap": "inherit-current-session",
      "actualInput": 3200,
      "actualOutput": 600,
      "overrideReason": null
    },
    "chunks": []
  },
  "scope": {
    "decision": "Bounded validation change",
    "baseRevision": "example-base",
    "reviewedRevision": "example-pending-tree",
    "finalRevision": "example-final-tree",
    "reviewDepth": "light-commit",
    "securityClassification": "none"
  },
  "participants": {
    "owner": { "identity": "Owner", "session": "owner-001", "model": "mai-code-2-flash" },
    "debater": { "identity": "Debater", "session": "ephemeral-debater-001", "model": "mai-code-2-flash" }
  },
  "ownerDelivery": {
    "classification": "DESIRED_INFORMATION_ACQUIRED",
    "summary": "The bounded validation change satisfies the reviewed invariant.",
    "artifactHandoff": {
      "artifactKind": "review-record",
      "artifactDestination": {
        "type": "workspace-path",
        "reference": "reference/review-record.json"
      },
      "path": "reference/review-record.json",
      "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
      "revision": "example-final-tree",
      "changeStatus": "created",
      "createdBeforeCompletion": true,
      "verificationStatus": "verified",
      "ownerHandoff": {
        "status": "delivered",
        "destination": "execution-thread",
        "reference": "example-execution-thread"
      },
      "publish": {
        "status": "not_requested",
        "reference": null
      },
      "blocker": null
    },
    "workerCandidates": [
      {
        "workerRole": "Debater",
        "workerName": "Ephemeral Debater 001",
        "sessionId": "ephemeral-debater-001",
        "personality": "baseline",
        "model": "mai-code-2-flash",
        "effortSize": "low",
        "receiptId": "ckp-example-001",
        "recommendedClassification": "DESIRED_INFORMATION_ACQUIRED",
        "evidence": "PASS receipt and parser validation result."
      }
    ],
    "comparisonSynthesis": "No competing findings or authority question remains.",
    "evidence": [
      "ckp-example-001",
      "parser exited 0 against the final tree"
    ],
    "limitations": ["The example proves only the scoped validation behavior."],
    "acquiredInformation": "The validation framework rejects malformed input without changing valid behavior."
  },
  "debater": {
    "outcome": "PASS",
    "confidence": 9,
    "strongestArgumentFor": null,
    "strongestArgumentAgainst": null
  },
  "blockers": [],
  "nonBlockingSuggestions": [],
  "validation": {
    "commands": [
      {
        "name": "parser",
        "command": "example parser command",
        "result": "exit 0",
        "finalRevision": true,
        "limitations": null
      }
    ],
    "limitations": []
  },
  "finalGate": {
    "outcome": "PASS",
    "pushExplicitlyAuthorized": false,
    "rollbackMaterialVerified": true,
    "recordComplete": true,
    "followUpRecord": null
  }
}
```

No full provenance or OWNER_DISPOSITION artifact is required because there are
no findings and no security trigger. A finding would upgrade this review to
`full-final` and require the full record. The example hash is illustrative; a
real record must pass `reference/validate_artifact_handoff.py`.
