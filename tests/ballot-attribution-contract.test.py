import copy
import json
from pathlib import Path


root = Path(__file__).resolve().parents[1]
schema = json.loads((root / "reference" / "REVIEW_RECORD.schema.json").read_text(encoding="utf-8"))
candidate_schema = schema["$defs"]["ownerDelivery"]["properties"]["workerCandidates"]["items"]
result_schema = schema["$defs"]["selfImprovementResult"]
batch_schema = schema["$defs"]["selfImprovementBatchReceipt"]
attribution_fields = {
    "workerRole",
    "workerName",
    "sessionId",
    "personality",
    "provider",
    "modelTier",
    "model",
    "effort",
    "catalogPath",
    "catalogRevision",
    "catalogSha256",
    "runtimeAvailability",
    "effortSize",
}
allowed_personalities = ["baseline", "fuckoff", "sycophant", "chaotic", "gatekeeper"]

assert attribution_fields <= set(candidate_schema["required"])
assert attribution_fields <= set(result_schema["required"])
assert attribution_fields <= set(batch_schema["required"])
assert candidate_schema["properties"]["personality"]["enum"] == allowed_personalities
assert result_schema["properties"]["personality"]["enum"] == allowed_personalities
assert candidate_schema["properties"]["effortSize"]["type"] == ["string", "null"]
assert result_schema["properties"]["effortSize"]["type"] == ["string", "null"]
assert batch_schema["properties"]["effortSize"]["type"] == ["string", "null"]
assert candidate_schema["properties"]["modelTier"]["$ref"] == "#/$defs/modelTier"

complete_row = {
    "workerRole": "Debater",
    "workerName": "Ephemeral Debater 001",
    "sessionId": "session-001",
    "personality": "baseline",
    "provider": "github-copilot",
    "modelTier": "baseline-efficient",
    "model": "exact-owner-model",
    "effort": "low",
    "catalogPath": "reference/MODEL_CATALOG.json",
    "catalogRevision": "portable-tier-catalog-1",
    "catalogSha256": "0" * 64,
    "runtimeAvailability": {
        "available": True,
        "provider": "github-copilot",
        "model": "exact-owner-model",
        "effort": "low",
        "source": "test-runtime-status",
        "observedAt": "2026-11-21T00:00:00Z",
        "evidenceReference": "runtime-test-001",
        "hostAuthenticated": True,
    },
    "effortSize": None,
    "receiptId": "receipt-001",
    "recommendedClassification": "DESIRED_INFORMATION_ACQUIRED",
    "evidence": "Correlated PASS receipt.",
}
candidate_required = set(candidate_schema["required"])
assert candidate_required <= set(complete_row)
missing_worker_name = copy.deepcopy(complete_row)
del missing_worker_name["workerName"]
assert not candidate_required <= set(missing_worker_name)

ballot_record = json.loads(
    (root / "reference" / "ARTIFACT_HANDOFF_BALLOT.json").read_text(encoding="utf-8")
)
ballot_rows = ballot_record["ballots"]
assert ballot_rows
for ballot_row in ballot_rows:
    assert attribution_fields <= set(ballot_row)
    assert ballot_row["personality"] in allowed_personalities
    assert ballot_row["workerRole"] and ballot_row["workerName"] and ballot_row["sessionId"]
    assert ballot_row["model"]
    assert "provider" in ballot_row
    assert "modelTier" in ballot_row
    assert ballot_row["effortSize"] is None or ballot_row["effortSize"]

print("Ballot attribution test passed: incomplete rows rejected; complete rows accepted")
