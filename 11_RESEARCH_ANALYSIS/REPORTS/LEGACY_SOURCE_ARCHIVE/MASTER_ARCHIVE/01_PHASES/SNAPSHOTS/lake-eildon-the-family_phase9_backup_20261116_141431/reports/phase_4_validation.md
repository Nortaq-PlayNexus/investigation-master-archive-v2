# Phase 4 Validation Report
Generated: 2026-11-15

## Automated checks (Phase 4 state)
- Source: `data/validation_report_phase4.json`
- **Errors:** 0
- **Warnings:** 3 (orphan-entity heuristics: entities not referenced in base relationships/timeline/legal-proceedings tables — retained intentionally; no deletion/correction of historical records)

## Phase 3 warning audit
- **Audited:** 23 / 23 (`reports/phase_4_warning_audit.csv`)
- **Resolved in data/format:** 23 (13 descriptive-date normalizations with `date_raw` preserved; 10 evidence_gaps column-alignment corrections)
- **Substantive uncertainties preserved:** yes — evidentiary gaps, contradictions, and unverified outcomes remain recorded in EG/PDR/C/LP registers and reports.

## Corrections log (no historical-claim changes)
- 2026-11-15 [Phase 4 data integrity and warning audit]: Corrected evidence_gaps.csv column alignment and normalized UIT descriptive stage dates with date_raw preserved. Audited all 23 Phase 3 warnings individually. (historical_claim_changed=no) — Substantive evidentiary gaps/contradictions remain preserved in records.

## Application/data integrity notes
- Working application: `phase4_visual_intelligence_app/` (static viewer over copied workspace datasets). Run via local HTTP server.
- Lead queue and human-review gate: `data/lead_discovery_queue.csv/json` (44 leads); promotion to verified relationship requires review/evidence.
