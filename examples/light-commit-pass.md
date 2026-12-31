# Worked example: light-commit PASS

Fictitious example only.

```json
{
  "skillVersion": "0.5.4",
  "versionProvenance": {
    "requestedVersion": "0.5.4",
    "observedSkillVersion": "0.5.4",
    "packageContentHash": "e55d397526d30db11e38ab4a5f5a3f4c08399cac844877e99f9fa8ca0997451d",
    "availability": {
      "requested": true,
      "observed": true,
      "packageContent": true
    },
    "classification": "CERTIFIED",
    "limitation": null
  },
  "reviewMode": "light-commit",
  "receipt": {
    "versionProvenance": {
      "requestedVersion": "0.5.4",
      "observedSkillVersion": "0.5.4",
      "packageContentHash": "e55d397526d30db11e38ab4a5f5a3f4c08399cac844877e99f9fa8ca0997451d",
      "availability": {"requested": true, "observed": true, "packageContent": true},
      "classification": "CERTIFIED",
      "limitation": null
    },
    "requestId": "ckp-example-001",
    "assignmentId": null,
    "sessionId": "ephemeral-debater-001",
    "workerRole": "Debater",
    "provider": "github-copilot",
    "modelTier": "subagent-efficient",
    "model": "mai-code-2-flash",
    "effort": "low",
    "catalogPath": "reference/MODEL_CATALOG.json",
    "catalogRevision": "portable-tier-catalog-3",
    "catalogSha256": "d82ec0bb989efb26b46056382d60b4f0bfb5911228063bd76868068fccca80fd",
    "runtimeAvailability": {
      "available": true,
      "provider": "github-copilot",
      "model": "mai-code-2-flash",
      "effort": "low",
      "source": "copilot-runtime-model-status",
      "observedAt": "2026-11-21T00:00:00Z",
      "evidenceReference": "runtime-status-example-001",
      "hostAuthenticated": true
    },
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
    "versionProvenance": {
      "requestedVersion": "0.5.4",
      "observedSkillVersion": "0.5.4",
      "packageContentHash": "e55d397526d30db11e38ab4a5f5a3f4c08399cac844877e99f9fa8ca0997451d",
      "availability": {"requested": true, "observed": true, "packageContent": true},
      "classification": "CERTIFIED",
      "limitation": null
    },
    "packetId": "packet-example-001",
    "evidenceHash": "16d4feb73e523824c676d7d62ad7c7807bef564458dacb682355b635ddb80a1d",
    "evidenceManifest": {
      "scopeFingerprint": "sha256:example-scope",
      "aggregateHash": "16d4feb73e523824c676d7d62ad7c7807bef564458dacb682355b635ddb80a1d",
      "references": [
        {
          "artifactId": "example-evidence",
          "locator": "example://bounded-validation",
          "trackedFile": false,
          "available": true,
          "contentHash": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
          "scopeFingerprint": "sha256:example-scope",
          "limitation": null
        }
      ]
    },
    "packetTier": "compact-light",
    "contextManifest": {
      "modelFiles": [
        {
          "path": "SKILL.md",
          "contentHash": "82d2d50964d37ff99111c444115f5de9a9c5b6a359f8c4710cdb5a510928f59c",
          "bytes": 9750,
          "lines": 201
        },
        {
          "path": "reference/DEBATER.md",
          "contentHash": "4e403cf870262ab9a4942e2b8b5d3ea7300f95077f1c6d7e19abc76001e2b2ba",
          "bytes": 4936,
          "lines": 126
        }
      ],
      "excludedFiles": [
        {
          "path": "reference/REVIEW_RECORD.schema.json",
          "reason": "Validation-only; not ordinary model context."
        },
        {
          "path": "reference/validate_packet_contract.py",
          "reason": "Validation-only; not ordinary model context."
        },
        {
          "path": "reference/validate_artifact_handoff.py",
          "reason": "Validation-only; not ordinary model context."
        },
        {
          "path": "reference/validate_no_write_receipts.py",
          "reason": "Validation-only; not ordinary model context."
        },
        {
          "path": "reference/REVIEW_RECORD.md",
          "reason": "Template; not ordinary model context."
        },
        {
          "path": "reference/OWNER_DISPOSITION.md",
          "reason": "Template; not ordinary model context."
        },
        {
          "path": "reference/PROVENANCE.md",
          "reason": "Template; not ordinary model context."
        }
      ],
      "reviewedRevision": "example-pending-tree",
      "modelBytes": 14686,
      "modelLines": 327
    },
    "decision": "Add bounded input validation.",
    "proposal": "Reuse the existing validation framework.",
    "nonGoals": ["No API redesign"],
    "invariants": ["Reject malformed input without changing valid behavior"],
    "securityClassification": "none",
    "baseRevision": "example-base",
    "reviewedRevision": "example-pending-tree",
    "scopeFingerprint": "sha256:example-scope",
    "validationState": {
      "status": "complete",
      "limitations": []
    },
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
      "requestedTier": "subagent-efficient",
      "resolvedProvider": "github-copilot",
      "resolvedModel": "mai-code-2-flash",
      "resolvedEffort": "low",
      "catalogPath": "reference/MODEL_CATALOG.json",
      "catalogRevision": "portable-tier-catalog-3",
      "catalogSha256": "d82ec0bb989efb26b46056382d60b4f0bfb5911228063bd76868068fccca80fd",
      "runtimeAvailability": {
        "available": true,
        "provider": "github-copilot",
        "model": "mai-code-2-flash",
        "effort": "low",
        "source": "copilot-runtime-model-status",
        "observedAt": "2026-11-21T00:00:00Z",
        "evidenceReference": "runtime-status-example-001",
        "hostAuthenticated": true
      },
      "resolutionSource": "catalog-default",
      "modelSource": "catalog-default",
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
    "reviewScopeFingerprint": "sha256:example-scope",
    "reviewDepth": "light-commit",
    "securityClassification": "none"
  },
  "participants": {
    "owner": { "identity": "Owner", "session": "owner-001", "modelTier": "baseline-efficient", "provider": "github-copilot", "model": "mai-code-2", "effort": "medium", "catalogPath": "reference/MODEL_CATALOG.json", "catalogRevision": "portable-tier-catalog-3", "catalogSha256": "d82ec0bb989efb26b46056382d60b4f0bfb5911228063bd76868068fccca80fd", "runtimeAvailability": { "available": true, "provider": "github-copilot", "model": "mai-code-2", "effort": "medium", "source": "copilot-runtime-model-status", "observedAt": "2026-11-21T00:00:00Z", "evidenceReference": "owner-runtime-status-example-001", "hostAuthenticated": true }, "personality": "none" },
    "debater": { "identity": "Debater", "session": "ephemeral-debater-001", "modelTier": "subagent-efficient", "provider": "github-copilot", "model": "mai-code-2-flash", "effort": "low", "catalogPath": "reference/MODEL_CATALOG.json", "catalogRevision": "portable-tier-catalog-3", "catalogSha256": "d82ec0bb989efb26b46056382d60b4f0bfb5911228063bd76868068fccca80fd", "runtimeAvailability": { "available": true, "provider": "github-copilot", "model": "mai-code-2-flash", "effort": "low", "source": "copilot-runtime-model-status", "observedAt": "2026-11-21T00:00:00Z", "evidenceReference": "runtime-status-example-001", "hostAuthenticated": true }, "personality": "none" }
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
        "provider": "github-copilot",
        "modelTier": "subagent-efficient",
        "model": "mai-code-2-flash",
        "effort": "low",
        "catalogPath": "reference/MODEL_CATALOG.json",
        "catalogRevision": "portable-tier-catalog-3",
        "catalogSha256": "d82ec0bb989efb26b46056382d60b4f0bfb5911228063bd76868068fccca80fd",
        "runtimeAvailability": {
          "available": true,
          "provider": "github-copilot",
          "model": "mai-code-2-flash",
          "effort": "low",
          "source": "copilot-runtime-model-status",
          "observedAt": "2026-11-21T00:00:00Z",
          "evidenceReference": "runtime-status-example-001",
          "hostAuthenticated": true
        },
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
