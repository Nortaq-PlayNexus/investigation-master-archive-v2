# Case Study 35 — legacy research-report consolidation audit

**Audit date:** 16 December 2026  
**Scope:** 76 tracked reports and work products previously nested under `11_RESEARCH_ANALYSIS/REPORTS/WHOLE_PC/D_DRIVE/CASE35_DOCHUNTER_DISCOVERY/`.

## Result

<badge color="success">76 reports consolidated into canonical workstreams</badge>

All 76 files were moved using their existing Git blob IDs. No source bytes were rewritten. A comparison against the rest of the repository found no identical Git blob copies elsewhere for these 76 records, and no destination-path collisions.

| Workstream | Files | New canonical destination |
|---|---:|---|
| General Case Study 35 gate/validation reports and deletion/disposition registers | 6 | `14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_DOCHUNTER/` and `14_AUDITS_VALIDATION/RECONCILIATION/CASE35_DOCHUNTER/` |
| Phase 2 targeted recovery research outputs | 6 | `11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_PHASE2_TARGETED_RECOVERY/` |
| Phase 3 completion summaries and research plan | 5 | `11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_PHASE3_LIVE_RECOVERY/` |
| Phase 4 reports, catalogue notes, lawful-enquiry drafts, and Storey analyses | 23 | `11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_PHASE4_UNRESOLVED_RECORD_RECOVERY/` |
| DOJ Epstein / Hamilton-Byrne research, checkpoint transcripts, analysis, C005 author-provenance work | 37 | `11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_EFTA_HAMILTON_BYRNE/`, plus canonical transcript/log destinations |
| **Total** | **76** | |

## Important handling notes

- The three deletion/disposition CSVs are retained as audit proposals/registers. No deletion was executed by this consolidation.
- The Phase 2 acquisition-pilot proposal and readiness statement remain proposals; the Phase 2 integrity report states no pilot or document fetch occurred.
- The Phase 3 reports are historical summaries and must be read with the 16 December 2026 Phase 3 challenge-response correction. The original completion counts remain under revalidation.
- The Phase 4 Storey reports are research outputs. Reported and hypothetical relationships remain leads, not resolved identities or facts.
- The EFTA research materials remain Tier 3 submission/candidate research. DOJ library inclusion is not DOJ endorsement; duplicate pages are not independent corroboration; author-provenance and cross-case hypotheses require independent primary-source corroboration.
- The `relevant_text_dump` is an extracted text derivative, not an original document. The external source search log is an acquisition record.

## Hash limitation

The current Git blob IDs were preserved unchanged during relocation. The original D-drive inventory SHA-256 values have not been independently rehashed against every raw blob. See [the Batch P raw-blob SHA-256 spot-check](CASE35_BATCH_P_RAW_BLOB_SHA256_SPOTCHECK_2026-12-16.md).
