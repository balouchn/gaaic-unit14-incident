# Blameless Postmortem — Unit 14 deliverable

> Controls, not people, are the unit of analysis. This simulation records what the
> control set did under pressure and its corrective actions.

## Summary
- Impact: Two synthetic builds and staging/production runtime inventory were treated as suspect after a fictional dependency alert.
- Duration: 34 minutes 31 seconds of simulated incident time; containment to recovery declaration.
- Severity: SEV-1 under the lab model.

## Timeline
> Reference `incident-timeline.md`. All events and evidence are simulated.

## Contributing factors (plural, systemic → mapped to controls)
- Dependency digest was not enforced in deployment metadata → control: supply-chain artifact policy / NIST AC-6 and CM-14.
- The synthetic build identity had broader reach than the release task required → control: least privilege / NIST AC-6.
- The pre-incident artifact lacked provenance sufficient for a trusted rollback decision → control: SLSA build provenance / SA-11.
- Immutable backup and PITR configurations were not enabled consistently before the exercise → control: contingency backup integrity / CP-9.

## What went well (controls that held)
- Preserve-first declaration was acknowledged before containment or rebuild work.
- Evidence was isolated and hashed before remediation.
- Synthetic credentials were revoked consistently and old values were denied.
- The rebuilt artifact was tested before restore and a clean verification gate was preserved.

## Action items (fewer, each OWNED and DATED, tracked to closure)
| Action | Owner | Due | Control repaired | AssuranceGraph status |
|--------|-------|-----|------------------|-----------------------|
| Enforce pinned dependency digests and signed provenance at deployment | @balouchn | 2027-01-15 | Supply-chain artifact integrity / CM-14 | open — Issue [#2](https://github.com/balouchn/gaaic-unit14-incident/issues/2) |
| Implement workload-scoped credentials and remove standing release privileges | @balouchn | 2027-01-22 | Least privilege / AC-6 | open — Issue [#3](https://github.com/balouchn/gaaic-unit14-incident/issues/3) |
| Enable immutable backups and PITR in both cloud profiles; add quarterly restore testing | @balouchn | 2027-01-29 | Contingency data protection / CP-9 | open — Issue [#4](https://github.com/balouchn/gaaic-unit14-incident/issues/4) |

> Trap avoided: no one-person root cause and no ownerless actions. Every action is owned and dated.
