import hashlib
import json
import sys
from pathlib import Path

if len(sys.argv) not in (2, 3):
    print("Usage: python -B reference/validate_no_write_receipts.py <record.json> [target-scope]", file=sys.stderr)
    sys.exit(2)

record_path = Path(sys.argv[1])
try:
    record = json.loads(record_path.read_text(encoding="utf-8-sig"))
except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
    print("Unable to read review record: " + str(error), file=sys.stderr)
    sys.exit(2)

if not isinstance(record, dict):
    print("Validation failed: the review record root must be an object.", file=sys.stderr)
    sys.exit(1)

batches = record.get("selfImprovementBatches")
if not isinstance(batches, list) or not batches:
    print("Validation failed: selfImprovementBatches must be a nonempty array.", file=sys.stderr)
    sys.exit(1)

errors = []
optimization_ids = set()
case_batches = {}

context_optimization = record.get("contextOptimization")
triggers = record.get("packet", {}).get("selfImprovementTriggers", {})
no_write_triggered = triggers.get("noWrite") is True
optimization_triggered = triggers.get("optimization") is True
if optimization_triggered and not isinstance(context_optimization, dict):
    errors.append("contextOptimization must be an object.")
elif context_optimization is not None and not isinstance(context_optimization, dict):
    errors.append("contextOptimization must be an object when present.")
elif isinstance(context_optimization, dict):
    modes = context_optimization.get("modes")
    if not isinstance(modes, list):
        errors.append("contextOptimization.modes must be an array.")
    else:
        expected_modes = {"light-commit", "full-final", "final-gate"}
        mode_counts = {}
        for index, mode_record in enumerate(modes):
            if not isinstance(mode_record, dict):
                errors.append("contextOptimization.modes[" + str(index) + "] must be an object.")
                continue
            mode = mode_record.get("mode")
            if not isinstance(mode, str) or not mode:
                errors.append("contextOptimization.modes[" + str(index) + "].mode must be a nonempty string.")
                continue
            mode_counts[mode] = mode_counts.get(mode, 0) + 1
        for mode in sorted(expected_modes):
            if mode_counts.get(mode, 0) != 1:
                errors.append(
                    "contextOptimization.modes must contain exactly one " + mode + " row."
                )
        for mode in sorted(set(mode_counts) - expected_modes):
            errors.append("contextOptimization.modes contains an unexpected mode: " + mode + ".")

for index, batch in enumerate(batches):
    label = "selfImprovementBatches[" + str(index) + "]"
    if not isinstance(batch, dict):
        errors.append(label + " must be an object.")
        continue

    if no_write_triggered:
        before = batch.get("noWriteBeforeFingerprint")
        after = batch.get("noWriteAfterFingerprint")
        if not isinstance(before, str) or not before:
            errors.append(label + ".noWriteBeforeFingerprint must be a nonempty string.")
        if not isinstance(after, str) or not after:
            errors.append(label + ".noWriteAfterFingerprint must be a nonempty string.")
        if isinstance(before, str) and before and isinstance(after, str) and after and before != after:
            errors.append(label + " before/after no-write fingerprints differ.")
        if batch.get("noWriteTargetDelta") != "none":
            errors.append(label + ".noWriteTargetDelta must equal 'none'.")
        if batch.get("noWriteComplete") is not True:
            errors.append(label + ".noWriteComplete must be true.")
        for field in (
            "noWriteTargetScope",
            "noWriteSnapshotSource",
            "noWriteSnapshotSourceEventId",
        ):
            if not isinstance(batch.get(field), str) or not batch.get(field):
                errors.append(label + "." + field + " must be a nonempty host-generated value.")
        if batch.get("noWriteSnapshotResolution") != "authenticated":
            errors.append(label + ".noWriteSnapshotResolution must equal 'authenticated'.")

    receipt_id = batch.get("optimizationReceipt")
    if optimization_triggered and (
        not isinstance(receipt_id, str) or not receipt_id
    ):
        errors.append(label + ".optimizationReceipt must be a nonempty cycle receipt ID.")
    elif isinstance(receipt_id, str) and receipt_id:
        optimization_ids.add(receipt_id)

    selected = batch.get("selectedCaseIds")
    batch_size = batch.get("batchSize")
    if not isinstance(selected, list) or not selected:
        errors.append(label + ".selectedCaseIds must be a nonempty array.")
    else:
        if not isinstance(batch_size, int) or isinstance(batch_size, bool) or batch_size != len(selected):
            errors.append(label + ".batchSize must equal the number of selected case IDs.")
        for case_id in selected:
            if not isinstance(case_id, str) or not case_id:
                errors.append(label + " contains an invalid case ID.")
            else:
                case_batches.setdefault(case_id, []).append((index, batch))

if optimization_triggered and len(optimization_ids) > 1:
    errors.append("All batches in one cycle must reference the same optimizationReceipt.")

for case_id, occurrences in case_batches.items():
    if len(occurrences) < 2:
        continue
    for index, batch in occurrences[1:]:
        retry_ids = batch.get("retryCaseIds", [])
        if not isinstance(retry_ids, list):
            retry_ids = []
        retry_reason = batch.get("retryReason")
        if case_id not in retry_ids or not isinstance(retry_reason, str) or not retry_reason.strip():
            errors.append(
                "Case " + case_id + " appears more than once without a matching retryCaseIds entry and retryReason."
            )

if errors:
    print("Validation failed:", file=sys.stderr)
    for error in errors:
        print("- " + error, file=sys.stderr)
    sys.exit(1)

print(
    "Self-improvement batch/no-write validation passed for "
    + str(len(batches))
    + " batch(es)."
)
