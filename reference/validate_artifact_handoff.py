import hashlib
import json
import re
import sys
from pathlib import Path


if len(sys.argv) != 2:
    raise SystemExit(
        "Usage: python -B reference/validate_artifact_handoff.py <record.json>"
    )

record_path = Path(sys.argv[1]).resolve()
try:
    record = json.loads(record_path.read_text(encoding="utf-8"))
except (OSError, json.JSONDecodeError) as error:
    raise SystemExit(f"Cannot read review record: {error}")

if not isinstance(record, dict):
    raise SystemExit("Review record must be a JSON object")
delivery = record.get("ownerDelivery", {})
if not isinstance(delivery, dict):
    raise SystemExit("ownerDelivery must be a JSON object")
handoff = delivery.get("artifactHandoff", {})
if not isinstance(handoff, dict):
    raise SystemExit("ownerDelivery.artifactHandoff must be a JSON object")
destination = handoff.get("artifactDestination")
owner_handoff = handoff.get("ownerHandoff", {})
publish = handoff.get("publish", {})
blocker = handoff.get("blocker")
final_gate = record.get("finalGate", record.get("artifactDeliveryGate", {}))
if (
    not isinstance(owner_handoff, dict)
    or not isinstance(publish, dict)
    or not isinstance(final_gate, dict)
):
    raise SystemExit("ownerHandoff, publish, and finalGate must be JSON objects")

artifact_kinds = {
    "review-record",
    "self-improvement-report",
    "validation-record",
    "owner-disposition",
    "provenance",
    "other",
}
destination_types = {
    "workspace-path",
    "owner-session",
    "execution-thread",
    "github-issue-artifact",
    "pull-request",
    "other",
}
blocker_capabilities = {
    "missing_credential": {
        "owner_handoff",
        "execution_thread_handoff",
        "publish_artifact",
    },
    "missing_path": {"resolve_artifact_path"},
    "verification_failure": {"verify_artifact"},
    "handoff_failure": {"owner_handoff", "execution_thread_handoff"},
    "publish_failure": {"publish_artifact"},
}
errors = []

if handoff.get("artifactKind") not in artifact_kinds:
    errors.append("artifactKind must identify one exact supported artifact kind")
if handoff.get("artifactKind") == "other" and (
    not isinstance(handoff.get("customArtifactKind"), str)
    or not handoff["customArtifactKind"].strip()
):
    errors.append("other artifact kinds require their exact customArtifactKind")
if not isinstance(destination, dict):
    errors.append("artifactDestination must identify an exact destination")
elif (
    destination.get("type") not in destination_types
    or not isinstance(destination.get("reference"), str)
    or not destination.get("reference").strip()
):
    errors.append("artifactDestination requires a supported type and exact reference")
elif (
    destination.get("type") == "workspace-path"
    and isinstance(handoff.get("path"), str)
):
    destination_path = Path(destination["reference"])
    if not destination_path.is_absolute():
        destination_path = record_path.parent / destination_path
    artifact_destination_path = Path(handoff["path"])
    if not artifact_destination_path.is_absolute():
        artifact_destination_path = record_path.parent / artifact_destination_path
    if destination_path.resolve() != artifact_destination_path.resolve():
        errors.append("workspace-path destination must exactly match artifact path")
if publish.get("status") not in {
    "not_requested",
    "published",
    "failed",
    "not_attempted",
}:
    errors.append("publish status is missing or invalid")
if owner_handoff.get("destination") not in {"owner-session", "execution-thread"} or (
    not isinstance(owner_handoff.get("reference"), str)
    or not owner_handoff["reference"].strip()
):
    errors.append("Owner handoff requires an exact session or execution-thread reference")
if publish.get("status") == "published" and (
    not isinstance(publish.get("reference"), str)
    or not publish["reference"].strip()
):
    errors.append("published status requires the exact published artifact reference")

