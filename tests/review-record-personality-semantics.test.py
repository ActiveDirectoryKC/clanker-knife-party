import json
import sys
from pathlib import Path


if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
    records = [
        (
            "valid-chaotic",
            {
                "packet": {
                    "workerPersonalities": {"debater": "chaotic"},
                    "personalitySource": "explicit-configuration",
                },
                "participants": {
                    "owner": {"personality": "none"},
                    "debater": {"personality": "chaotic"},
                    "tieBreaker": {"personality": "none"},
                },
                "receipt": {"personality": "none"},
                "chaoticDebaterReceipt": {
                    "sessionId": "chaotic-session",
                    "workerRole": "Debater",
                    "personality": "chaotic",
                    "independentLightReviewRequired": True,
                    "reviewScopeFingerprint": "same-scope",
                },
                "independentLightReview": {
                    "receipt": {
                        "sessionId": "baseline-session",
                        "workerRole": "Debater",
                        "personality": "none",
                        "independentLightReviewRequired": False,
                        "reviewScopeFingerprint": "same-scope",
                        "outcome": "PASS",
                    },
                    "validationMethod": "cross-receipt-personality-semantic-check",
                },
            },
            True,
        ),
        (
            "same-session-rejected",
            {
                "packet": {
                    "workerPersonalities": {"debater": "chaotic"},
                    "personalitySource": "explicit-configuration",
                },
                "participants": {
                    "owner": {"personality": "none"},
                    "debater": {"personality": "chaotic"},
                },
                "receipt": {"personality": "none"},
                "chaoticDebaterReceipt": {
                    "sessionId": "same-session",
                    "workerRole": "Debater",
                    "personality": "chaotic",
                    "independentLightReviewRequired": True,
                    "reviewScopeFingerprint": "same-scope",
                },
                "independentLightReview": {
                    "receipt": {
                        "sessionId": "same-session",
                        "workerRole": "Debater",
                        "personality": "none",
                        "independentLightReviewRequired": False,
                        "reviewScopeFingerprint": "same-scope",
                        "outcome": "PASS",
                    },
                    "validationMethod": "cross-receipt-personality-semantic-check",
                },
            },
            False,
        ),
        (
            "different-scope-rejected",
            {
                "packet": {
                    "workerPersonalities": {"debater": "chaotic"},
                    "personalitySource": "explicit-configuration",
                },
                "participants": {
                    "owner": {"personality": "none"},
                    "debater": {"personality": "chaotic"},
                },
                "receipt": {"personality": "none"},
                "chaoticDebaterReceipt": {
                    "sessionId": "chaotic-session",
                    "workerRole": "Debater",
                    "personality": "chaotic",
                    "independentLightReviewRequired": True,
                    "reviewScopeFingerprint": "chaotic-scope",
                },
                "independentLightReview": {
                    "receipt": {
                        "sessionId": "baseline-session",
                        "workerRole": "Debater",
                        "personality": "none",
                        "independentLightReviewRequired": False,
                        "reviewScopeFingerprint": "different-scope",
                        "outcome": "PASS",
                    },
                    "validationMethod": "cross-receipt-personality-semantic-check",
                },
            },
            False,
        ),
    ]
    self_test = True
elif len(sys.argv) == 2:
    records = [("input-record", json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), True)]
    self_test = False
else:
    raise SystemExit(
        "Usage: python tests/review-record-personality-semantics.test.py "
        "<record.json> | --self-test"
    )

for record_name, record, expected_valid in records:
    personalities = record["packet"]["workerPersonalities"]
    participants = record["participants"]
    debater_personality = personalities["debater"]
    semantics_valid = debater_personality in {
        "none", "fuckoff", "sycophant", "chaotic", "gatekeeper"
    }
    semantics_valid = semantics_valid and participants["owner"]["personality"] == "none"
    semantics_valid = semantics_valid and participants["debater"]["personality"] == debater_personality
    semantics_valid = semantics_valid and all(
        role not in participants or participants[role]["personality"] == "none"
        for role in ("owner", "tieBreaker", "helper", "securitySpecialist")
    )
    semantics_valid = semantics_valid and personalities.get("owner", "none") == "none"
    semantics_valid = semantics_valid and personalities.get("tieBreaker", "none") == "none"
    semantics_valid = semantics_valid and personalities.get("helper", "none") == "none"
    semantics_valid = semantics_valid and personalities.get("securitySpecialist", "none") == "none"
    if debater_personality == "chaotic":
        primary = record.get("chaoticDebaterReceipt", {})
        independent = record.get("independentLightReview", {})
        follow_up = independent.get("receipt", {})
        semantics_valid = semantics_valid and primary.get("workerRole") == "Debater"
        semantics_valid = semantics_valid and primary.get("personality") == "chaotic"
        semantics_valid = semantics_valid and primary.get("independentLightReviewRequired") is True
        semantics_valid = semantics_valid and follow_up.get("workerRole") == "Debater"
        semantics_valid = semantics_valid and follow_up.get("personality") == "none"
        semantics_valid = semantics_valid and follow_up.get("independentLightReviewRequired") is False
        semantics_valid = semantics_valid and follow_up.get("outcome") in {
            "PASS", "BLOCK", "REVISIONS"
        }
        semantics_valid = semantics_valid and bool(primary.get("sessionId"))
        semantics_valid = semantics_valid and primary.get("sessionId") != follow_up.get("sessionId")
        semantics_valid = semantics_valid and bool(primary.get("reviewScopeFingerprint"))
        semantics_valid = (
            semantics_valid
            and primary.get("reviewScopeFingerprint") == follow_up.get("reviewScopeFingerprint")
        )
        semantics_valid = semantics_valid and independent.get("validationMethod") == (
            "cross-receipt-personality-semantic-check"
        )
    elif debater_personality != "chaotic":
        semantics_valid = semantics_valid and "chaoticDebaterReceipt" not in record
        semantics_valid = semantics_valid and "independentLightReview" not in record
    if self_test:
        assert semantics_valid is expected_valid, record_name
    elif not semantics_valid:
        raise SystemExit(f"Personality semantics failed for {record_name}")

if self_test:
    print("3 chaotic personality semantic cases passed")
else:
    print(f"Personality semantics passed for {sys.argv[1]}")
