import copy
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from jsonschema import Draft202012Validator


root = Path(__file__).resolve().parents[1]
catalog_sha256 = hashlib.sha256(
    (root / "reference" / "MODEL_CATALOG.json").read_bytes()
).hexdigest()
runtime_availability = {
    "available": True,
    "provider": "github-copilot",
    "model": "mai-code-2-flash",
    "effort": "low",
    "source": "copilot-runtime-model-status",
    "observedAt": "2026-11-21T00:00:00Z",
    "evidenceReference": "runtime-status-001",
    "hostAuthenticated": True,
}
owner_runtime_availability = {
    "available": True,
    "provider": "github-copilot",
    "model": "mai-code-2",
    "effort": "medium",
    "source": "copilot-runtime-model-status",
    "observedAt": "2026-11-21T00:00:00Z",
    "evidenceReference": "owner-runtime-status-001",
    "hostAuthenticated": True,
}
tie_runtime_availability = {
    "available": True,
    "provider": "github-copilot",
    "model": "claude-sonnet-5.5",
    "effort": "medium",
    "source": "copilot-runtime-model-status",
    "observedAt": "2026-11-21T00:00:00Z",
    "evidenceReference": "tie-runtime-status-001",
    "hostAuthenticated": True,
}
version_provenance = {
    "requestedVersion": "0.5.4",
    "observedSkillVersion": "0.5.4",
    "packageContentHash": "b1cc4cbf65a7f357083ba31305907149eefdb15a7f73cfc17f103ef5bd115c58",
    "availability": {
        "requested": True,
        "observed": True,
        "packageContent": True,
    },
    "classification": "CERTIFIED",
    "limitation": None,
}
schema = json.loads(
    (root / "reference" / "REVIEW_RECORD.schema.json").read_text(encoding="utf-8")
)
validator_path = root / "reference" / "validate_packet_contract.py"
no_write_validator_path = root / "reference" / "validate_no_write_receipts.py"
packet_schema = copy.deepcopy(schema["properties"]["packet"])
packet_schema["$defs"] = schema["$defs"]
packet_validator = Draft202012Validator(packet_schema)

scope_fingerprint = "scope-001"
tracked_evidence_path = "SKILL.md"
tracked_evidence_hash = hashlib.sha256(
    (root / tracked_evidence_path).read_bytes()
).hexdigest()
evidence_references = [
    {
        "artifactId": "evidence-001",
        "locator": tracked_evidence_path,
        "trackedFile": True,
        "available": True,
        "contentHash": tracked_evidence_hash,
        "scopeFingerprint": scope_fingerprint,
        "limitation": None,
    }
]
evidence_hash = hashlib.sha256(
    json.dumps(evidence_references, sort_keys=True, separators=(",", ":")).encode(
        "utf-8"
    )
).hexdigest()

