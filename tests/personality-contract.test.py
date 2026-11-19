import json
from pathlib import Path


root = Path(__file__).resolve().parents[1]
config_schema = json.loads((root / "reference" / "CONFIG.schema.json").read_text(encoding="utf-8"))
record_schema = json.loads((root / "reference" / "REVIEW_RECORD.schema.json").read_text(encoding="utf-8"))
config_doc = (root / "reference" / "CONFIG.md").read_text(encoding="utf-8")
prompt_doc = (root / "reference" / "ROLE_PROMPTS.md").read_text(encoding="utf-8")
skill_doc = (root / "SKILL.md").read_text(encoding="utf-8")
personality_doc = (root / "reference" / "PERSONALITIES.md").read_text(encoding="utf-8")
readme = (root / "README.md").read_text(encoding="utf-8")
lifecycle_doc = (root / "reference" / "WORKER_LIFECYCLE.md").read_text(encoding="utf-8")
continuation_doc = (root / "reference" / "DEBATE_CONTINUATION.md").read_text(encoding="utf-8")

personality_schema = (
    config_schema["properties"]["review"]["properties"]["worker_personalities"]
    ["properties"]["debater"]["anyOf"][1]["enum"]
)
assert personality_schema == ["fuckoff", "fuck_off", "sycophant", "chaotic", "gatekeeper"]
assert "there is no default" in config_doc.lower()
assert "only personality-enabled role" in config_doc
assert set(
    config_schema["properties"]["review"]["properties"]["worker_personalities"]["properties"]
) == {"debater"}
assert "duplicating/conflicting a canonical personality and alias fails closed" in config_doc

record_personality = record_schema["properties"]["packet"]["properties"]["workerPersonalities"]
assert record_personality["required"] == ["debater"]
assert record_personality["properties"]["owner"] == {"const": "none"}
assert record_personality["properties"]["tieBreaker"] == {"const": "none"}
assert record_personality["properties"]["debater"]["enum"] == [
    "none", "fuckoff", "sycophant", "chaotic", "gatekeeper"
]
assert record_schema["properties"]["skillVersion"] == {"const": "0.5.3"}

receipt_definition = record_schema["$defs"]["reviewReceipt"]
assert "personality" in receipt_definition["required"]
assert "independentLightReviewRequired" in receipt_definition["required"]
assert any(
    condition.get("if", {}).get("properties", {}).get("personality", {}) == {"const": "chaotic"}
    for condition in receipt_definition["allOf"]
)
assert "independentLightReview" in record_schema["properties"]
independent_definition = record_schema["$defs"]["independentLightReview"]
independent_receipt = independent_definition["properties"]["receipt"]["allOf"][1]["properties"]
assert independent_receipt["workerRole"] == {"const": "Debater"}
assert independent_receipt["personality"] == {"const": "none"}
assert independent_definition["properties"]["validationMethod"] == {
    "const": "cross-receipt-personality-semantic-check"
}
assert "chaoticDebaterReceipt" in record_schema["properties"]

for required_personality in ("fuckoff", "sycophant", "chaotic", "gatekeeper"):
    assert f"`{required_personality}`" in personality_doc
assert all(
    heading in personality_doc
    for heading in ("Useful evidence", "False-pass risk", "False-block risk")
)
assert "Every use triggers a mandatory independent" in personality_doc
assert "cannot close" in personality_doc
assert "Unsupported approval is prohibited" in skill_doc
assert "Tie-Breaker must" in skill_doc
assert "remain the neutral authority" in skill_doc
assert "Owner and Tie-Breaker never receive a personality" in readme
assert "implementation-" in readme and "development helpers" in readme
for required_link in (
    "reference/CONFIG.schema.json",
    "reference/PERSONALITIES.md",
    "examples/review-personalities.md",
    "tests/review-record-personality-semantics.test.py",
):
    assert (root / required_link).is_file(), required_link

example_text = (root / "examples" / "light-commit-pass.md").read_text(encoding="utf-8")
example_json = example_text.split("```json\n", 1)[1].split("\n```", 1)[0]
example = json.loads(example_json)
assert example["skillVersion"] == "0.5.3"
assert example["packet"]["workerPersonalities"]["debater"] == "none"
assert example["receipt"]["personality"] == "none"
assert example["receipt"]["independentLightReviewRequired"] is False
assert example["participants"]["owner"]["model"] == "mai-code-2-flash"
assert example["receipt"]["model"] == example["participants"]["owner"]["model"]
assert example["ownerDelivery"]["workerCandidates"][0]["effortSize"] == "low"

assert "owner: mai-code-2-flash" in config_doc and "owner_effort: low" in config_doc
assert "`fuckoff` and `sycophant`" in personality_doc
assert "`claude-haiku-5.5` at low effort" in personality_doc
assert "`claude-sonnet-5.5`" in personality_doc and "explicit human selection" in personality_doc
assert "Baseline, `chaotic`, and `gatekeeper` inherit the actual Owner model and effort" in personality_doc
assert config_schema["properties"]["review"]["properties"]["polling_seconds"]["maxItems"] >= 9
assert "[5, 5, 10, 10, 10, 30, 30, 30, 50]" in config_doc
assert "5, 5, 10,\n10, 10, 30, 30, 30, and 50 seconds" in lifecycle_doc
assert "`Status [worker] [wait period]`" in lifecycle_doc
assert "host-supported timed pause/wakeup" in lifecycle_doc
assert "5, 5, 10, 10, 10, 30,\n30, 30, and 50 seconds" in continuation_doc

for required_prompt_text in (
    "normalized to `fuckoff`",
    "separate independent baseline",
    "explicit acceptance criteria",
    "Do not apply a personality overlay to Tie-Breaker",
):
    assert required_prompt_text in prompt_doc

print("5 personality contract cases passed")
