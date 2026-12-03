# Case Study 35 — Phase 2 targeted recovery

Generated: 2026-12-02T12:00:00Z

This directory is a separate, non-destructive Phase 2 workspace. It contains
metadata registries, evidence-status classifications, control sets, a mocked
v7 validation, a non-executing pilot proposal, provenance records and an
integrity report.

## Authorization boundary

- `resume_authorized=false`
- `deletion_authorized=false`
- `mass_acquisition_authorized=false`
- `pilot_executed=false`

No live queue, discovery database, relevance database, 939-document manifest,
canonical register, acquired files or missing-sidecar dispositions were
modified. The Kew/East Kew Newhaven Private Hospital and St Paul's/Phillip
Island Newhaven institutions are deliberately kept separate.

## Deliverables

The seven registry files are under `01_REGISTRIES`; positive/negative controls
and the mocked classifier result are under `02_CONTROLS`; the pilot proposal
and readiness statement are under `03_REPORTS`; provenance and hashes are under
`00_CONTROL` and `04_INTEGRITY`.