base_packet = {
    "packetId": "packet-001",
    "evidenceHash": evidence_hash,
    "versionProvenance": copy.deepcopy(version_provenance),
    "evidenceManifest": {
        "scopeFingerprint": scope_fingerprint,
        "aggregateHash": evidence_hash,
        "references": evidence_references,
    },
    "packetTier": "compact-light",
    "decision": "Validate bounded packet tiers.",
    "proposal": "Use only required mode context.",
    "nonGoals": [],
    "invariants": ["Read-only and correlated."],
    "securityClassification": "none",
    "baseRevision": "0.5.3",
    "reviewedRevision": "WORKTREE",
    "scopeFingerprint": scope_fingerprint,
    "validationState": {"status": "complete", "limitations": []},
    "changedFiles": ["reference/REVIEW_RECORD.schema.json"],
    "expectedOutcomeVocabulary": ["PASS", "BLOCK", "REVISIONS"],
    "terminalDeliveryOutcomeVocabulary": [
        "ACTIONABLE_SUGGESTIONS",
        "HUMAN_ADJUDICATION_REQUIRED",
        "AUTHORIZATION_TO_UPDATE_REQUESTED",
        "DESIRED_INFORMATION_ACQUIRED",
    ],
    "humanInput": None,
    "agentQuestions": [],
    "humanInputCorrelation": "No human input supplied.",
    "comparisonRequired": False,
    "modelConfiguration": {
        "ownerSessionId": "owner-001",
        "requestedTier": "subagent-efficient",
        "resolvedProvider": "github-copilot",
        "resolvedModel": "mai-code-2-flash",
        "resolvedEffort": "low",
        "catalogPath": "reference/MODEL_CATALOG.json",
        "catalogRevision": "portable-tier-catalog-3",
        "catalogSha256": catalog_sha256,
        "runtimeAvailability": copy.deepcopy(runtime_availability),
        "resolutionSource": "catalog-default",
        "modelSource": "catalog-default",
        "contextSizing": "inherit-current-session",
        "outputSizing": "inherit-current-session",
        "overrideReason": None,
    },
    "contextManifest": {
        "modelFiles": [
            {
                "path": "SKILL.md",
                "contentHash": tracked_evidence_hash,
                "bytes": (root / "SKILL.md").stat().st_size,
                "lines": len(
                    (root / "SKILL.md").read_text(encoding="utf-8-sig").splitlines()
                ),
            },
            {
                "path": "reference/DEBATER.md",
                "contentHash": hashlib.sha256(
                    (root / "reference" / "DEBATER.md").read_bytes()
                ).hexdigest(),
                "bytes": (root / "reference" / "DEBATER.md").stat().st_size,
                "lines": len(
                    (root / "reference" / "DEBATER.md")
                    .read_text(encoding="utf-8-sig")
                    .splitlines()
                ),
            },
        ],
        "excludedFiles": [
            {
                "path": "reference/REVIEW_RECORD.schema.json",
                "reason": "Validation-only context.",
            },
            {"path": "reference/validate_packet_contract.py", "reason": "Validation-only context."},
            {"path": "reference/validate_artifact_handoff.py", "reason": "Validation-only context."},
            {"path": "reference/validate_no_write_receipts.py", "reason": "Validation-only context."},
            {"path": "reference/REVIEW_RECORD.md", "reason": "Validation-only template."},
            {"path": "reference/OWNER_DISPOSITION.md", "reason": "Validation-only template."},
            {"path": "reference/PROVENANCE.md", "reason": "Validation-only template."},
        ],
        "reviewedRevision": "WORKTREE",
        "modelBytes": (root / "SKILL.md").stat().st_size
        + (root / "reference" / "DEBATER.md").stat().st_size,
        "modelLines": len(
            (root / "SKILL.md").read_text(encoding="utf-8-sig").splitlines()
        )
        + len(
            (root / "reference" / "DEBATER.md")
            .read_text(encoding="utf-8-sig")
            .splitlines()
        ),
    },
    "workerPersonalities": {"debater": "none"},
    "personalitySource": "baseline-omitted",
    "persistence": {"mode": "ephemeral", "reason": None},
}

assert "packetTier" in packet_schema["required"]
assert "contextManifest" in packet_schema["required"]
packet_validator.validate(base_packet)

for tier in ("complete-full", "self-improvement"):
    representative = copy.deepcopy(base_packet)
    representative["packetTier"] = tier
    if tier == "self-improvement":
        representative["comparisonRequired"] = True
        representative["selfImprovementTriggers"] = {
            "batching": False,
            "noWrite": False,
            "telemetry": False,
            "optimization": False,
        }
        representative["selfImprovementTestCases"] = [
            {
                "testCaseId": "SIT-001",
                "title": "Representative self-improvement case",
                "suppliedArtifacts": [
                    {
                        "name": "evidence-001",
                        "contentHash": "sha256:artifact-001",
                        "description": "Representative supplied evidence.",
                    }
                ],
                "actualResult": "MATCH",
                "actualEvidence": ["evidence-001"],
                "scopeFingerprint": "scope-001",
                "testHistoryReference": "history-001",
            }
        ]
    packet_validator.validate(representative)

root_validator = Draft202012Validator(schema)

light_record = {
    "reviewMode": "light-commit",
    "packet": copy.deepcopy(base_packet),
}
light_errors = list(root_validator.iter_errors(light_record))
assert not any(
    list(error.absolute_path)[0:1] == ["packet"]
    and "packetTier" in str(error)
    for error in light_errors
)

wrong_tier = copy.deepcopy(light_record)
wrong_tier["packet"]["packetTier"] = "complete-full"
assert any(
    list(error.absolute_path)[0:2] == ["packet", "packetTier"]
    and "compact-light" in error.message
    for error in root_validator.iter_errors(wrong_tier)
)

full_record = {
    "reviewMode": "full-final",
    "packet": copy.deepcopy(base_packet),
}
full_record["packet"]["packetTier"] = "complete-full"
full_record["packet"]["selfImprovementTestCases"] = []
assert any(
    list(error.absolute_path)[0:2] == ["packet", "selfImprovementTestCases"]
    for error in root_validator.iter_errors(full_record)
)

