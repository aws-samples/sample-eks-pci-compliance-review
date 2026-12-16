#!/usr/bin/env python3
"""Static checks that keep the skill's read-only promise enforced outside SKILL.md.

Fails if the IAM policy allows a non-read action, the RBAC role grants a write verb
or access to Secrets/pod logs, the VERSION file is malformed, or the check count in
SKILL.md disagrees with references/checks.md.
"""
import json, re, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
errors = []

# IAM: only read-style actions
policy = json.loads((root / "evaluations/iam/pci-eval-readonly-policy.json").read_text())
read_prefixes = ("Get", "List", "Describe", "BatchGet")
for st in policy["Statement"]:
    if st.get("Effect") != "Allow":
        continue
    for action in st["Action"] if isinstance(st["Action"], list) else [st["Action"]]:
        name = action.split(":", 1)[1]
        if "*" in name or not name.startswith(read_prefixes):
            errors.append(f"IAM action not read-only: {action}")

# RBAC: get/list/watch only, never secrets or pods/log
rbac = (root / "evaluations/rbac/pci-eval-readonly-clusterrole.yaml").read_text()
import yaml
for doc in yaml.safe_load_all(rbac):
    if doc and doc.get("kind") == "ClusterRole":
        for rule in doc["rules"]:
            bad = set(rule["verbs"]) - {"get", "list", "watch"}
            if bad:
                errors.append(f"RBAC write verbs: {sorted(bad)}")
            for res in rule["resources"]:
                if res in ("secrets", "pods/log", "pods/exec", "*"):
                    errors.append(f"RBAC grants forbidden resource: {res}")

# Version
version = (root / "VERSION").read_text().strip()
if not re.fullmatch(r"\d+\.\d+\.\d+", version):
    errors.append(f"VERSION is not semver: {version!r}")
if f"## [{version}]" not in (root / "CHANGELOG.md").read_text():
    errors.append(f"CHANGELOG.md has no entry for {version}")

# Check counts
skill = (root / "SKILL.md").read_text()
m = re.search(r"\*\*(\d+) checks\*\*", skill)
t = re.search(r"Total baseline checks: (\d+)", (root / "references/checks.md").read_text())
if not (m and t) or m.group(1) != t.group(1):
    errors.append(f"check count mismatch: SKILL.md={m and m.group(1)} checks.md={t and t.group(1)}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("validate: ok")
