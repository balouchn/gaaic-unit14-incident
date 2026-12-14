# Containment — Unit 14 deliverable

> What was done to STOP it, and the evidence PRESERVED before remediation.
> All actions below are simulated with synthetic identities and inert fixtures.

## Contain (cut reach — do not destroy)
- Compromised identity disabled at (UTC): 2026-12-14 15:21:05Z
- Identity: `sim/northstar-build-prod`
- Sessions / tokens revoked: yes — two synthetic CI sessions and one synthetic deploy token
- Resources isolated (kept running): `sim-nbp-worker-01` and `sim-nbp-worker-02`; running state retained
- Deploys / CI frozen: GitHub Actions-style deployments for `dispatch-portal` frozen at 15:23:01Z

## Preserve (before any change)
- Snapshots taken: simulated disk snapshot `sim-snap-nbp-014-001`; memory fixture `memory-fixture.txt`; container image digest `sha256:aaaaaaaa...`
- Logs copied to WORM sink: simulated object lock sink `northstar-incident-worm/IR-2026-014/`
- Evidence hashed on collection: see `evidence/SHA256SUMS`
- Chain of custody: see `evidence/custody.md`

## Preserve gate
- [x] Snapshots and logs copied out and hashed BEFORE eradication began
- Confirmed by IC: `@simulated-incident-commander`