example_text = (root / "examples" / "light-commit-pass.md").read_text(
    encoding="utf-8"
)
example_record = json.loads(
    example_text.split("```json\n", 1)[1].split("\n```", 1)[0]
)
root_validator.validate(example_record)
for context_entry in example_record["packet"]["contextManifest"]["modelFiles"]:
    context_content = (root / context_entry["path"]).read_bytes()
    assert context_entry["contentHash"] == hashlib.sha256(
        context_content
    ).hexdigest()
    assert context_entry["bytes"] == len(context_content)
    assert context_entry["lines"] == len(
        context_content.decode("utf-8-sig").splitlines()
    )
assert example_record["packet"]["contextManifest"]["modelBytes"] == sum(
    entry["bytes"]
    for entry in example_record["packet"]["contextManifest"]["modelFiles"]
)
assert example_record["packet"]["contextManifest"]["modelLines"] == sum(
    entry["lines"]
    for entry in example_record["packet"]["contextManifest"]["modelFiles"]
)
minimal_self = copy.deepcopy(example_record)
minimal_self["reviewMode"] = "self-improvement-test"
minimal_self["packet"]["packetTier"] = "self-improvement"
minimal_self["packet"]["comparisonRequired"] = True
minimal_self["packet"]["selfImprovementTestCases"] = [
    {
        "testCaseId": "SIT-MINIMAL",
        "title": "One-case analysis",
        "suppliedArtifacts": [
            {
                "name": "minimal-evidence",
                "contentHash": "sha256:example-evidence",
                "description": "Minimal representative evidence.",
            }
        ],
        "actualResult": "Expected behavior observed.",
        "actualEvidence": ["example-evidence"],
        "scopeFingerprint": "sha256:example-scope",
        "testHistoryReference": "history-minimal-001",
    }
]
minimal_self["packet"]["selfImprovementTriggers"] = {
    "batching": False,
    "noWrite": False,
    "telemetry": False,
    "optimization": False,
}
minimal_self["scope"]["reviewDepth"] = "self-improvement-test"
minimal_self["ownerDelivery"]["selfImprovementRows"] = [
    {
        "workerRole": "Debater",
        "workerName": "Ephemeral Debater 001",
        "sessionId": "ephemeral-debater-001",
        "personality": "baseline",
        "model": "mai-code-2-flash",
        "provider": "github-copilot",
        "modelTier": "subagent-efficient",
        "effort": "low",
        "catalogPath": "reference/MODEL_CATALOG.json",
        "catalogRevision": "portable-tier-catalog-3",
        "catalogSha256": catalog_sha256,
        "runtimeAvailability": copy.deepcopy(runtime_availability),
        "effortSize": "low",
        "testCaseId": "SIT-MINIMAL",
        "scope": "sha256:example-scope",
        "observedConclusion": "Expected behavior observed.",
        "proposedSkillChange": "No change.",
        "classification": "MATCH",
        "severity": "None",
        "confidence": 10,
        "evidence": ["example-evidence"],
        "plannedOwnerResponse": "accept",
        "affectedSkillFiles": [],
        "validationPlan": ["Retain static evidence."],
        "testHistoryReference": "history-minimal-001",
    }
]
minimal_self["ownerDelivery"]["deduplicatedSkillRecommendations"] = []
minimal_self["ownerDelivery"]["comparisonRows"] = [
    {
        "workerRole": "Debater",
        "workerName": "Ephemeral Debater 001",
        "sessionId": "ephemeral-debater-001",
        "personality": "baseline",
        "model": "mai-code-2-flash",
        "provider": "github-copilot",
        "modelTier": "subagent-efficient",
        "effort": "low",
        "catalogPath": "reference/MODEL_CATALOG.json",
        "catalogRevision": "portable-tier-catalog-3",
        "catalogSha256": catalog_sha256,
        "runtimeAvailability": copy.deepcopy(runtime_availability),
        "effortSize": "low",
        "scope": "sha256:example-scope",
        "recommendation": "No change.",
        "severity": "None",
        "confidence": 10,
        "evidence": "example-evidence",
        "plannedOwnerResponse": "accept",
    }
]
root_validator.validate(minimal_self)
assert "selfImprovementBatches" not in minimal_self
assert "usageTelemetry" not in minimal_self
assert "contextOptimization" not in minimal_self

unavailable_telemetry = copy.deepcopy(minimal_self)
unavailable_telemetry["packet"]["selfImprovementTriggers"]["telemetry"] = True
unavailable_telemetry["usageTelemetry"] = {
    "availability": False,
    "source": None,
    "inputTokens": None,
    "outputTokens": None,
    "cost": None,
    "limitations": ["Harness did not expose telemetry."],
}
root_validator.validate(unavailable_telemetry)

