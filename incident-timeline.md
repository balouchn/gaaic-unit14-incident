# Incident Timeline — Unit 14 deliverable

> IR-2026-014 — Fictional Northstar Logistics "Dispatch Portal" dependency compromise.
> All systems and credentials are simulated. Facts below are established from the preserved
> evidence set, not from memory.

| UTC time | Event | How established | Evidence ref (hash) |
|----------|-------|-----------------|---------------------|
| 2026-12-14 15:18:06Z | Minute zero: incident declared; roles assigned: IC, Comms, Ops, Scribe | `.github/ISSUE_TEMPLATE/incident.md` issue record; append-only timeline | `evidence/incident-declaration.json` |
| 2026-12-14 15:19:12Z | SEV-1 assigned: suspected production dependency compromise | Detection fixture and incident issue | `evidence/dependency-alert.json` |
| 2026-12-14 15:20:31Z | Preserve-first gate acknowledged; no remediation started | IC confirmation recorded in timeline | `evidence/preserve-gate.json` |
| 2026-12-14 15:21:05Z | Service identity `sim/northstar-build-prod` disabled; synthetic sessions/tokens revoked | Simulated cloud action log | `evidence/containment-actions.json` |
| 2026-12-14 15:22:18Z | Affected host/container quarantined; running state retained | Simulated network isolation record | `evidence/containment-actions.json` |
| 2026-12-14 15:23:01Z | Deployments and CI releases frozen | Simulated release freeze record | `evidence/containment-actions.json` |
| 2026-12-14 15:25:44Z | Disk, logs, and inert dependency metadata preserved in evidence set | Collection and custody log | `evidence/custody.md` |
| 2026-12-14 15:27:10Z | Evidence hashes calculated over collected files | SHA-256 manifest | `evidence/SHA256SUMS` |
| 2026-12-14 15:31:22Z | Scope established: builds `nbp-2026-12-14-001` and `nbp-2026-12-14-002`; prod/staging affected | Build/environment inventory | `config/affected-builds.json` |
| 2026-12-14 15:35:40Z | Synthetic credential classes rotated and old values revoked | Rotation record | `config/credential-rotation.json` |
| 2026-12-14 15:42:18Z | From-source rebuild completed from known-good commit `a7c91ef` | GitHub Actions-style build log and provenance | `dist/provenance.json` |
| 2026-12-14 15:44:03Z | Local security scan returned clean; no implant, secrets, or PII fixtures detected | Scan script output | `evidence/shipshield-verdict.json` |
| 2026-12-14 15:48:26Z | Immutable restore simulation completed within RTO/RPO | AWS/GCP restore comparison | `evidence/recovery-comparison.json` |
| 2026-12-14 15:50:11Z | CTOScore before/after simulation recorded; readiness rose from 52 to 78 | Local assessment fixture | `evidence/ctoscore-before-after.json` |
| 2026-12-14 15:52:37Z | IC declared recovery complete after clean rebuild and restore verification | Recovery verification record | `evidence/recovery-verification.json` |

**Where the investigation could NOT reconstruct a fact (a finding):**
- The fictional alert did not include a unique process identifier or network egress session ID. This should be added to future dependency alerts.

**One field we would add to logging/telemetry next time:**
- Dependency package digest (algorithm + value) on every build, matched to the deployed artifact digest.