blocked = blocker is not None
if blocked:
    blocker_type = blocker.get("type") if isinstance(blocker, dict) else None
    capability = blocker.get("capability") if isinstance(blocker, dict) else None
    detail = blocker.get("detail") if isinstance(blocker, dict) else None
    if (
        blocker_type not in blocker_capabilities
        or capability not in blocker_capabilities.get(blocker_type, set())
        or not isinstance(detail, str)
        or not detail.strip()
    ):
        errors.append("blocker must name the unavailable capability and concrete reason")
    if final_gate.get("outcome") != "BLOCK":
        errors.append("a blocked artifact handoff requires finalGate.outcome=BLOCK")
    if delivery.get("classification") == "DESIRED_INFORMATION_ACQUIRED":
        errors.append("a blocked artifact handoff cannot claim information-acquired completion")
    if blocker_type == "missing_path":
        if (
            handoff.get("path") is not None
            or handoff.get("sha256") is not None
            or handoff.get("revision") is not None
            or handoff.get("changeStatus") != "not_created"
            or handoff.get("createdBeforeCompletion") is not False
            or handoff.get("verificationStatus") != "blocked"
        ):
            errors.append(
                "missing_path requires no created artifact, null path/hash/revision, "
                "and blocked verification"
            )
    elif blocker_type == "missing_credential":
        if blocker.get("capability") == "publish_artifact":
            if publish.get("status") != "not_attempted":
                errors.append("missing publish credentials must not be reported as a publish attempt")
    elif blocker_type == "verification_failure":
        if handoff.get("verificationStatus") != "blocked":
            errors.append("verification_failure requires blocked verification status")
    elif blocker_type == "handoff_failure":
        if owner_handoff.get("status") != "blocked":
            errors.append("handoff_failure requires blocked Owner/execution-thread handoff")
    elif blocker_type == "publish_failure":
        if publish.get("status") != "failed":
            errors.append("publish_failure requires publish.status=failed")
    if publish.get("status") == "failed" and (
        blocker_type != "publish_failure" or capability != "publish_artifact"
    ):
        errors.append("failed publish requires a publish_artifact blocker")
else:
    if handoff.get("changeStatus") not in {"created", "updated"}:
        errors.append("completion requires an artifact created or updated before completion")
    if handoff.get("createdBeforeCompletion") is not True:
        errors.append("artifact must be created or updated before completion")
    if handoff.get("verificationStatus") != "verified":
        errors.append("completion requires verified path, hash, and revision")
    if owner_handoff.get("status") != "delivered":
        errors.append("completion requires a delivered Owner or execution-thread handoff")
    if publish.get("status") in {"failed", "not_attempted"}:
        errors.append("failed or unavailable requested publish cannot be successful completion")
    if isinstance(destination, dict) and destination.get("type") in {
        "github-issue-artifact",
        "pull-request",
    } and (
        publish.get("status") != "published"
    ):
        errors.append("external artifact destination requires a verified published status")
    if final_gate.get("outcome") != "PASS":
        errors.append("an unblocked artifact handoff must match finalGate.outcome=PASS")

if publish.get("status") == "failed":
    if final_gate.get("outcome") != "BLOCK":
        errors.append("publish failure cannot pass the final gate")
    if delivery.get("classification") == "DESIRED_INFORMATION_ACQUIRED":
        errors.append("publish failure cannot be reported as successful information delivery")

missing_path_blocker = isinstance(blocker, dict) and blocker.get("type") == "missing_path"
if not missing_path_blocker:
    artifact_path = handoff.get("path")
    if not isinstance(artifact_path, str) or not artifact_path.strip():
        errors.append("artifact path is required unless missing_path is the blocker")
    else:
        path = Path(artifact_path)
        if not path.is_absolute():
            path = (record_path.parent / path).resolve()
        try:
            artifact_bytes = path.read_bytes()
        except OSError as error:
            errors.append(f"artifact path is unavailable: {error}")
        else:
            claimed_hash = handoff.get("sha256")
            actual_hash = hashlib.sha256(artifact_bytes).hexdigest()
            if not isinstance(claimed_hash, str) or not re.fullmatch(
                r"[a-fA-F0-9]{64}", claimed_hash
            ):
                errors.append("artifact sha256 must contain exactly 64 hexadecimal characters")
            elif actual_hash.lower() != claimed_hash.lower():
                errors.append("artifact sha256 does not match the current file bytes")

if blocker is None or (
    isinstance(blocker, dict) and blocker.get("type") != "missing_path"
):
    if handoff.get("revision") != record.get("scope", {}).get("finalRevision"):
        errors.append("artifact revision must equal scope.finalRevision")

if errors:
    raise SystemExit("Artifact handoff validation failed: " + "; ".join(errors))
if blocked:
    print(
        "BLOCKED: "
        + blocker["type"]
        + " / "
        + blocker["capability"]
        + ": "
        + blocker["detail"]
    )
    raise SystemExit(2)
print("Artifact path, SHA-256, revision, and Owner/execution-thread handoff verified")
