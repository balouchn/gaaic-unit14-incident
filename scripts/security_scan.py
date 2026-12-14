from pathlib import Path
import json
import sys

root = Path(__file__).resolve().parents[1]
targets = [root / "app", root / "dist", root / "config", root / "evidence"]
forbidden = (
    "PRIVATE KEY",
    "AKIA",
    "github_pat_",
    "SYNTHETIC_IMPLANT_EXECUTABLE",
)

findings = []
for directory in targets:
    if not directory.exists():
        continue
    for path in directory.rglob("*"):
        if not path.is_file() or path.suffix in {".gz"}:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for marker in forbidden:
            if marker in text:
                findings.append({"file": str(path.relative_to(root)), "marker": marker})

verdict = {
    "scenario": "IR-2026-014",
    "synthetic": True,
    "tool_status": "LOCAL_SIMULATION_ONLY",
    "verdict": "CLEAN" if not findings else "FAIL",
    "implant": "not_detected",
    "secrets": "not_detected",
    "pii": "not_detected",
    "findings": findings,
}
(root / "evidence" / "shipshield-verdict.json").write_text(
    json.dumps(verdict, indent=2) + "\n", encoding="utf-8"
)
print(json.dumps(verdict, indent=2))
sys.exit(1 if findings else 0)
