# Phase 2 targeted recovery readiness statement

Generated: 2026-12-02T12:00:00Z

## Verdict

**BLOCKED — metadata/registry work complete; documentary acquisition is not authorized.**

- `resume_authorized=false`
- `deletion_authorized=false`
- `mass_acquisition_authorized=false`
- `pilot_executed=false`
- Phase 1 worker remains paused at checkpoint 100.

## What Phase 2 established

- A provenance-controlled target registry separates archival identifiers, court/police records, institutions, properties/entities, people/relationships and academic metadata.
- Official catalogue metadata and legal-record metadata are separated from examined document contents.
- The Kew/East Kew Newhaven Private Hospital and St Paul's/Phillip Island Newhaven institutions are kept distinct.
- The 2020 Cusack article and 2026 Watts article have lawful metadata/repository alternatives recorded; both remain `FULL_TEXT_UNAVAILABLE` for this Phase 2 pass.
- Independent positive and negative controls were recorded and the v7 classifier was run in a mocked, zero-fetch path.

## Validation result

    The mocked v7 control run evaluated 8 controls. `all_pass=true`; real HTTP calls: `0`; document fetches: `0`; live databases modified: `false`.

The independent target-positive count is 2; independent institutional-positive count is **0**. The institutional control gap therefore remains a blocker.

## Remaining blockers

1. Independently verified Family-linked CCI/CTJH/VPOL/VPRS/police-exhibit/Royal Commission-exhibit institutional controls remain insufficient.
2. F12/0316, FOI-00071607, VPRS records, police/Children's Court records and the Newhaven inquest/regulatory route remain unacquired or unresolved.
3. The two academic records remain full-text unavailable despite metadata recovery.
4. The 75 missing sidecars remain unavailable/quarantined; no reconstruction or reacquisition was attempted.
5. The proposed acquisition pilot is not approval and was not executed.

## Protected-input observations

The Phase 2 integrity report records SHA-256 and byte observations for the protected manifest, canonical register, checkpoint, live databases and classifier code. No protected input is modified by this workspace.

## Required next decision

Do not resume discovery or execute the pilot. Obtain separate operator approval only after the control gap and access routes are resolved, then re-run the full gate audit.
