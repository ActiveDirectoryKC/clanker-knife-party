import json
from pathlib import Path


root = Path(__file__).resolve().parents[1]
catalog = json.loads(
    (root / "reference" / "MODEL_CATALOG.json").read_text(encoding="utf-8")
)
config_schema = json.loads(
    (root / "reference" / "CONFIG.schema.json").read_text(encoding="utf-8")
)
config_doc = (root / "reference" / "CONFIG.md").read_text(encoding="utf-8")
skill_doc = (root / "SKILL.md").read_text(encoding="utf-8")
validator_source = (
    root / "reference" / "validate_packet_contract.py"
).read_text(encoding="utf-8")

model_schema = config_schema["properties"]["models"]["properties"]
assert model_schema["owner_tier"] == {"const": "baseline-efficient"}
assert model_schema["owner_effort"] == {"const": "medium"}
assert model_schema["subagent_tier"] == {"const": "subagent-efficient"}
assert model_schema["subagent_effort"] == {"const": "low"}
assert model_schema["debater_tier"] == {"const": "subagent-efficient"}
assert model_schema["tie_breaker_tier"] == {"const": "adjudicator-challenger"}
assert model_schema["helper_tier"] == {"const": "subagent-efficient"}
assert model_schema["security_specialist_tier"] == {"const": "subagent-efficient"}

provider_mappings = {}
for provider in catalog["providers"]:
    mappings = {}
    for entry in provider["models"]:
        key = (entry["tier"], entry["effort"])
        assert key not in mappings, provider["provider"] + " has an ambiguous mapping"
        mappings[key] = entry["model"]
    provider_mappings[provider["provider"]] = mappings

assert provider_mappings["github-copilot"] == {
    ("baseline-efficient", "medium"): "mai-code-2",
    ("subagent-efficient", "low"): "mai-code-2-flash",
    ("adjudicator-challenger", "medium"): "claude-sonnet-5.5",
    ("creative", "low"): "claude-haiku-5.5",
    ("creative-strong", "medium"): "claude-sonnet-5.5",
}
assert provider_mappings["anthropic"] == {
    ("baseline-efficient", "medium"): "claude-sonnet-5.5",
    ("subagent-efficient", "low"): "claude-haiku-5.5",
    ("adjudicator-challenger", "medium"): "claude-opus-5.5",
    ("creative", "low"): "claude-haiku-5.5",
    ("creative-strong", "medium"): "claude-opus-5.5",
}
assert provider_mappings["openai"] == {
    ("baseline-efficient", "medium"): "gpt-5.3-codex",
    ("subagent-efficient", "low"): "gpt-5.3-codex",
    ("adjudicator-challenger", "medium"): "gpt-5.6-luna",
    ("creative", "low"): "gpt-5.3-codex",
    ("creative-strong", "medium"): "gpt-5.6-luna",
}

portable_contract = skill_doc + "\n" + config_doc
for product_name in (
    "mai-code",
    "mai code",
    "claude-sonnet",
    "claude-haiku",
    "gpt-",
    "anthropic",
    "openai",
):
    assert product_name not in portable_contract.lower(), product_name
assert "Asimov" not in skill_doc
assert "`chaotic`" in skill_doc
assert "If required runtime evidence is unavailable or ambiguous,\n" in skill_doc
assert "Never choose a fallback" in config_doc
assert "Persist the confirmed mapping" in config_doc
assert "len(candidates) != 1" in validator_source
assert "Runtime provider/model is not explicitly available" in validator_source
assert "not_exposed is not resolved runtime evidence" in validator_source
assert '"subagent-efficient"' in validator_source
assert '"adjudicator-challenger"' in validator_source
assert "Tie-Breaker model must be distinct" in validator_source

print("5 model-default policy cases passed")
