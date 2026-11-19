import copy
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path


root = Path(__file__).resolve().parents[1]
schema = json.loads((root / "reference" / "REVIEW_RECORD.schema.json").read_text(encoding="utf-8"))
validator = root / "reference" / "validate_artifact_handoff.py"
schema_handoff = schema["$defs"]["artifactHandoff"]
assert "artifactHandoff" in schema["$defs"]["ownerDelivery"]["required"]
assert schema_handoff["required"] == [
    "artifactKind",
    "artifactDestination",
    "path",
    "sha256",
    "revision",
    "changeStatus",
    "createdBeforeCompletion",
    "verificationStatus",
    "ownerHandoff",
    "publish",
    "blocker",
]
assert schema_handoff["allOf"][0]["if"]["properties"]["artifactKind"] == {
    "const": "other"
}
assert schema_handoff["properties"]["publish"]["allOf"][0]["if"]["properties"][
    "status"
] == {"const": "published"}
assert schema["properties"]["skillVersion"] == {"const": "0.5.3"}

with tempfile.TemporaryDirectory() as temporary_directory:
    temporary_root = Path(temporary_directory)
    artifact = temporary_root / "final-review.md"
    artifact.write_text("verified result\n", encoding="utf-8")
    artifact_hash = hashlib.sha256(artifact.read_bytes()).hexdigest()
    record_path = temporary_root / "record.json"
    valid_record = {
        "scope": {"finalRevision": "revision-0.5.3"},
        "ownerDelivery": {
            "classification": "DESIRED_INFORMATION_ACQUIRED",
            "artifactHandoff": {
                "artifactKind": "review-record",
                "artifactDestination": {
                    "type": "workspace-path",
                    "reference": str(artifact),
                },
                "path": str(artifact),
                "sha256": artifact_hash,
                "revision": "revision-0.5.3",
                "changeStatus": "created",
                "createdBeforeCompletion": True,
                "verificationStatus": "verified",
                "ownerHandoff": {
                    "status": "delivered",
                    "destination": "execution-thread",
                    "reference": "execution-thread-001",
                },
                "publish": {"status": "not_requested", "reference": None},
                "blocker": None,
            },
        },
        "finalGate": {"outcome": "PASS"},
    }

    record_path.write_text(json.dumps(valid_record), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(validator), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr + result.stdout

    print("C1: artifact kind and exact destination are required")
    c1_record = copy.deepcopy(valid_record)
    c1_record["ownerDelivery"]["artifactHandoff"]["artifactKind"] = None
    record_path.write_text(json.dumps(c1_record), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(validator), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 1
    c1_record = copy.deepcopy(valid_record)
    c1_record["ownerDelivery"]["artifactHandoff"]["artifactDestination"]["reference"] = (
        str(temporary_root / "different.md")
    )
    record_path.write_text(json.dumps(c1_record), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(validator), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 1
    c1_record = copy.deepcopy(valid_record)
    c1_record["ownerDelivery"]["artifactHandoff"]["artifactKind"] = "other"
    record_path.write_text(json.dumps(c1_record), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(validator), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 1
    c1_record = copy.deepcopy(valid_record)
    c1_record["ownerDelivery"]["artifactHandoff"]["artifactDestination"] = None
    record_path.write_text(json.dumps(c1_record), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(validator), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 1

    print("C2: creation/update and exact path, hash, and revision are verified")
    for changed_field, changed_value in (
        ("sha256", "0" * 64),
        ("revision", "different-revision"),
        ("path", str(temporary_root / "missing.md")),
        ("createdBeforeCompletion", False),
        ("changeStatus", "not_created"),
    ):
        c2_record = copy.deepcopy(valid_record)
        c2_record["ownerDelivery"]["artifactHandoff"][changed_field] = changed_value
        record_path.write_text(json.dumps(c2_record), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-B", str(validator), str(record_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 1, changed_field

    print("C3: unavailable path or credential is a capability-specific blocker")
    c3_records = [
        {
            "type": "missing_path",
            "capability": "resolve_artifact_path",
            "detail": "The requested workspace path is unavailable.",
            "path": None,
            "verificationStatus": "blocked",
            "publish": {"status": "not_requested", "reference": None},
        },
        {
            "type": "missing_credential",
            "capability": "publish_artifact",
            "detail": "The publishing credential is unavailable.",
            "path": str(artifact),
            "verificationStatus": "verified",
            "publish": {"status": "not_attempted", "reference": None},
            "destination": {
                "type": "github-issue-artifact",
                "reference": "example/project#42",
            },
        },
    ]
    for c3_blocker in c3_records:
        c3_record = copy.deepcopy(valid_record)
        c3_handoff = c3_record["ownerDelivery"]["artifactHandoff"]
        c3_handoff["path"] = c3_blocker["path"]
        c3_handoff["sha256"] = None if c3_blocker["path"] is None else artifact_hash
        c3_handoff["revision"] = None if c3_blocker["path"] is None else "revision-0.5.3"
        c3_handoff["changeStatus"] = "not_created" if c3_blocker["path"] is None else "created"
        c3_handoff["createdBeforeCompletion"] = c3_blocker["path"] is not None
        c3_handoff["verificationStatus"] = c3_blocker["verificationStatus"]
        c3_handoff["publish"] = c3_blocker["publish"]
        if "destination" in c3_blocker:
            c3_handoff["artifactDestination"] = c3_blocker["destination"]
        c3_handoff["blocker"] = {
            "type": c3_blocker["type"],
            "capability": c3_blocker["capability"],
            "detail": c3_blocker["detail"],
        }
        c3_handoff["ownerHandoff"]["status"] = (
            "blocked" if c3_blocker["type"] == "missing_path" else "delivered"
        )
        c3_record["ownerDelivery"]["classification"] = "ACTIONABLE_SUGGESTIONS"
        c3_record["finalGate"]["outcome"] = "BLOCK"
        record_path.write_text(json.dumps(c3_record), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-B", str(validator), str(record_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 2, result.stderr + result.stdout
        assert c3_blocker["capability"] in result.stdout

    print("C4: failed publish cannot be represented as successful completion")
    c4_record = copy.deepcopy(valid_record)
    c4_handoff = c4_record["ownerDelivery"]["artifactHandoff"]
    c4_handoff["artifactDestination"] = {
        "type": "github-issue-artifact",
        "reference": "example/project#42",
    }
    c4_handoff["publish"] = {"status": "failed", "reference": None}
    c4_handoff["blocker"] = {
        "type": "publish_failure",
        "capability": "publish_artifact",
        "detail": "The requested publish operation failed.",
    }
    record_path.write_text(json.dumps(c4_record), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(validator), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 1
    c4_record["ownerDelivery"]["classification"] = "ACTIONABLE_SUGGESTIONS"
    c4_record["finalGate"]["outcome"] = "BLOCK"
    record_path.write_text(json.dumps(c4_record), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(validator), str(record_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2, result.stderr + result.stdout

print("4 artifact handoff contract cases passed")
