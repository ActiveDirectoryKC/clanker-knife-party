import argparse
import hashlib
import json
import re
import sys
from pathlib import Path


def read_text(path):
    return path.read_text(encoding="utf-8")


def read_version(root):
    version_path = root / "VERSION"
    version = read_text(version_path).strip()
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise RuntimeError("Invalid VERSION: " + version)
    return version


def extract_skill_version(root):
    text = read_text(root / "SKILL.md")
    match = re.search(r"Formal compatibility alias:\s+\*\*Adversarial review\*\*\.\s+Version\s+\*\*([0-9]+\.[0-9]+\.[0-9]+)\*\*\.", text)
    if not match:
        raise RuntimeError("SKILL.md has no recognizable version")
    return match.group(1)


def package_hash(root):
    manifest_path = root / "PACKAGE_FILESET.txt"
    if not manifest_path.is_file():
        raise RuntimeError("PACKAGE_FILESET.txt unavailable")
    manifest_lines = read_text(manifest_path).splitlines()
    manifest_lines = [line.strip() for line in manifest_lines if line.strip()]
    if len(manifest_lines) != len(set(manifest_lines)):
        raise RuntimeError("PACKAGE_FILESET.txt contains duplicates")
    if any(line.startswith("/") or ".." in Path(line).parts or line == "PACKAGE_FILESET.txt" for line in manifest_lines):
        raise RuntimeError("PACKAGE_FILESET.txt contains an invalid path")
    digest = hashlib.sha256()
    digest.update(b"PACKAGE_FILESET.txt\0")
    digest.update(manifest_path.read_bytes())
    digest.update(b"\0")
    for relative in manifest_lines:
        path = root / relative
        if not path.is_file():
            raise RuntimeError("package file unavailable: " + relative)
        digest.update(relative.encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def validate_repository(root):
    version = read_version(root)
    failures = []

    skill_version = extract_skill_version(root)
    if skill_version != version:
        failures.append("SKILL.md version mismatch: " + skill_version)

    readme = read_text(root / "README.md")
    readme_match = re.search(r"Version:\s+\*\*([0-9]+\.[0-9]+\.[0-9]+)\*\*", readme)
    if not readme_match or readme_match.group(1) != version:
        failures.append("README.md version mismatch")

    schema = json.loads(read_text(root / "reference" / "REVIEW_RECORD.schema.json"))
    schema_version = schema["properties"]["skillVersion"].get("const")
    if schema_version != version:
        failures.append("review-record schema version mismatch: " + str(schema_version))

    example_path = root / "examples" / "light-commit-pass.md"
    example_text = read_text(example_path)
    example_match = re.search(r'"skillVersion":\s*"([^"]+)"', example_text)
    if not example_match or example_match.group(1) != version:
        failures.append("representative example version mismatch")

    record_template = read_text(root / "reference" / "REVIEW_RECORD.md")
    record_match = re.search(r"Skill version:\s*([0-9]+\.[0-9]+\.[0-9]+)", record_template)
    if not record_match or record_match.group(1) != version:
        failures.append("representative review-record template mismatch")

    for test_path in (
        root / "tests" / "artifact-handoff-contract.test.py",
        root / "tests" / "personality-contract.test.py",
    ):
        text = read_text(test_path)
        for match in re.findall(r'== \{"const": "([0-9]+\.[0-9]+\.[0-9]+)"\}|== "([0-9]+\.[0-9]+\.[0-9]+)"', text):
            observed = match[0] or match[1]
            if observed != version:
                failures.append(test_path.name + " version mismatch: " + observed)

    return version, failures


def validate_installed(root, installed_root):
    failures = []
    installed_skill = installed_root / "SKILL.md"
    if not installed_skill.is_file():
        return ["installed SKILL.md unavailable"], None

    installed_text = read_text(installed_skill)
    match = re.search(r"Formal compatibility alias:\s+\*\*Adversarial review\*\*\.\s+Version\s+\*\*([0-9]+\.[0-9]+\.[0-9]+)\*\*\.", installed_text)
    installed_version = match.group(1) if match else None
    if installed_version is None:
        failures.append("installed SKILL.md has no recognizable version")
    elif installed_version != read_version(root):
        failures.append("installed SKILL.md mismatch: " + installed_version)

    repo_hash = package_hash(root)
    installed_manifest = installed_root / "PACKAGE_FILESET.txt"
    if not installed_manifest.is_file():
        failures.append("installed package file set unavailable")
        installed_hash = None
    else:
        installed_hash = package_hash(installed_root)
        if installed_hash != repo_hash:
            failures.append("installed package-content hash mismatch")

    return failures, (installed_version, repo_hash, installed_hash)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--installed-skill-root", dest="installed_root")
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    try:
        version, failures = validate_repository(root)
        print("Repository version:", version)
        print("Repository package hash:", package_hash(root))

        if args.installed_root:
            installed_root = Path(args.installed_root).resolve()
            installed_failures, installed = validate_installed(root, installed_root)
            failures.extend(installed_failures)
            if installed:
                installed_version, repo_hash, installed_hash = installed
                print("Requested version:", version)
                print("Observed installed skill version:", installed_version or "UNAVAILABLE")
                print("Repository package hash:", repo_hash)
                print("Installed package hash:", installed_hash or "UNAVAILABLE")

        if failures:
            print("VERSION PROVENANCE FAILURE", file=sys.stderr)
            for failure in failures:
                print("- " + failure, file=sys.stderr)
            return 1

        print("VERSION PROVENANCE PASS")
        return 0
    except Exception as error:
        print("VERSION PROVENANCE FAILURE: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
