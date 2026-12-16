# Case Study 35 — Phase 2 targeted recovery

**Status:** ten remaining Phase 2 files integrated into canonical archive domains; Phase 2 itself remains a mocked, non-acquisition exercise.

## Canonical records

- **60-target registry:** `01_MASTER_INDEX/REGISTERS/CASE35_PHASE2_TARGET_REGISTRY_20261202.csv`
- **Mocked validation and control sets:** `14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_PHASE2/CONTROLS/`
- **Integrity report:** `14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_PHASE2/phase2_integrity_report_20261202.json`
- **Artifact hash manifest:** `13_ACQUISITION_LOGS/PROVENANCE/CASE35_PHASE2/`
- **Classification exceptions:** `14_AUDITS_VALIDATION/RECONCILIATION/CASE35_PHASE2/phase2_classification_exceptions.csv`
- **Dependency graph and relationship conflicts:** `12_EVIDENCE_CROSS_REFERENCES/CASE35_PHASE2/`
- **Top 25 research actions:** `11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_PHASE2_TARGETED_RECOVERY/phase2_top25_research_actions.csv`

## Scope and limits

Phase 2 performed no document fetch, no live acquisition, no pilot, no deletion, no mass acquisition, and no database modification. The `all_pass=true` result in the mocked validation file only means the classifier matched the expected mock controls. It records zero independently verified institutional positive controls.

The 19 classification exceptions (7 HIGH, 12 MEDIUM) and 15 relationship conflicts (1 CRITICAL, 12 HIGH, 2 MEDIUM) are preserved as active review registers. Do not silently merge Newhaven Kew with St Paul's/Phillip Island, resolve 85/86 Normanby Road, or identify Mayday Hills Dr Howard Whitaker as Newhaven's Lance Howard Whitaker without the primary records listed in the conflicts register.

The dependency graph is a planning product, not evidence. The 75 missing sidecars remain unavailable; none were reconstructed or reacquired.

See [the Phase 2 restructuring audit](../../../14_AUDITS_VALIDATION/RECONCILIATION/CASE35_PHASE2_RESTRUCTURE_AUDIT_2026-12-16.md).


## Additional Phase 2 research outputs

The original acquisition-pilot proposal, readiness statement, independent audit, and positive-control recovery plan are now in the `REPORTS/` and `ANALYSIS/` subfolders. The Phase 3 research plan is in the Phase 3 hub's `PLANS/` folder. The original Phase 2 README is preserved as `LEGACY_SOURCE_README_20261202.md`.
