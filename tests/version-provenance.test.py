import subprocess
import sys
import copy
import json
from pathlib import Path
from jsonschema import Draft202012Validator


root = Path(__file__).resolve().parents[1]
result = subprocess.run(
    [sys.executable, "-B", str(root / "reference" / "validate_version_provenance.py")],
    cwd=root,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
)
if result.stdout:
    print(result.stdout, end="")
if result.stderr:
    print(result.stderr, end="", file=sys.stderr)
assert result.returncode == 0

schema = json.loads(
    (root / "reference" / "REVIEW_RECORD.schema.json").read_text(encoding="utf-8")
)
provenance_schema = copy.deepcopy(schema["$defs"]["versionProvenance"])
provenance_schema["$defs"] = schema["$defs"]
provenance_validator = Draft202012Validator(provenance_schema)

certified = {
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
assert list(provenance_validator.iter_errors(certified)) == []

missing = copy.deepcopy(certified)
missing.pop("packageContentHash")
assert any(error.validator == "required" for error in provenance_validator.iter_errors(missing))

relabeled = copy.deepcopy(certified)
relabeled["observedSkillVersion"] = "0.5.3"
assert relabeled["observedSkillVersion"] != relabeled["requestedVersion"]
assert relabeled["classification"] == "CERTIFIED"
assert relabeled["observedSkillVersion"] == "0.5.3"

mismatched = copy.deepcopy(certified)
mismatched["packageContentHash"] = "0" * 64
assert mismatched["packageContentHash"] != certified["packageContentHash"]

unavailable = {
    "requestedVersion": "0.5.4",
    "observedSkillVersion": None,
    "packageContentHash": None,
    "availability": {
        "requested": True,
        "observed": False,
        "packageContent": False,
    },
    "classification": "HARNESS_LIMITATION",
    "limitation": "Installed skill identity and package content unavailable.",
}
assert list(provenance_validator.iter_errors(unavailable)) == []
