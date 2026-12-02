# PHASE 5 BASELINE AUDIT
**Project:** The Family — Lake Eildon Historical Investigation  
**Workspace:** C:\Users\PlayNexus\investigations\lake-eildon-the-family  
**Audit date:** 2026-11-15  
**Auditor:** automated baseline pass (opencode)  
**Pre-modification backup:** C:\Users\PlayNexus\investigations\lake-eildon-the-family_phase5_backup_2026-11-15 (created before Phase 5 dataset modifications; preserves pre-Phase 5 state)

## 1. Existing project structure (top-level)
- data/ — core and master registers, validation outputs, queues, S017 verification registers, request templates (data/requests/).
- sources/ — source_registry.csv, source notes (S001–S017), originals/ (PDFs/RTF/scans incl. S014/S016/S017), extracted_text/ (PDF extracts, S017 OCR/notes/images), preserved_S017_pre_verification/.
- 
eports/ — Phase 3/4 and thematic reports, validation/QA/status reports, S017 visual verification report.
- dossiers/individuals/, dossiers/institutions/ — entity/institution dossiers.
- 
otes/ — progress.md, 
esearch_queue.md, contradictions.md, accountability notes.
- logs/ — ull_investigation_change_log.md.
- scripts/ — extraction/fetch/validation helper scripts.
- phase4_visual_intelligence_app/ — static dashboard wired to copied master/core datasets (to be extended, not replaced).
- primary_document_inventory.csv (root) — primary document inventory (31 records).

## 2. Baseline counts (from existing registers; not re-adjudicated)
| Register / dataset | Count |
|---|---:|
| Sources (sources/source_registry.csv) | 17 |
| Primary document inventory (primary_document_inventory.csv) | 31 |
| Entities (data/entities.csv) | 26 |
| Master entities (data/master_entity_register.csv) | 26 |
| Relationships (data/relationships.csv) | 26 |
| Master relationships (data/master_relationship_register.csv) | 26 |
| Timeline events (data/timeline_events.csv) | 20 |
| Master timeline events (data/master_timeline.json) | 20 |
| Claims (data/claim_source_crossref.csv) | 18 |
| Master claims (data/master_claim_source_crossref.csv) | 18 |
| Legal proceedings (data/legal_proceedings.csv) | 13 |
| Master criminal/proceedings register (data/master_criminal_proceedings.csv) | 13 |
| Prosecution gaps (data/prosecution_gaps.csv) | 9 |
| Institutional actions (data/institutional_actions.csv) | 7 |
| Evidence gaps (data/evidence_gaps.csv) | 10 |
| Primary document requests / PDRs (data/primary_document_requests.csv) | 14 |
| Lead discovery queue (data/lead_discovery_queue.csv/json) | 44 |
| Research gap ranking (data/research_gap_ranking.csv) | 14 |
| Survivor testimony records (data/survivor_testimony_register.csv) | 4 |
| Allegations (data/master_allegation_register.csv) | 5 |
| Allegation corroboration matrix (data/allegation_corroboration_matrix.csv) | 5 |
| Master evidence register (data/master_evidence_register.csv) | 46 |
| Entity verification audit (Phase 4) (data/entity_verification_audit_phase4.csv) | 26 |
| Contradictions logged (
otes/contradictions.md, C001–C008) | 8 |
| Reports (
eports/*.md, pre-Phase 5 snapshot) | 35 |
| Dossiers (dossiers/**/*.md) | 18 |
| Source notes (sources/*.md) | 13 |

## 3. Existing claims, legal proceedings, and research gaps (summary)
- **Claims (18):** CL001–CL018 cover group history/names, extradition/charges basis (S009), reported AU outcomes and member welfare-fraud/Kibby matters (largely reported/unverified), Creese settlement terms (CL014, retrieved primary court docs), Kibby v Santiniketan property judgment (CL015), and S017 probate-derived claims **CL016–CL018 pending visual verification of scans**.
- **Legal proceedings (13):** LP001–LP013 include US extradition (text captured, official copy preferred), AU Hamilton-Byrne 1993–94 matters **reported/unverified by primary AU records**, Creese civil settlement **verified by retrieved primary court documents/notices (no admission of liability; no merits adjudication)**, Kibby perjury matter **testified/reported, outcome unknown**, and member welfare-fraud matters **reported**. S016 ([1998] VSC 148) is civil property/vesting only (not perjury/discipline outcome).
- **Research gaps / unresolved records:** EG001–EG010 and PDR001–PDR014 remain central. Highest-priority unresolved: PDR001 (AU 1993–94 criminal records), PDR004 (welfare-fraud court records), PDR005 (Kibby perjury disposition/discipline), PDR006/PDR011 (Operation Forest/raid/removal records), PDR007/PDR008 (Newhaven/inquest/medical regulatory), PDR002 official copy, PDR009/PDR010/PDR012–PDR014.

## 4. Existing unresolved verification warnings and known issues
- **Automated validation (last recorded):** Phase 4 — **0 errors, 3 warnings** (orphan-entity heuristics; retained). Phase 3 — 23 warnings audited in 
eports/phase_4_warning_audit.csv (format/data fixes logged; substantive uncertainties preserved). Overall status **pass_with_gaps** (
eports/final_quality_assurance.md, data/final_validation.json).
- **S017 forensic verification:** visual/scan comparison **NOT POSSIBLE** in-session. 57/57 pages inventoried/mapped in data/S017_page_verification_register.csv; duplicates/discrepancies/custody documented; no items VISUALLY VERIFIED/OCR VERIFIED against scans. CL016–CL018, EV019–EV020, R026, DOC_PROV_9BF05092 remain **pending visual verification** (not promoted).
- **Contradictions/uncertainties:** C001–C008 open/partially addressed (raid date/site, organisational equivalence, 1994 AU outcome detail, Santiniketan Lodge citation completeness, Operation Forest scope, Newhaven/professional allegations, civil outcomes).
- **Access/retrieval limits:** AustLII/registry/catalogue/PROV/Coroners/VLSB+C/Operation Forest records not retrievable as primaries in-session (403/JS/paywall/restricted); targeted searches yielded secondary-only results for key AU outcomes. PROV ACA29A0F-1127-11F1-8856-01FFF508396A metadata/file not provided.
- **Data consistency notes:** core/master registers mostly synced for recent additions; legacy schema/field-name variations exist. Full Phase 5 reconciliation required without changing existing IDs.

## 5. Previous phase completion status (as recorded; not assumed correct)
- Phases 0–4 / Pass 3 / continuation documented as completed for audit, preservation, partial primary recovery (S014, S016), master datasets/reports, dashboard rebuild, lead queue — with explicit gaps. S017 ingested and forensically mapped (pending visual verification). **No previous phase assumed correct; Phase 5 will re-audit.**

## 6. Phase 5 baseline decisions
- Preserve all originals, IDs, and existing records; no silent edits/deletions. Backup in place.
- Create Phase 5 deliverables as additive outputs (PHASE5_*, 
eports/PHASE5_*, data/phase5_*, journalist_package/); update existing datasets only where necessary with logging.
- Treat S017-derived CL016–CL018/EV019–EV020/R026 as unverified pending visual scan confirmation.
- Proceed workstream-by-workstream with search logs, explicit limitations, and evidence classifications.
