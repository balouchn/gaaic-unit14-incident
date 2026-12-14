from pathlib import Path
import hashlib
import json
import tarfile

root = Path(__file__).resolve().parents[1]
dist = root / "dist"
dist.mkdir(exist_ok=True)
artifact = dist / "northstar-dispatch.tar.gz"

with tarfile.open(artifact, "w:gz") as archive:
    for path in sorted((root / "app").glob("*")):
        archive.add(path, arcname=f"app/{path.name}")

digest = hashlib.sha256(artifact.read_bytes()).hexdigest()
provenance = {
    "scenario": "IR-2026-014",
    "synthetic": True,
    "builder": "GitHub Actions-style local simulation",
    "source_commit": "a7c91ef",
    "dependencies": "pinned in app/dependency-manifest.json",
    "predicateType": "https://slsa.dev/provenance/v1",
    "artifact": artifact.name,
    "sha256": digest,
    "build_type": "https://slsa.dev/container-based-build/v1",
    "attestation_status": "fixture"
}
(dist / "provenance.json").write_text(json.dumps(provenance, indent=2) + "\n", encoding="utf-8")
print(f"Built {artifact.name}")
print(f"SHA-256 {digest}")
