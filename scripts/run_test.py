import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
required = [
    "incident-timeline.md",
    "containment.md",
    "rotation-rebuild.md",
    "postmortem.md",
    ".github/ISSUE_TEMPLATE/incident.md",
]
missing = [name for name in required if not (root / name).is_file()]
if missing:
    print("Missing:", *missing)
    sys.exit(1)

manifest = json.loads((root / "app" / "dependency-manifest.json").read_text())
assert manifest["synthetic"] is True
assert manifest["source_commit"] == "a7c91ef"

for name in ("provenance.json", "northstar-dispatch.tar.gz"):
    assert (root / "dist" / name).is_file(), name

print("PASS: required artifacts, synthetic manifest, and rebuilt files are present")
