# Rotation & Rebuild — Unit 14 deliverable

## Credentials rotated (everything the identity could reach)
| Class | Rotated | Old revoked | Notes |
|-------|---------|-------------|-------|
| API keys / service accounts | Yes | Yes | Synthetic identity `sim/northstar-build-prod` and API key `SYNTHETIC_API_KEY_014` |
| Signing / provenance keys | Yes | Yes | Synthetic signing key and release key rotated; old key not accepted |
| User sessions / tokens | Yes | Yes | Synthetic CI sessions and deploy token revoked |
| Secrets in config / env | Yes | Yes | Synthetic database/app secrets replaced; no real values stored |

## Affected builds / environments
- Affected build(s): `nbp-2026-12-14-001`, `nbp-2026-12-14-002`
- Environments running them: staging and production
- Treated as suspect until proven clean: [x]

## Rebuild from verified source (NOT rollback)
- Known-good source commit: `a7c91ef`
- Dependencies pinned & verified: [x] — see `app/dependency-manifest.json`
- Build provenance / attestation (SLSA): `dist/provenance.json`
- Why rollback-to-prior was NOT used: the prior artifact may contain the compromised dependency and no attestation was available for it
- ShipShield-style verdict on rebuilt artifact: clean [x] — attach `evidence/shipshield-verdict.json`; external ShipShield export pending

## Restore to known-good point
- RTO target / actual: 60 minutes / 30 minutes (simulated)
- RPO target / actual: 15 minutes / 10 minutes (simulated)
- Immutable backup used: AWS Object Lock style and GCP Bucket Lock style
- Two-cloud note: both simulations met the target after immutable retention and PITR were enabled; AWS restored first by 4 minutes. Full comparison is in `evidence/recovery-comparison.json`.
