import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

if len(sys.argv) != 2:
    print(
        "Usage: python -B reference/validate_packet_contract.py <record.json>",
        file=sys.stderr,
    )
    sys.exit(2)

record_path = Path(sys.argv[1])
package_root = Path(__file__).resolve().parents[1]
try:
    record = json.loads(record_path.read_text(encoding="utf-8-sig"))
except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
    print("Unable to read review record: " + str(error), file=sys.stderr)
    sys.exit(2)

errors = []
packet = record.get("packet")
receipt = record.get("receipt")
if not isinstance(packet, dict):
    errors.append("packet must be an object.")
if not isinstance(receipt, dict):
    errors.append("receipt must be an object.")

mode_tiers = {
    "light-commit": "compact-light",
    "full-final": "complete-full",
    "security-specialist": "complete-full",
    "tie-breaker": "complete-full",
    "self-improvement-test": "self-improvement",
}
mode = record.get("reviewMode")
tier = packet.get("packetTier") if isinstance(packet, dict) else None
expected_tier = mode_tiers.get(mode)
if expected_tier is None:
    errors.append("reviewMode is missing or unsupported.")
elif tier != expected_tier:
    errors.append("packetTier does not match reviewMode: expected " + expected_tier + ".")

if isinstance(packet, dict):
    model_configuration = packet.get("modelConfiguration")
    if not isinstance(model_configuration, dict):
        errors.append("packet.modelConfiguration must be an object.")
    else:
        catalog_path = model_configuration.get("catalogPath")
        if catalog_path != "reference/MODEL_CATALOG.json":
            errors.append(
                "packet.modelConfiguration.catalogPath must name the explicit runtime catalog."
            )
            catalog = None
        else:
            try:
                catalog_bytes = (package_root / catalog_path).read_bytes()
                catalog_hash = hashlib.sha256(catalog_bytes).hexdigest()
                catalog = json.loads(catalog_bytes.decode("utf-8-sig"))
            except (OSError, UnicodeDecodeError, json.JSONDecodeError) as catalog_error:
                errors.append("Unable to read model catalog: " + str(catalog_error))
                catalog = None
        if catalog is not None:
            requested_tier = model_configuration.get("requestedTier")
            provider_name = model_configuration.get("resolvedProvider")
            exact_model = model_configuration.get("resolvedModel")
            effort = model_configuration.get("resolvedEffort")
            candidates = []
            for provider in catalog.get("providers", []):
                if provider.get("provider") != provider_name or provider.get(
                    "configured"
                ) is not True:
                    continue
                for candidate in provider.get("models", []):
                    if candidate.get("tier") == requested_tier:
                        candidates.append(candidate)
            if len(candidates) != 1:
                errors.append(
                    "Model resolution must match exactly one available catalog candidate."
                )
            elif (
                candidates[0].get("model") != exact_model
                or candidates[0].get("effort") != effort
            ):
                errors.append(
                    "Resolved model and effort do not match the unique catalog candidate."
                )
            if model_configuration.get("catalogSha256") != catalog_hash:
                errors.append(
                    "packet.modelConfiguration.catalogSha256 does not match catalog bytes."
                )
            if model_configuration.get("catalogRevision") != catalog.get(
                "catalogRevision"
            ):
                errors.append(
                    "packet.modelConfiguration.catalogRevision does not match the catalog."
                )
            personality = packet.get("workerPersonalities", {}).get("debater")
            worker_role = receipt.get("workerRole")
            if worker_role in {"Owner", "Orchestrator"}:
                expected_tier = "baseline-efficient"
            elif worker_role == "Tie-Breaker":
                expected_tier = "adjudicator-challenger"
            elif worker_role == "Debater" and personality in {"fuckoff", "sycophant"}:
                expected_tier = "creative"
            else:
                expected_tier = "subagent-efficient"
            if model_configuration.get("modelSource") == "explicit-human-override":
                if requested_tier not in {"creative-strong"}:
                    errors.append(
                        "Explicit model override must select the approved creative-strong tier."
                    )
            elif requested_tier != expected_tier:
                errors.append(
                    "Resolved model tier does not match the role/personality default."
                )
            if model_configuration.get("resolutionSource") not in {
                "catalog-default",
                "explicit-human-override",
            }:
                errors.append("Model resolution source is unsupported.")
            runtime = model_configuration.get("runtimeAvailability")
            if not isinstance(runtime, dict):
                errors.append(
                    "packet.modelConfiguration.runtimeAvailability must be an object."
                )
            else:
                runtime_matches = {
                    "provider": provider_name,
                    "model": exact_model,
                    "effort": effort,
                }
                for field, expected in runtime_matches.items():
                    if runtime.get(field) != expected:
                        errors.append(
                            "runtimeAvailability."
                            + field
                            + " does not match the resolved model."
                        )
                if runtime.get("available") is not True:
                    errors.append(
                        "Runtime provider/model is not explicitly available."
                    )
                if runtime.get("hostAuthenticated") is not True:
                    errors.append(
                        "Runtime availability lacks host-authenticated evidence."
                    )
                for field in ("source", "observedAt", "evidenceReference"):
                    if not isinstance(runtime.get(field), str) or not runtime.get(
                        field
                    ):
                        errors.append(
                            "runtimeAvailability."
                            + field
                            + " must be nonempty evidence."
                        )
            if (
                model_configuration.get("resolutionSource")
                == "explicit-human-override"
            ) != (model_configuration.get("modelSource") == "explicit-human-override"):
                errors.append(
                    "Model source and resolution source disagree about human override."
                )
            if (
                model_configuration.get("modelSource") != "explicit-human-override"
                and model_configuration.get("resolutionSource") != "catalog-default"
            ):
                errors.append(
                    "Default model resolution must come from the role-specific catalog mapping."
                )
            if model_configuration.get("modelSource") == "explicit-human-override":
                override_matches = []
                for decision in record.get("modelOverrideDecisions", []):
                    if not isinstance(decision, dict):
                        continue
                    if (
                        decision.get("workerRole") == receipt.get("workerRole")
                        and decision.get("requestedTier") == requested_tier
                        and decision.get("resolvedProvider") == provider_name
                        and decision.get("resolvedModel") == exact_model
                        and decision.get("resolvedEffort") == effort
                        and decision.get("catalogPath") == catalog_path
                        and decision.get("catalogRevision")
                        == model_configuration.get("catalogRevision")
                        and decision.get("catalogSha256")
                        == model_configuration.get("catalogSha256")
                        and decision.get("runtimeAvailability")
                        == runtime
                        and decision.get("scopeFingerprint")
                        == receipt.get("reviewScopeFingerprint")
                        and decision.get("decisionId")
                        == model_configuration.get("overrideDecisionId")
                        and decision.get("reason")
                        == model_configuration.get("overrideReason")
                        and decision.get("approvalTextHash")
                        == model_configuration.get("approvalTextHash")
                        and decision.get("identity")
                        == model_configuration.get("approverIdentity")
                        and decision.get("approvalEvent")
                        == model_configuration.get("approvalEventId")
                        and decision.get("timestamp")
                        == model_configuration.get("approvalTimestamp")
                    ):
                        override_matches.append(decision)
                if len(override_matches) != 1:
                    errors.append(
                        "Explicit model override lacks exactly one matching current-session decision."
                    )
                elif (
                    override_matches[0].get("hostEventResolution", {}).get(
                        "authenticated"
                    )
                    is not True
                ):
                    errors.append("Explicit model override is not host-authenticated.")
                elif (
                    override_matches[0].get("hostEventResolution", {}).get("eventId")
                    != override_matches[0].get("approvalEvent")
                    or override_matches[0]
                    .get("hostEventResolution", {})
                    .get("identity")
                    != override_matches[0].get("identity")
                    or override_matches[0]
                    .get("hostEventResolution", {})
                    .get("scopeFingerprint")
                    != override_matches[0].get("scopeFingerprint")
                ):
                    errors.append(
                        "Explicit model override host event does not match decision identity/event/scope."
                    )

    manifest = packet.get("contextManifest")
    if not isinstance(manifest, dict):
        errors.append("packet.contextManifest must be an object.")
    else:
        model_files = manifest.get("modelFiles")
        excluded_files = manifest.get("excludedFiles")
        reviewed_revision = manifest.get("reviewedRevision")
        tracked_paths = set()
        if not isinstance(reviewed_revision, str) or not reviewed_revision:
            errors.append(
                "packet.contextManifest.reviewedRevision must identify tracked scope."
            )
        elif reviewed_revision == "WORKTREE":
            tracked_result = subprocess.run(
                ["git", "ls-files", "-z"],
                cwd=package_root,
                capture_output=True,
                check=False,
            )
            if tracked_result.returncode != 0:
                errors.append("Unable to resolve tracked WORKTREE file membership.")
            else:
                tracked_paths = {
                    path.decode("utf-8")
                    for path in tracked_result.stdout.split(b"\0")
                    if path
                }
        else:
            tracked_result = subprocess.run(
                [
                    "git",
                    "ls-tree",
                    "-r",
                    "--name-only",
                    reviewed_revision,
                ],
                cwd=package_root,
                capture_output=True,
                text=True,
                check=False,
            )
            if tracked_result.returncode != 0:
                errors.append("Unable to resolve tracked files for reviewedRevision.")
            else:
                tracked_paths = {
                    path for path in tracked_result.stdout.splitlines() if path
                }
        if not isinstance(model_files, list) or not model_files:
            errors.append("packet.contextManifest.modelFiles must be a nonempty array.")
        else:
            expected_bytes = 0
            expected_lines = 0
            paths = []
            for index, entry in enumerate(model_files):
                label = "packet.contextManifest.modelFiles[" + str(index) + "]"
                if not isinstance(entry, dict):
                    errors.append(label + " must be an object.")
                    continue
                path = entry.get("path")
                content_hash = entry.get("contentHash")
                byte_count = entry.get("bytes")
                line_count = entry.get("lines")
                if not isinstance(path, str) or not path:
                    errors.append(label + ".path must be a nonempty string.")
                else:
                    paths.append(path)
                    pure_path = PurePosixPath(path)
                    unsafe_path = (
                        "\\" in path
                        or pure_path.is_absolute()
                        or bool(re.match(r"^[A-Za-z]:", path))
                        or ".." in pure_path.parts
                        or "." in pure_path.parts
                    )
                    candidate_path = package_root / path
                    if unsafe_path:
                        errors.append(label + ".path must be a canonical relative package path.")
                    elif reviewed_revision == "WORKTREE" and not candidate_path.is_file():
                        errors.append(label + ".path is not an available tracked file.")
                    else:
                        if reviewed_revision == "WORKTREE":
                            try:
                                candidate_path.resolve(strict=True).relative_to(
                                    package_root.resolve()
                                )
                            except (OSError, ValueError):
                                errors.append(label + ".path escapes the package root.")
                                continue
                            candidate = package_root
                            symlink_path = False
                            for component in pure_path.parts:
                                candidate = candidate / component
                                if candidate.is_symlink():
                                    symlink_path = True
                                    break
                            if symlink_path:
                                errors.append(label + ".path contains a symbolic link.")
                                continue
                            content = candidate_path.read_bytes()
                        else:
                            mode_result = subprocess.run(
                                ["git", "ls-tree", reviewed_revision, "--", path],
                                cwd=package_root,
                                capture_output=True,
                                text=True,
                                check=False,
                            )
                            if (
                                mode_result.returncode != 0
                                or not mode_result.stdout
                                or mode_result.stdout.startswith("120000 ")
                            ):
                                errors.append(
                                    label
                                    + ".path is unavailable or a symbolic link at reviewedRevision."
                                )
                                continue
                            content_result = subprocess.run(
                                ["git", "show", reviewed_revision + ":" + path],
                                cwd=package_root,
                                capture_output=True,
                                check=False,
                            )
                            if content_result.returncode != 0:
                                errors.append(
                                    label
                                    + ".path content is unavailable at reviewedRevision."
                                )
                                continue
                            content = content_result.stdout
                        if path not in tracked_paths:
                            errors.append(
                                label + ".path is outside the reviewed tracked scope."
                            )
                        else:
                            actual_bytes = len(content)
                            actual_lines = len(content.decode("utf-8-sig").splitlines())
                            actual_hash = hashlib.sha256(content).hexdigest()
                            if content_hash != actual_hash:
                                errors.append(
                                    label + ".contentHash does not match the loaded file."
                                )
                            if byte_count != actual_bytes:
                                errors.append(
                                    label + ".bytes does not match the loaded file."
                                )
                            if line_count != actual_lines:
                                errors.append(
                                    label + ".lines does not match the loaded file."
                                )
                    if path in {
                        "reference/REVIEW_RECORD.schema.json",
                        "reference/REVIEW_RECORD.md",
                        "reference/OWNER_DISPOSITION.md",
                        "reference/PROVENANCE.md",
                    }:
                        errors.append(path + " is validation/template context, not model context.")
                if (
                    not isinstance(byte_count, int)
                    or isinstance(byte_count, bool)
                    or byte_count < 0
                ):
                    errors.append(label + ".bytes must be a nonnegative integer.")
                else:
                    expected_bytes += byte_count
                if (
                    not isinstance(line_count, int)
                    or isinstance(line_count, bool)
                    or line_count < 0
                ):
                    errors.append(label + ".lines must be a nonnegative integer.")
                else:
                    expected_lines += line_count
            if len(paths) != len(set(paths)):
                errors.append("packet.contextManifest.modelFiles contains duplicate paths.")
            if manifest.get("modelBytes") != expected_bytes:
                errors.append("packet.contextManifest.modelBytes does not equal the file total.")
            if manifest.get("modelLines") != expected_lines:
                errors.append("packet.contextManifest.modelLines does not equal the file total.")
        if not isinstance(excluded_files, list):
            errors.append("packet.contextManifest.excludedFiles must be an array.")
        else:
            excluded_paths = []
            for index, entry in enumerate(excluded_files):
                label = "packet.contextManifest.excludedFiles[" + str(index) + "]"
                if not isinstance(entry, dict):
                    errors.append(label + " must be an object.")
                    continue
                path = entry.get("path")
                reason = entry.get("reason")
                if not isinstance(path, str) or not path:
                    errors.append(label + ".path must be a nonempty string.")
                else:
                    pure_path = PurePosixPath(path)
                    unsafe_path = (
                        "\\" in path
                        or pure_path.is_absolute()
                        or bool(re.match(r"^[A-Za-z]:", path))
                        or ".." in pure_path.parts
                        or "." in pure_path.parts
                    )
                    if unsafe_path:
                        errors.append(label + ".path must be a canonical relative package path.")
                    else:
                        candidate_path = package_root / path
                        if reviewed_revision == "WORKTREE" and not candidate_path.is_file():
                            errors.append(label + ".path is unavailable.")
                        else:
                            if reviewed_revision == "WORKTREE":
                                try:
                                    candidate_path.resolve(strict=True).relative_to(
                                        package_root.resolve()
                                    )
                                except (OSError, ValueError):
                                    errors.append(label + ".path escapes the package root.")
                                    continue
                                candidate = package_root
                                symlink_path = False
                                for component in pure_path.parts:
                                    candidate = candidate / component
                                    if candidate.is_symlink():
                                        symlink_path = True
                                        break
                                if symlink_path:
                                    errors.append(label + ".path contains a symbolic link.")
                                    continue
                            else:
                                mode_result = subprocess.run(
                                    ["git", "ls-tree", reviewed_revision, "--", path],
                                    cwd=package_root,
                                    capture_output=True,
                                    text=True,
                                    check=False,
                                )
                                if (
                                    mode_result.returncode != 0
                                    or not mode_result.stdout
                                    or mode_result.stdout.startswith("120000 ")
                                ):
                                    errors.append(
                                        label
                                        + ".path is unavailable or a symbolic link at reviewedRevision."
                                    )
                                    continue
                            if path not in tracked_paths:
                                errors.append(
                                    label
                                    + ".path is outside the reviewed tracked scope."
                                )
                    excluded_paths.append(path)
                if not isinstance(reason, str) or not reason.strip():
                    errors.append(label + ".reason must be nonempty.")
            if len(excluded_paths) != len(set(excluded_paths)):
                errors.append("packet.contextManifest.excludedFiles contains duplicate paths.")
            overlap = set(paths) & set(excluded_paths)
            if overlap:
                errors.append(
                    "packet.contextManifest loaded/excluded paths overlap: "
                    + ", ".join(sorted(overlap))
                )
            required_exclusions = {
                "reference/REVIEW_RECORD.schema.json",
                "reference/validate_packet_contract.py",
                "reference/validate_artifact_handoff.py",
                "reference/validate_no_write_receipts.py",
                "reference/REVIEW_RECORD.md",
                "reference/OWNER_DISPOSITION.md",
                "reference/PROVENANCE.md",
            }
            missing_exclusions = required_exclusions - set(paths) - set(excluded_paths)
            if missing_exclusions:
                errors.append(
                    "packet.contextManifest omits validation/template exclusions: "
                    + ", ".join(sorted(missing_exclusions))
                )

    scope = record.get("scope")
    if not isinstance(scope, dict):
        errors.append("scope must be an object.")
    else:
        scope_matches = {
            "baseRevision": scope.get("baseRevision"),
            "reviewedRevision": scope.get("reviewedRevision"),
            "scopeFingerprint": scope.get("reviewScopeFingerprint"),
            "securityClassification": scope.get("securityClassification"),
        }
        for field, expected in scope_matches.items():
            if packet.get(field) != expected:
                errors.append("packet." + field + " does not match scope.")
        if isinstance(manifest, dict) and manifest.get("reviewedRevision") != scope.get(
            "reviewedRevision"
        ):
            errors.append(
                "packet.contextManifest.reviewedRevision does not match scope.reviewedRevision."
            )

    evidence_manifest = packet.get("evidenceManifest")
    if not isinstance(evidence_manifest, dict):
        errors.append("packet.evidenceManifest must be an object.")
    else:
        references = evidence_manifest.get("references")
        if not isinstance(references, list) or not references:
            errors.append("packet.evidenceManifest.references must be nonempty.")
        else:
            available_evidence = False
            artifact_ids = []
            for index, reference in enumerate(references):
                label = "packet.evidenceManifest.references[" + str(index) + "]"
                if not isinstance(reference, dict):
                    errors.append(label + " must be an object.")
                    continue
                artifact_id = reference.get("artifactId")
                if isinstance(artifact_id, str) and artifact_id:
                    artifact_ids.append(artifact_id)
                if reference.get("scopeFingerprint") != packet.get("scopeFingerprint"):
                    errors.append(label + ".scopeFingerprint does not match packet scope.")
                if reference.get("available") is True:
                    available_evidence = True
                if reference.get("trackedFile") is True:
                    locator = reference.get("locator")
                    pure_path = PurePosixPath(locator) if isinstance(locator, str) else None
                    unsafe_locator = (
                        pure_path is None
                        or "\\" in locator
                        or pure_path.is_absolute()
                        or bool(re.match(r"^[A-Za-z]:", locator))
                        or ".." in pure_path.parts
                        or "." in pure_path.parts
                    )
                    if unsafe_locator:
                        errors.append(label + ".locator must be a canonical relative path.")
                    else:
                        candidate_path = package_root / locator
                        if reviewed_revision == "WORKTREE" and not candidate_path.is_file():
                            errors.append(label + ".locator is unavailable.")
                        else:
                            if reviewed_revision == "WORKTREE":
                                try:
                                    candidate_path.resolve(strict=True).relative_to(
                                        package_root.resolve()
                                    )
                                except (OSError, ValueError):
                                    errors.append(label + ".locator escapes the package root.")
                                    continue
                                candidate = package_root
                                symlink_path = False
                                for component in pure_path.parts:
                                    candidate = candidate / component
                                    if candidate.is_symlink():
                                        symlink_path = True
                                        break
                                if symlink_path:
                                    errors.append(label + ".locator contains a symbolic link.")
                                    continue
                                evidence_content = candidate_path.read_bytes()
                            else:
                                mode_result = subprocess.run(
                                    ["git", "ls-tree", reviewed_revision, "--", locator],
                                    cwd=package_root,
                                    capture_output=True,
                                    text=True,
                                    check=False,
                                )
                                if (
                                    mode_result.returncode != 0
                                    or not mode_result.stdout
                                    or mode_result.stdout.startswith("120000 ")
                                ):
                                    errors.append(
                                        label
                                        + ".locator is unavailable or a symbolic link at reviewedRevision."
                                    )
                                    continue
                                evidence_result = subprocess.run(
                                    ["git", "show", reviewed_revision + ":" + locator],
                                    cwd=package_root,
                                    capture_output=True,
                                    check=False,
                                )
                                if evidence_result.returncode != 0:
                                    errors.append(
                                        label
                                        + ".locator content is unavailable at reviewedRevision."
                                    )
                                    continue
                                evidence_content = evidence_result.stdout
                            if locator not in tracked_paths:
                                errors.append(
                                    label + ".locator is outside reviewed tracked scope."
                                )
                            else:
                                actual_hash = hashlib.sha256(evidence_content).hexdigest()
                                if reference.get("contentHash") != actual_hash:
                                    errors.append(
                                        label
                                        + ".contentHash does not match tracked evidence."
                                    )
            if len(artifact_ids) != len(set(artifact_ids)):
                errors.append("packet.evidenceManifest contains duplicate artifactId values.")
            references_bytes = json.dumps(
                references, sort_keys=True, separators=(",", ":")
            ).encode("utf-8")
            aggregate_hash = hashlib.sha256(references_bytes).hexdigest()
            if evidence_manifest.get("aggregateHash") != aggregate_hash:
                errors.append(
                    "packet.evidenceManifest.aggregateHash does not match its references."
                )
            if packet.get("evidenceHash") != aggregate_hash:
                errors.append("packet.evidenceHash does not match evidence manifest.")
            if evidence_manifest.get("scopeFingerprint") != packet.get(
                "scopeFingerprint"
            ):
                errors.append(
                    "packet.evidenceManifest.scopeFingerprint does not match packet scope."
                )
            blockers = record.get("blockers", [])
            if (
                packet.get("securityClassification") != "none"
                or isinstance(blockers, list)
                and bool(blockers)
            ) and not available_evidence:
                errors.append("Findings and security records require nonempty available evidence.")

    if isinstance(receipt, dict) and isinstance(model_configuration, dict):
        receipt_model = {
            "provider": model_configuration.get("resolvedProvider"),
            "modelTier": model_configuration.get("requestedTier"),
            "model": model_configuration.get("resolvedModel"),
            "effort": model_configuration.get("resolvedEffort"),
            "catalogPath": model_configuration.get("catalogPath"),
            "catalogRevision": model_configuration.get("catalogRevision"),
            "catalogSha256": model_configuration.get("catalogSha256"),
            "runtimeAvailability": model_configuration.get("runtimeAvailability"),
        }
        for field, expected in receipt_model.items():
            if receipt.get(field) != expected:
                errors.append(
                    "receipt." + field + " does not match modelConfiguration."
                )
        if receipt.get("model") == "not_exposed":
            errors.append(
                "not_exposed is not resolved runtime evidence and cannot close a gate."
            )

        role_key = {
            "Owner": "owner",
            "Orchestrator": "owner",
            "Debater": "debater",
            "Tie-Breaker": "tieBreaker",
            "SecuritySpecialist": "securitySpecialist",
            "Helper": "helper",
        }.get(receipt.get("workerRole"))
        participants = record.get("participants", {})
        participant = participants.get(role_key) if isinstance(participants, dict) else None
        if isinstance(participant, dict):
            for field, expected in receipt_model.items():
                if participant.get(field) != expected:
                    errors.append(
                        "participant." + field + " does not match receipt resolution."
                    )
        if receipt.get("workerRole") == "Tie-Breaker":
            owner = participants.get("owner") if isinstance(participants, dict) else None
            debater = (
                participants.get("debater")
                if isinstance(participants, dict)
                else None
            )
            if not isinstance(owner, dict) or not isinstance(debater, dict):
                errors.append(
                    "Tie-Breaker resolution requires Owner and Debater metadata."
                )
            else:
                tie_identity = (receipt.get("provider"), receipt.get("model"))
                for comparison_role, comparison in (
                    ("Owner", owner),
                    ("Debater", debater),
                ):
                    comparison_identity = (
                        comparison.get("provider"),
                        comparison.get("model"),
                    )
                    if tie_identity == comparison_identity:
                        errors.append(
                            "Tie-Breaker model must be distinct from "
                            + comparison_role
                            + "."
                        )

    resume = packet.get("resumeState")
    if resume is not None:
        if not isinstance(resume, dict):
            errors.append("packet.resumeState must be an object or null.")
        elif not isinstance(receipt, dict):
            errors.append("A resumeState cannot be validated without a receipt.")
        else:
            receipt_matches = {
                "requestId": receipt.get("requestId"),
                "assignmentId": receipt.get("assignmentId"),
                "sessionId": receipt.get("sessionId"),
                "workerRole": receipt.get("workerRole"),
                "effectiveModel": receipt.get("model"),
                "effectiveProvider": receipt.get("provider"),
                "effectiveTier": receipt.get("modelTier"),
                "scopeFingerprint": receipt.get("reviewScopeFingerprint"),
                "round": receipt.get("round"),
                "packetId": packet.get("packetId"),
                "evidenceFingerprint": packet.get("evidenceHash"),
            }
            for field, expected in receipt_matches.items():
                if resume.get(field) != expected:
                    errors.append("resumeState." + field + " does not match the active packet/receipt.")
            role_participant_keys = {
                "Owner": "owner",
                "Orchestrator": "owner",
                "Debater": "debater",
                "Tie-Breaker": "tieBreaker",
                "SecuritySpecialist": "securitySpecialist",
                "Helper": "helper",
            }
            participant_key = role_participant_keys.get(receipt.get("workerRole"))
            participant = record.get("participants", {}).get(participant_key)
            if not isinstance(participant, dict):
                errors.append("resumeState worker role has no active participant.")
            elif resume.get("workerName") != participant.get("identity"):
                errors.append("resumeState.workerName does not match the active worker identity.")
            model_configuration = packet.get("modelConfiguration")
            if isinstance(model_configuration, dict):
                policy_bytes = json.dumps(
                    model_configuration, sort_keys=True, separators=(",", ":")
                ).encode("utf-8")
                policy_hash = hashlib.sha256(policy_bytes).hexdigest()
                if resume.get("modelPolicyFingerprint") != policy_hash:
                    errors.append("resumeState.modelPolicyFingerprint does not match modelConfiguration.")
                if resume.get("effectiveModel") != model_configuration.get("resolvedModel"):
                    errors.append("resumeState.effectiveModel does not match modelConfiguration.")
                if resume.get("effectiveProvider") != model_configuration.get(
                    "resolvedProvider"
                ):
                    errors.append(
                        "resumeState.effectiveProvider does not match modelConfiguration."
                    )
                if resume.get("effectiveTier") != model_configuration.get(
                    "requestedTier"
                ):
                    errors.append(
                        "resumeState.effectiveTier does not match modelConfiguration."
                    )
            else:
                errors.append("resumeState requires packet.modelConfiguration.")
            packet_without_resume = dict(packet)
            packet_without_resume.pop("resumeState", None)
            packet_bytes = json.dumps(
                packet_without_resume, sort_keys=True, separators=(",", ":")
            ).encode("utf-8")
            packet_hash = hashlib.sha256(packet_bytes).hexdigest()
            if resume.get("packetHash") != packet_hash:
                errors.append("resumeState.packetHash does not match the active packet.")
            compatibility_input = {
                "assignmentId": resume.get("assignmentId"),
                "requestId": resume.get("requestId"),
                "sessionId": resume.get("sessionId"),
                "workerName": resume.get("workerName"),
                "workerRole": resume.get("workerRole"),
                "effectiveModel": resume.get("effectiveModel"),
                "effectiveProvider": resume.get("effectiveProvider"),
                "effectiveTier": resume.get("effectiveTier"),
                "modelPolicyFingerprint": resume.get("modelPolicyFingerprint"),
                "scopeFingerprint": resume.get("scopeFingerprint"),
                "evidenceFingerprint": resume.get("evidenceFingerprint"),
                "receiptHash": resume.get("receiptHash"),
                "packetId": resume.get("packetId"),
                "packetHash": resume.get("packetHash"),
                "round": resume.get("round"),
            }
            compatibility_bytes = json.dumps(
                compatibility_input, sort_keys=True, separators=(",", ":")
            ).encode("utf-8")
            compatibility_hash = hashlib.sha256(compatibility_bytes).hexdigest()
            if resume.get("compatibilityFingerprint") != compatibility_hash:
                errors.append(
                    "resumeState.compatibilityFingerprint does not match correlated resume identity."
                )
            receipt_bytes = json.dumps(
                receipt, sort_keys=True, separators=(",", ":")
            ).encode("utf-8")
            receipt_hash = hashlib.sha256(receipt_bytes).hexdigest()
            if resume.get("receiptHash") != receipt_hash:
                errors.append("resumeState.receiptHash does not match the active receipt.")

if errors:
    print("Validation failed:", file=sys.stderr)
    for error in errors:
        print("- " + error, file=sys.stderr)
    sys.exit(1)

print("Packet contract validation passed.")
