# Full Investigation Change Log
**Started:** 2026-11-15 (master directive)

| datetime | action | files | reason |
|---|---|---|---|
| 2026-11-15 | create_backup | `lake-eildon-the-family_full_backup_2026-11-15_pre_master` | Preserve complete pre-master state |
| 2026-11-15 | create | `reports/full_investigation_starting_audit.md`, `data/full_investigation_starting_audit.json`, `logs/full_investigation_change_log.md` | Phase 0 audit/traceability |
| 2026-11-15 | update | `sources/source_registry.csv`, `primary_document_inventory.csv`, `data/primary_document_requests.csv`, `data/legal_proceedings.csv`, `data/evidence_gaps.csv`, `data/timeline_events.csv`, `data/relationships.csv`, `data/claim_source_crossref.csv`, `data/lead_discovery_queue.*`, `sources/S014_creese_settlement_notice.md`, `sources/S016_kibby_v_registrar_of_titles_1998.md`, `notes/progress.md`, `notes/research_queue.md` | Integrate retrieved Creese/VSC148 primary materials (S014,S016), update PDR/LP/evidence/leads |
| 2026-11-15 | update | primary_document_inventory.csv | Register S016 and update Creese/S014 primary retrieval details | opencode |
| 2026-11-15 | create | data/master_* registers, data/survivor_testimony_register.csv, data/allegation_corroboration_matrix.csv, data/requests/ | Establish master datasets and respectful allegation/testimony registers from existing verified workspace evidence |
| 2026-11-15 | create/update | data/requests/*, data/master_* (incl. allegation/testimony/corroboration/network), data/final_validation.json, reports/* (executive, timeline, criminal accountability, survivor testimony, children/identity, operation forest investigation, institutional integrity, professional network, legal accountability gap, unresolved questions, source quality, WHAT WE KNOW, final QA) | Produce master-directive deliverables from verified workspace evidence with gaps/limits preserved |
| 2026-11-15 | update | phase4_visual_intelligence_app/*, reports/survivor_testimony_report.md, notes/progress.md | Rebuilt dashboard to load master datasets and cover Phase 10 sections with evidence-traceable, non-guilt-implying views; added requested report alias |
| 2026-11-15 | update | legal_outcomes_register.md, reports/pass_3_legal_accountability.md, welfare_fraud_investigation.md, notes/progress.md, notes/research_queue.md | Sync narrative registers with S014/S016 primary retrievals; record continued web-search attempts (no new primary AU court/disciplinary/inquest records found) |
| 2026-11-15 | create/update | reports/continuation_status_2026-11-15.md, legal_outcomes_register.md | Fixed LP005/LP013 narrative sync and added continuation status with search outcomes and next lawful steps |
| 2026-11-15 | ingest | sources/originals/Kibby_v_Santiniketan_Park_Association_Inc_1998_VSC148_t0148.pdf; sources/extracted_text/S016_VSC148_pdf_extracted.*; source_registry.csv; primary_document_inventory.csv; sources/S016_kibby_v_registrar_of_titles_1998.md | Ingest user-provided PDF copy of [1998] VSC 148 (S016); identified duplicates/irrelevant downloads |
| 2026-11-15 | ingest | sources/originals/PROV_9BF05092-*_part00001-3.pdf; extracted placeholders; primary_document_inventory.csv | Ingested 3-part PROV digitised record (57pp, image-only) for archive 9BF05092; metadata not retrievable from JS-rendered page, relevance pending |

## 2026-11-15 - PROV 9BF05092 probate file integrated (S017, pending visual verification)
- **Ingested user-supplied texts:** copied Downloads files into `sources/extracted_text/PROV_9BF05092_Complete_Archive_Text.txt`, `PROV_9BF05092_RAW_OCR.txt`, `PROV_9BF05092_Research_Notes.txt`.
- **Provenance/source:** created `sources/S017_PROV_9BF05092_probate_Anne_Hamilton-Byrne.md`; added `S017` to `sources/source_registry.csv` (archive https://prov.vic.gov.au/archive/9BF05092-FB6C-11EC-82E6-BB1C24F89678; 3 scanned PDFs, 57 pp image-only; VPRS 17379 inferred/unconfirmed; court file notation 18130/2019 per supplied materials; record-level metadata/access unverified).
- **Inventory/registers:** updated `primary_document_inventory.csv` `DOC_PROV_9BF05092` to S017 with probate details (pending visual verification, user-supplied OCR). Updated `data/entities.csv` (E002 alias/death-recorded note + S017; E026 probate/LFAC context), `data/timeline_events.csv` (EV019 death recorded 2019-06-13, EV020 probate grant 2019-12-17 - both pending verification), `data/relationships.csv` (R026 E002-E026 testamentary/liability context), `data/claim_source_crossref.csv` (CL016-CL018), `data/primary_document_requests.csv` (PDR013 note).
- **Limitations:** OCR not independently verified against scans; inventory discrepancy noted in supplied materials; grant of copies (originals reported missing); testamentary/affidavit assertions are documentary context, not proof of allegations or asset control. Consignment/unit/item unverified.

## 2026-11-15 - S017 forensic document verification (image-based visual verification NOT POSSIBLE in-session)
- **Preservation:** originals unchanged (`sources/originals/PROV_9BF05092-*part00001-3.pdf`); prior OCR/notes copied to `sources/originals/preserved_S017_pre_verification/`. Extracted per-page scan images to `sources/extracted_text/S017_page_images/G01_P1_p01.jpg`–`G57_P3_p07.jpg` (57/57, 1 image/page, no text layer per pypdf).
- **Verification performed:** inventoried/mapped all 57 pages and OCR blocks (all present), identified duplicate/repeat candidates, compared supplied transcriptions/names/figures against OCR/notes (text-level), checked inventory arithmetic on transcribed figures, documented numbering/limitation-wording/custody as unverified. **No independent visual verification against scan images possible** (no image-vision/render tooling); claims not promoted.
- **Deliverables created:** `reports/S017_visual_verification_report.md`, `data/S017_page_verification_register.csv`, `data/S017_name_and_identity_register.csv`, `data/S017_estate_inventory_verified.csv`, `data/S017_document_discrepancies.csv`, `data/S017_original_document_chain_of_custody.md`.
- **Master registers:** not promoted/changed in verification status (CL016-CL018, EV019-EV020, R026, DOC_PROV_9BF05092 remain pending visual verification) per evidence standards.

## 2026-11-15 - Phase 5 baseline established
- Created Phase 5 pre-modification backup: `C:\Users\PlayNexus\investigations\lake-eildon-the-family_phase5_backup_2026-11-15`.
- Inspected workspace, read progress/queue/contradictions/reports/registers, generated baseline counts.
- Created `PHASE5_BASELINE_AUDIT.md` (structure, counts, claims/legal/gaps summary, unresolved warnings incl. S017 visual verification pending, C001-C008, access limits, prior phase status not assumed correct).
- Added `scripts/phase5_counts.py` for reproducible baseline counting.

## 2026-11-15 - Phase 5 deliverables generated (desk audit/reconstruction)
- **Backup:** `C:\Users\PlayNexus\investigations\lake-eildon-the-family_phase5_backup_2026-11-15` (pre-modification).
- **Baseline/integrity:** `PHASE5_BASELINE_AUDIT.md`, `PHASE5_SOURCE_INTEGRITY_AUDIT.md`, `data/phase5_source_integrity.csv`, `data/phase5_source_dependencies.json`.
- **Datasets (additive):** `data/phase5_criminal_proceedings.csv`, `phase5_legal_outcome_crossref.csv`, `phase5_survivor_testimony_index.csv`, `phase5_institutional_interactions.csv`, `phase5_institutional_decision_timeline.csv`, `phase5_property_records.csv`, `phase5_financial_relationships.csv`, `phase5_estate_analysis.csv`, `phase5_network_claims.csv`, `phase5_archival_search_log.csv`, `phase5_reconciled_timeline.json`, `phase5_entity_reconciliation.csv`, `phase5_relationship_reconciliation.csv`, `phase5_network_graph.json`, `phase5_research_gap_rankings.csv`.
- **Reports:** `PHASE5_CRIMINAL_ACCOUNTABILITY_RECONSTRUCTION.md`, `PHASE5_SURVIVOR_EVIDENCE_ANALYSIS.md`, `PHASE5_INSTITUTIONAL_ACCOUNTABILITY.md`, `PHASE5_FINANCIAL_AND_PROPERTY_RECONSTRUCTION.md`, `PHASE5_NETWORK_CONNECTIONS_AUDIT.md`, `PHASE5_OPERATION_FOREST_RECONSTRUCTION.md`, `PHASE5_ARCHIVAL_DISCOVERY_REPORT.md`, `PHASE5_MASTER_HISTORICAL_CHRONOLOGY.md`, `PHASE5_PRIORITY_RESEARCH_GAPS.md`, `PHASE5_QA_REPORT.md` (root and reports/).
- **Journalist package:** `journalist_package/` (EXECUTIVE_BRIEFING, EVIDENCE_INDEX, MASTER_CHRONOLOGY, LEGAL_ACCOUNTABILITY_SUMMARY, UNRESOLVED_QUESTIONS, SOURCE_LIMITATIONS, PRIVACY_AND_SOURCE_HANDLING).
- **QA:** `scripts/phase5_qa.py` (14 checks: 14 passed, 0 failed, 6 warnings). No new primary records obtained; S017 visual verification remains pending.
- **Dashboard:** extended `phase4_visual_intelligence_app/` with Phase 5 tab and copied Phase 5 datasets.

## 2026-11-15 - Phase 5 completion report finalized
- Created `PHASE5_COMPLETION_REPORT.md` (root and `reports/`) answering required completion questions, Phase 4 comparison, material improvements, unresolved warnings (6), and deliverables index.
- Corrected `PHASE5_BASELINE_AUDIT.md` content (root) and refined `scripts/phase5_qa.py` to avoid misclassifying explicit "reported_unverified_primary" statuses as conflicts (QA: 14 passed, 0 failed, 6 warnings).
- Phase 5 workstreams completed as desk audit/reconstruction; no new external primary records retrieved; S017 visual verification and key PDRs remain outstanding.

## 2026-11-16 04:03 - Continued lead-following web search/fetch session
- **Searches:** targeted web queries for PDR001 (1994 County Court sentencing/case no.), PDR004 (Whitaker/MacLellan/Travellyn/Buchanan welfare-fraud convictions), PDR005 (Kibby perjury/solicitor discipline), PDR009/PDR010 (Crawford/Cook-Hamilton/Chan outcomes), PDR006/PDR011 (Operation Forest raid/warrants/PROV).
- **Fetched/reviewed:** Bound by Fear summary (secondary, cites known S009/S014), Cult Education reprints: Age/Crawford claim 17 Jul 2004 (allegations filed, defence not filed at time), Herald Sun/Campbell 16 Aug 2009 reported settlements (Cook-Hamilton, Crawford ~\ each reported; Chan property claim reported), Lex de Man interview 16 Aug 2009 (Operation Forest/Kibby cooperation context). Justia 831 F.Supp blocked (403).
- **Outcome:** no new primary records retrieved/ingested. Reported civil-outcome details corroborated only at secondary-report level (remain unverified, PDR009/PDR010/LP006-LP008). Appended data/phase5_archival_search_log.csv.
- **Blocked/next:** S017 visual verification requires human/vision review of \sources/extracted_text/S017_page_images/G01-G57.jpg\; primary AU court, VLSB+C/disciplinary, Coroners, PROV operational, and restricted records require lawful registry/archive/FOI pathways per \data/requests/*\.
