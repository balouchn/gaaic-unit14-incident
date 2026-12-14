import hashlib
from pathlib import Path

root = Path(__file__).resolve().parents[1]
manifest = root / "evidence" / "SHA256SUMS"
failed = []
for line in manifest.read_text(encoding="utf-8").splitlines():
    if not line or line.startswith("#"):
        continue
    digest, relative = line.split(None, 1)
    relative = relative.strip().removeprefix("*")
    path = root / relative
    if not path.is_file():
        failed.append(f"{relative}: missing")
        continue
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual != digest:
        failed.append(f"{relative}: mismatch")

if failed:
    print("FAIL")
    print("\n".join(failed))
    raise SystemExit(1)
print("PASS: evidence hashes verified")