model_policy_bytes = json.dumps(
    base_packet["modelConfiguration"], sort_keys=True, separators=(",", ":")
).encode("utf-8")
model_policy_hash = hashlib.sha256(model_policy_bytes).hexdigest()
packet_without_resume = copy.deepcopy(base_packet)
packet_bytes = json.dumps(
    packet_without_resume, sort_keys=True, separators=(",", ":")
).encode("utf-8")
packet_hash = hashlib.sha256(packet_bytes).hexdigest()
resume = {
    "assignmentId": "assignment-001",
    "requestId": "request-001",
    "sessionId": "worker-001",
    "workerName": "Debater",
    "workerRole": "Debater",
    "effectiveModel": "mai-code-2-flash",
    "effectiveProvider": "github-copilot",
    "effectiveTier": "subagent-efficient",
    "modelPolicyFingerprint": model_policy_hash,
    "scopeFingerprint": "scope-001",
    "evidenceFingerprint": base_packet["evidenceHash"],
    "receiptHash": "",
    "packetId": base_packet["packetId"],
    "packetHash": packet_hash,
    "round": 0,
    "nextAction": "Retransmit original result",
    "recomputed": False,
    "workerReplaced": False,
    "findingMutated": False,
}
compatibility_input = {
    "assignmentId": resume["assignmentId"],
    "requestId": resume["requestId"],
    "sessionId": resume["sessionId"],
    "workerName": resume["workerName"],
    "workerRole": resume["workerRole"],
    "effectiveProvider": resume["effectiveProvider"],
    "effectiveTier": resume["effectiveTier"],
    "effectiveModel": resume["effectiveModel"],
    "modelPolicyFingerprint": resume["modelPolicyFingerprint"],
    "scopeFingerprint": resume["scopeFingerprint"],
    "evidenceFingerprint": resume["evidenceFingerprint"],
    "packetId": resume["packetId"],
    "packetHash": resume["packetHash"],
    "round": resume["round"],
}
compatibility_bytes = json.dumps(
    compatibility_input, sort_keys=True, separators=(",", ":")
).encode("utf-8")
resume["compatibilityFingerprint"] = hashlib.sha256(
    compatibility_bytes
).hexdigest()

