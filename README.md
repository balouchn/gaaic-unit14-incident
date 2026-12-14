# CPS 5981 Unit 14 — Incident Response & Recovery

This repository contains a controlled, synthetic incident-response lab for
IR-2026-014. It is not a real compromise and contains no executable malicious
payload or real credential.

## Run locally

```powershell
python scripts/build_artifact.py
python scripts/security_scan.py
python scripts/simulate_restore.py
python scripts/hash_evidence.py
python scripts/generate_memo_pdf.py
python scripts/run_test.py
```

## Required incident artifacts

- `incident-timeline.md`
- `containment.md`
- `rotation-rebuild.md`
- `postmortem.md`

Supporting evidence is in `evidence/`, synthetic affected-build and credential
records are in `config/`, and the rebuild/provenance output is in `dist/`.

The GitHub workflow in `.github/workflows/build.yml` rebuilds the artifact,
produces a SHA-256 digest and provenance-style metadata, and runs the local
security scan. External ShipShield, CTOScore, and AssuranceGraph exports are
represented by clearly labeled local fixtures; they require manual account
connection and submission to those services.
