import hashlib
from pathlib import Path

root = Path(__file__).resolve().parents[1]
evidence = root / "evidence"
manifest = evidence / "SHA256SUMS"
lines = ["# Evidence SHA-256 manifest", "# Generated in the controlled Unit 14 simulation"]
for path in sorted(p for p in evidence.iterdir() if p.is_file() and p.name != "SHA256SUMS"):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    lines.append(f"{digest}  evidence/{path.name}")
manifest.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(manifest)