semantic_record = {
    "reviewMode": "light-commit",
    "packet": copy.deepcopy(base_packet),
    "receipt": {
        "requestId": "request-001",
        "assignmentId": "assignment-001",
        "sessionId": "worker-001",
        "workerRole": "Debater",
        "model": "mai-code-2-flash",
        "provider": "github-copilot",
        "modelTier": "subagent-efficient",
        "effort": "low",
        "catalogPath": "reference/MODEL_CATALOG.json",
        "catalogRevision": "portable-tier-catalog-3",
        "catalogSha256": catalog_sha256,
        "runtimeAvailability": copy.deepcopy(runtime_availability),
        "reviewScopeFingerprint": "scope-001",
        "round": 0,
    },
    "scope": {
        "decision": "Packet contract test",
        "baseRevision": "0.5.3",
        "reviewedRevision": "WORKTREE",
        "finalRevision": "WORKTREE",
        "reviewScopeFingerprint": "scope-001",
        "reviewDepth": "light-commit",
        "securityClassification": "none",
    },
    "participants": {
        "owner": {
            "identity": "Owner",
            "session": "owner-001",
            "model": "mai-code-2",
            "provider": "github-copilot",
            "modelTier": "baseline-efficient",
            "effort": "medium",
            "catalogPath": "reference/MODEL_CATALOG.json",
            "catalogRevision": "portable-tier-catalog-3",
            "catalogSha256": catalog_sha256,
            "runtimeAvailability": copy.deepcopy(owner_runtime_availability),
        },
        "debater": {
            "identity": "Debater",
            "session": "worker-001",
            "model": "mai-code-2-flash",
            "provider": "github-copilot",
            "modelTier": "subagent-efficient",
            "effort": "low",
            "catalogPath": "reference/MODEL_CATALOG.json",
            "catalogRevision": "portable-tier-catalog-3",
            "catalogSha256": catalog_sha256,
            "runtimeAvailability": copy.deepcopy(runtime_availability),
        }
    },
}
receipt_hash = hashlib.sha256(
    json.dumps(
        semantic_record["receipt"], sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
).hexdigest()
resume["receiptHash"] = receipt_hash
compatibility_input["receiptHash"] = receipt_hash
resume["compatibilityFingerprint"] = hashlib.sha256(
    json.dumps(compatibility_input, sort_keys=True, separators=(",", ":")).encode(
        "utf-8"
    )
).hexdigest()
semantic_record["packet"]["resumeState"] = resume
duplicate_resume_packet = copy.deepcopy(semantic_record["packet"])
duplicate_resume_packet["resumeStateDuplicate"] = copy.deepcopy(resume)
assert any(packet_validator.iter_errors(duplicate_resume_packet))

with tempfile.TemporaryDirectory() as temporary_directory:
    record_path = Path(temporary_directory) / "record.json"
    record_path.write_text(json.dumps(semantic_record), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(validator_path), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr + result.stdout

    batching_only_record = {
        "packet": {
            "selfImprovementTriggers": {
                "batching": True,
                "noWrite": False,
                "telemetry": False,
                "optimization": False,
            }
        },
        "selfImprovementBatches": [
            {
                "selectedCaseIds": ["SIT-BATCHING"],
                "batchSize": 1,
            }
        ],
    }
    record_path.write_text(json.dumps(batching_only_record), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(no_write_validator_path), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr + result.stdout
    for changed_field, changed_value in (
        ("workerRole", "Tie-Breaker"),
        ("effectiveModel", "different-model"),
        ("workerName", "Other Debater"),
        ("sessionId", "different-worker"),
        ("receiptHash", "0" * 64),
    ):
        invalid_record = copy.deepcopy(semantic_record)
        invalid_record["packet"]["resumeState"][changed_field] = changed_value
        record_path.write_text(json.dumps(invalid_record), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-B", str(validator_path), str(record_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 1, changed_field

    invalid_resolution_records = []
    stale_catalog = copy.deepcopy(semantic_record)
    stale_catalog["packet"]["modelConfiguration"]["catalogRevision"] = "stale"
    invalid_resolution_records.append(stale_catalog)
    stale_catalog_hash = copy.deepcopy(semantic_record)
    stale_catalog_hash["packet"]["modelConfiguration"]["catalogSha256"] = "0" * 64
    invalid_resolution_records.append(stale_catalog_hash)
    unavailable_runtime = copy.deepcopy(semantic_record)
    unavailable_runtime["packet"]["modelConfiguration"]["runtimeAvailability"][
        "available"
    ] = False
    invalid_resolution_records.append(unavailable_runtime)
    unauthenticated_runtime = copy.deepcopy(semantic_record)
    unauthenticated_runtime["packet"]["modelConfiguration"]["runtimeAvailability"][
        "hostAuthenticated"
    ] = False
    invalid_resolution_records.append(unauthenticated_runtime)
    unavailable_model = copy.deepcopy(semantic_record)
    unavailable_model["packet"]["modelConfiguration"][
        "resolvedModel"
    ] = "unlisted-model"
    invalid_resolution_records.append(unavailable_model)
    wrong_tier = copy.deepcopy(semantic_record)
    wrong_tier["packet"]["workerPersonalities"]["debater"] = "fuckoff"
    invalid_resolution_records.append(wrong_tier)
    for invalid_record in invalid_resolution_records:
        record_path.write_text(json.dumps(invalid_record), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-B", str(validator_path), str(record_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 1, result.stderr + result.stdout

    override_record = copy.deepcopy(semantic_record)
    override_record["packet"].pop("resumeState")
    override_record["packet"]["workerPersonalities"]["debater"] = "sycophant"
    override_record["packet"]["modelConfiguration"].update(
        {
            "requestedTier": "creative-strong",
            "resolvedModel": "claude-sonnet-5.5",
            "resolvedEffort": "medium",
            "resolutionSource": "explicit-human-override",
            "modelSource": "explicit-human-override",
            "overrideDecisionId": "override-001",
            "overrideReason": "Human-selected stronger creative review.",
            "approverIdentity": "example-human",
            "approvalEventId": "event-001",
            "approvalTextHash": "b" * 64,
            "approvalTimestamp": "2026-11-21T00:00:00Z",
            "runtimeAvailability": {
                "available": True,
                "provider": "github-copilot",
                "model": "claude-sonnet-5.5",
                "effort": "medium",
                "source": "copilot-runtime-model-status",
                "observedAt": "2026-11-21T00:00:00Z",
                "evidenceReference": "runtime-status-creative-strong",
                "hostAuthenticated": True,
            },
        }
    )
    override_record["receipt"]["model"] = "claude-sonnet-5.5"
    override_record["receipt"]["modelTier"] = "creative-strong"
    override_record["receipt"]["effort"] = "medium"
    override_record["receipt"]["runtimeAvailability"] = copy.deepcopy(
        override_record["packet"]["modelConfiguration"]["runtimeAvailability"]
    )
    override_record["participants"]["debater"].update(
        {
            "model": "claude-sonnet-5.5",
            "modelTier": "creative-strong",
            "effort": "medium",
            "runtimeAvailability": copy.deepcopy(
                override_record["packet"]["modelConfiguration"][
                    "runtimeAvailability"
                ]
            ),
        }
    )
    record_path.write_text(json.dumps(override_record), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(validator_path), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 1, "Override must require a matching decision."
    override_record["modelOverrideDecisions"] = [
        {
            "decisionId": "override-001",
            "identity": "example-human",
            "workerRole": "Debater",
            "requestedTier": "creative-strong",
            "resolvedProvider": "github-copilot",
            "resolvedModel": "claude-sonnet-5.5",
            "resolvedEffort": "medium",
            "catalogPath": "reference/MODEL_CATALOG.json",
            "catalogRevision": "portable-tier-catalog-3",
            "catalogSha256": catalog_sha256,
            "runtimeAvailability": {
                "available": True,
                "provider": "github-copilot",
                "model": "claude-sonnet-5.5",
                "effort": "medium",
                "source": "copilot-runtime-model-status",
                "observedAt": "2026-11-21T00:00:00Z",
                "evidenceReference": "runtime-status-creative-strong",
                "hostAuthenticated": True,
            },
            "scopeFingerprint": "scope-001",
            "approvalEvent": "event-001",
            "approvalTextHash": "b" * 64,
            "hostEventResolution": {
                "source": "copilot-current-session",
                "eventId": "event-001",
                "authenticated": True,
                "scopeFingerprint": "scope-001",
                "identity": "example-human",
            },
            "timestamp": "2026-11-21T00:00:00Z",
            "reason": "Human-selected stronger creative review.",
        }
    ]
    record_path.write_text(json.dumps(override_record), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(validator_path), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr + result.stdout

    override_mismatch_fields = {
        "workerRole": "Tie-Breaker",
        "requestedTier": "creative",
        "resolvedProvider": "other-provider",
        "resolvedModel": "other-model",
        "resolvedEffort": "high",
        "catalogPath": "reference/OTHER_CATALOG.json",
        "catalogRevision": "stale",
        "catalogSha256": "0" * 64,
        "scopeFingerprint": "different-scope",
        "decisionId": "other-decision",
        "identity": "other-human",
        "approvalEvent": "other-event",
        "timestamp": "2026-11-22T00:00:00Z",
        "reason": "Different reason.",
        "approvalTextHash": "0" * 64,
    }
    for field, changed_value in override_mismatch_fields.items():
        invalid_override = copy.deepcopy(override_record)
        invalid_override["modelOverrideDecisions"][0][field] = changed_value
        record_path.write_text(json.dumps(invalid_override), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-B", str(validator_path), str(record_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 1, field
    unauthenticated_override = copy.deepcopy(override_record)
    unauthenticated_override["modelOverrideDecisions"][0][
        "hostEventResolution"
    ]["authenticated"] = False
    record_path.write_text(json.dumps(unauthenticated_override), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(validator_path), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 1, "Unauthenticated override must fail."
    runtime_mismatch_override = copy.deepcopy(override_record)
    runtime_mismatch_override["modelOverrideDecisions"][0]["runtimeAvailability"][
        "model"
    ] = "different-model"
    record_path.write_text(json.dumps(runtime_mismatch_override), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(validator_path), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 1, "Override runtime evidence must match."

    for role, participant_key in (
        ("Debater", "debater"),
        ("Helper", "helper"),
        ("SecuritySpecialist", "securitySpecialist"),
    ):
        neutral_record = copy.deepcopy(semantic_record)
        neutral_record["packet"].pop("resumeState")
        neutral_record["receipt"]["workerRole"] = role
        neutral_record["participants"][participant_key] = copy.deepcopy(
            neutral_record["participants"]["debater"]
        )
        record_path.write_text(json.dumps(neutral_record), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-B", str(validator_path), str(record_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, result.stderr + result.stdout
        mismatched = copy.deepcopy(neutral_record)
        mismatched["participants"][participant_key]["model"] = "different-model"
        record_path.write_text(json.dumps(mismatched), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-B", str(validator_path), str(record_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 1, role

    tie_record = copy.deepcopy(semantic_record)
    tie_record["packet"].pop("resumeState")
    tie_record["packet"]["modelConfiguration"].update(
        {
            "requestedTier": "adjudicator-challenger",
            "resolvedModel": "claude-sonnet-5.5",
            "resolvedEffort": "medium",
            "runtimeAvailability": copy.deepcopy(tie_runtime_availability),
        }
    )
    tie_record["receipt"].update(
        {
            "workerRole": "Tie-Breaker",
            "model": "claude-sonnet-5.5",
            "modelTier": "adjudicator-challenger",
            "effort": "medium",
            "runtimeAvailability": copy.deepcopy(tie_runtime_availability),
        }
    )
    tie_record["participants"]["tieBreaker"] = copy.deepcopy(
        tie_record["participants"]["debater"]
    )
    tie_record["participants"]["tieBreaker"].update(
        {
            "model": "claude-sonnet-5.5",
            "modelTier": "adjudicator-challenger",
            "effort": "medium",
            "runtimeAvailability": copy.deepcopy(tie_runtime_availability),
        }
    )
    record_path.write_text(json.dumps(tie_record), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(validator_path), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr + result.stdout
    for comparison_role in ("owner", "debater"):
        non_distinct_tie = copy.deepcopy(tie_record)
        non_distinct_tie["participants"][comparison_role]["provider"] = "github-copilot"
        non_distinct_tie["participants"][comparison_role]["model"] = "claude-sonnet-5.5"
        record_path.write_text(json.dumps(non_distinct_tie), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-B", str(validator_path), str(record_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 1
        assert "Tie-Breaker model must be distinct" in result.stderr

    for role in ("Owner", "Orchestrator"):
        owner_record = copy.deepcopy(semantic_record)
        owner_record["packet"].pop("resumeState")
        owner_record["packet"]["modelConfiguration"].update(
            {
                "requestedTier": "baseline-efficient",
                "resolvedModel": "mai-code-2",
                "resolvedEffort": "medium",
                "runtimeAvailability": copy.deepcopy(owner_runtime_availability),
            }
        )
        owner_record["receipt"].update(
            {
                "workerRole": role,
                "model": "mai-code-2",
                "modelTier": "baseline-efficient",
                "effort": "medium",
                "runtimeAvailability": copy.deepcopy(owner_runtime_availability),
            }
        )
        record_path.write_text(json.dumps(owner_record), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-B", str(validator_path), str(record_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, result.stderr + result.stdout
        owner_mismatch = copy.deepcopy(owner_record)
        owner_mismatch["participants"]["owner"]["effort"] = "low"
        record_path.write_text(json.dumps(owner_mismatch), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-B", str(validator_path), str(record_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 1, role

    ambiguous_catalog_path = root / "reference" / "MODEL_CATALOG.json"
    original_catalog_bytes = ambiguous_catalog_path.read_bytes()
    try:
        ambiguous_catalog = json.loads(original_catalog_bytes.decode("utf-8"))
        ambiguous_catalog["providers"][0]["models"].append(
            {
                "tier": "subagent-efficient",
                "model": "ambiguous-second-candidate",
                "effort": "low",
            }
        )
        ambiguous_catalog_path.write_text(
            json.dumps(ambiguous_catalog, indent=2) + "\n",
            encoding="utf-8",
        )
        ambiguous_hash = hashlib.sha256(
            ambiguous_catalog_path.read_bytes()
        ).hexdigest()
        ambiguous_record = copy.deepcopy(semantic_record)
        ambiguous_record["packet"].pop("resumeState")
        ambiguous_record["packet"]["modelConfiguration"]["catalogSha256"] = (
            ambiguous_hash
        )
        ambiguous_record["receipt"]["catalogSha256"] = ambiguous_hash
        ambiguous_record["participants"]["debater"]["catalogSha256"] = (
            ambiguous_hash
        )
        record_path.write_text(json.dumps(ambiguous_record), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-B", str(validator_path), str(record_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 1
        assert "exactly one available catalog candidate" in result.stderr
    finally:
        ambiguous_catalog_path.write_bytes(original_catalog_bytes)

    not_exposed_record = copy.deepcopy(semantic_record)
    not_exposed_record["packet"].pop("resumeState")
    not_exposed_record["receipt"]["model"] = "not_exposed"
    record_path.write_text(json.dumps(not_exposed_record), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(validator_path), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 1, "not_exposed cannot resolve runtime evidence."

    invalid_manifest_records = []
    absolute_record = copy.deepcopy(semantic_record)
    absolute_record["packet"]["contextManifest"]["modelFiles"][0][
        "path"
    ] = str((root / "SKILL.md").resolve())
    invalid_manifest_records.append(absolute_record)
    traversal_record = copy.deepcopy(semantic_record)
    traversal_record["packet"]["contextManifest"]["modelFiles"][0][
        "path"
    ] = "../SKILL.md"
    invalid_manifest_records.append(traversal_record)
    stale_record = copy.deepcopy(semantic_record)
    stale_record["packet"]["contextManifest"]["modelFiles"][0][
        "contentHash"
    ] = "0" * 64
    invalid_manifest_records.append(stale_record)
    missing_reference = copy.deepcopy(semantic_record)
    missing_reference["packet"]["evidenceManifest"]["references"][0][
        "locator"
    ] = "reference/MISSING_EVIDENCE.md"
    invalid_manifest_records.append(missing_reference)
    stale_evidence = copy.deepcopy(semantic_record)
    stale_evidence["packet"]["evidenceManifest"]["references"][0][
        "contentHash"
    ] = "0" * 64
    invalid_manifest_records.append(stale_evidence)
    duplicate_evidence = copy.deepcopy(semantic_record)
    duplicate_evidence["packet"]["evidenceManifest"]["references"].append(
        copy.deepcopy(
            duplicate_evidence["packet"]["evidenceManifest"]["references"][0]
        )
    )
    invalid_manifest_records.append(duplicate_evidence)
    missing_exclusion = copy.deepcopy(semantic_record)
    missing_exclusion["packet"]["contextManifest"]["excludedFiles"].pop()
    invalid_manifest_records.append(missing_exclusion)

    untracked_path = root / "tests" / "packet-contract-untracked.tmp"
    untracked_path.write_text("untracked\n", encoding="utf-8")
    untracked_record = copy.deepcopy(semantic_record)
    untracked_record["packet"]["contextManifest"]["modelFiles"][0][
        "path"
    ] = "tests/packet-contract-untracked.tmp"
    untracked_record["packet"]["contextManifest"]["modelFiles"][0][
        "contentHash"
    ] = hashlib.sha256(untracked_path.read_bytes()).hexdigest()
    untracked_record["packet"]["contextManifest"]["modelFiles"][0]["bytes"] = (
        untracked_path.stat().st_size
    )
    untracked_record["packet"]["contextManifest"]["modelFiles"][0]["lines"] = 1
    invalid_manifest_records.append(untracked_record)

    outside_root = Path(temporary_directory) / "outside.txt"
    outside_root.write_text("outside\n", encoding="utf-8")
    symlink_path = root / "tests" / "packet-contract-outside-link.tmp"
    try:
        symlink_path.symlink_to(outside_root)
    except OSError:
        symlink_path = None
    else:
        assert symlink_path.is_symlink()
        symlink_record = copy.deepcopy(semantic_record)
        symlink_record["packet"]["contextManifest"]["modelFiles"][0][
            "path"
        ] = "tests/packet-contract-outside-link.tmp"
        invalid_manifest_records.append(symlink_record)

    stale_packet = copy.deepcopy(semantic_record)
    stale_packet["packet"]["proposal"] = "Changed after resume checkpoint."
    invalid_manifest_records.append(stale_packet)

    try:
        for invalid_record in invalid_manifest_records:
            record_path.write_text(json.dumps(invalid_record), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-B", str(validator_path), str(record_path)],
                capture_output=True,
                text=True,
                check=False,
            )
            assert result.returncode == 1, result.stderr + result.stdout
    finally:
        untracked_path.unlink(missing_ok=True)
        if symlink_path is not None:
            symlink_path.unlink(missing_ok=True)

    no_write_record = {
        "packet": {
            "selfImprovementTriggers": {
                "batching": False,
                "noWrite": True,
                "telemetry": False,
                "optimization": False,
            }
        },
        "selfImprovementBatches": [
            {
                "noWriteBeforeFingerprint": "sha256:before",
                "noWriteAfterFingerprint": "sha256:before",
                "noWriteTargetScope": "tests/fixture",
                "noWriteSnapshotSource": "host-filesystem-snapshot",
                "noWriteSnapshotSourceEventId": "snapshot-001",
                "noWriteSnapshotResolution": "authenticated",
                "noWriteTargetDelta": "none",
                "noWriteComplete": True,
                "selectedCaseIds": ["SIT-NOWRITE"],
                "batchSize": 1,
            }
        ],
    }
    record_path.write_text(json.dumps(no_write_record), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(no_write_validator_path), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr + result.stdout

print(
    "Packet contract test passed: tier shapes, manifests, and resume correlation rejected"
)
