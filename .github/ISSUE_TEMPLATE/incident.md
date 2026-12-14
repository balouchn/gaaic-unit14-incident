---
name: Incident
about: Open at minute zero. This issue IS the incident log.
title: "[INCIDENT] <service> — <short description>"
labels: incident
---

## Declaration (minute zero)
- Declared at (UTC): 2026-12-14 15:18:06Z
- Incident Commander: @simulated-incident-commander
- Communications Lead: @simulated-comms
- Operations / Investigation: @simulated-operations
- Scribe: @simulated-scribe
- Severity: SEV-1 — fictional suspected production dependency compromise
- Preserve-first rule acknowledged (SEV-1/2): [x]

## Timeline (append-only; every action with a UTC time)
- 2026-12-14 15:18:06Z  declared; roles assigned
- 2026-12-14 15:19:12Z  SEV-1 assigned
- 2026-12-14 15:20:31Z  preserve-first gate acknowledged

## Scope (filled as preservation makes it answerable)
- Affected service(s): Northstar Dispatch Portal simulation
- Affected identities / credentials: `sim/northstar-build-prod` and synthetic credential labels
- Affected builds / environments: `nbp-2026-12-14-001`, `nbp-2026-12-14-002`; staging and production
- Data in scope: synthetic dispatch fixture only

## Communications log
- Internal updates: 15:20Z, 15:35Z, 15:52Z simulated updates
- External message (hour two) — not required in the controlled exercise

## Action items (each becomes a tracked issue: owner + due date)
- [ ] owner: @balouchn due: 2027-01-15 control: signed provenance/digest enforcement — #2
- [ ] owner: @balouchn due: 2027-01-22 control: least privilege — #3
- [ ] owner: @balouchn due: 2027-01-29 control: immutable backup/PITR — #4
