# Agent 16 ? Technical QA and Application Specialist (Phase 8, Wave 3 prep)

**Scope inspected (read-only):** `phase4_visual_intelligence_app/` (`index.html`, `app.js`, `styles.css`, copied CSV/JSON/MD data), `scripts/*.py` (incl. `phase5_qa.py`), and master registers under `data/` for comparison. No application or master register files modified.

## 1. App structure & data loading
- **Type:** static client-side dashboard (no build, no package install). Entry: `index.html` loads `styles.css` and `app.js`; instructions say run `python -m http.server 8000` in app folder.
- **UI/modules (tabs):** Investigation statistics, Master timeline, Criminal accountability register, Person & organisation explorer, Survivor testimony index, Allegation-to-evidence matrix, Police investigation timeline, Institutional network graph, Legal proceedings explorer, Geographic map, Source provenance explorer, Contradiction & uncertainty tracker, Outstanding records & research queue, Phase 5 audit & gaps.
- **Data loading (`app.js` `load()`):** fetches local same-folder files via `fetch(f)`; CSV parsed by custom `parseCSV`, JSON via `JSON.parse`, MD as text. Builds indexes for entities/sources/evidence/relationships. Fails closed with on-screen error if served without HTTP.
- **Files loaded (22):** `master_entity_register.csv`, `master_relationship_register.csv`, `master_criminal_proceedings.csv`, `master_evidence_register.csv`, `master_timeline.json`, `master_research_queue.json`, `master_claim_source_crossref.csv`, `master_allegation_register.csv`, `survivor_testimony_register.csv`, `allegation_corroboration_matrix.csv`, `institutional_network.json`, `final_validation.json`, `primary_document_requests.csv`, `evidence_gaps.csv`, `lead_discovery_queue.json`, `source_registry.csv`, `contradictions.md`, `WHAT_WE_KNOW_WHAT_WAS_PROSECUTED_WHAT_REMAINS_UNANSWERED.md`, `geographic_explorer.json`, `legal_accountability_explorer.json`, `timeline_explorer.json`, `entity_relationship_explorer.json`, `evidence_provenance_explorer.json` ? **all present**.
- **Phase 5 tab:** renders static descriptive list/note only; Phase 5 CSV/JSON datasets in folder are not wired into `load()` (by design/partial).
- **Evidence UX:** detail pane shows raw JSON, clickable source tags resolve against `source_registry`/`evidence` indexes; README states evidence-led labels and no-guilt inference intent.

## 2. Validation / tests executed (safe, read-only)
| Check | Result | Notes |
|---|---|---|
| `python -m json.tool` on 9 key app JSON files | **PASS** | All valid JSON. |
| CSV parse of all `phase4_visual_intelligence_app/*.csv` (35 files) | **PASS** | Headers/rows parsed; no errors. |
| App internal ref integrity (source IDs in timeline/claims/criminal; entity endpoints in relationships) | **PASS** | 0 missing refs in loaded datasets. |
| `python scripts/phase5_qa.py` | **PASS (exit 0)** | 14 executed, 14 passed, 0 failed, 6 warnings. Output captured in `phase5_qa_output.txt`. |
| App vs `data/` hash comparison (key common files) | **WARN** | Most match; `legal_proceedings.csv` differs; `primary_document_inventory.csv` exists in app only (not in `data/`). |

**phase5_qa.py summary:** passed checks include duplicate IDs, claims/timeline source refs, relationship endpoints, timeline date validity, required source fields, S017 pending-visual-verification marking, legal verification flag consistency, financial-relationship evidence noted, required Phase 5 deliverables present. **Warnings:** S017 visual verification not performed; AU primary records (PDR001/004/005/006/007/008/011 etc.) not obtained; S009 secondary mirror; prior orphan-entity heuristic warnings; C001?C008 open/partial; no pre-existing automated test suite beyond this script.

## 3. Data integrity, provenance alignment & mismatches
- **App?master alignment (good):** core master registers/timeline/queue/claims/allegations/testimony/sources/network mostly byte-identical to `data/` copies checked.
- **Mismatch ? `legal_proceedings.csv` (stale app copy):** 13 rows same IDs/order but **LP005 differs in 10 fields**. `data/` reflects verified primary court documents (e.g. `verification_status`: `verified_primary_court_documents_retrieved_extracted`, `evidence_classification` primary court judgment/notices, `source_ids` `S014`, enriched outcome/claims/plea/supporting refs to [2022] VSC 153). App retains older `partially_extracted_court_materials` values and `S014;S005`. This is a provenance/verification-status drift visible to users.
- **`primary_document_inventory.csv`:** present in app folder but no counterpart in `data/` (app-only artifact vs master layout) ? potential sync/ownership ambiguity.
- **Source registry/claim crossref:** `source_registry.csv` and `master_claim_source_crossref.csv` match `data/` (hash-equal in sample). App claim refs resolve against loaded `source_registry`.
- **Timeline/entity/source provenance:** master timeline, entities, relationships, evidence register copies match; internal source/entity references in app-loaded sets consistent.

## 4. Broken refs / issues observed
- **No missing file refs** for any path in `app.js` load map.
- **No parse errors** in app JSON/CSV assets.
- **No unresolved source/entity references** detected within app-loaded datasets.
- **Stale data risk:** app ships static snapshots; drift already present (`legal_proceedings.csv` LP005). Without sync process, verification statuses/provenance can diverge from master.
- **Phase 5 data not integrated:** many `phase5_*` datasets exist in app folder but are unused by runtime except descriptive tab text ? users may assume integration where there is none.
- **Potential UX/robustness (from inspection):** custom CSV parser and `fetch`-only loading (requires HTTP server, as noted); detail view dumps raw JSON (faithful but dense); `classifyEntity` heuristics derive visual categories from text/rules which can be sensitive to wording drift; `phase5View` checks `S.d['p5_...']` keys never populated (always shows not-loaded/see reports note) ? minor logic mismatch vs intent.

## 5. Proposed safe improvements (no implementation performed)
1. **Data sync mechanism:** generate/copy app data from `data/` + required reports via a scripted, deterministic sync step (or read from a single canonical export manifest) and record sync timestamp/hash in `final_validation.json` or a `data_manifest.json`.
2. **Reconcile drift now:** update app `legal_proceedings.csv` (at least LP005) from `data/` and clarify placement/source-of-truth for `primary_document_inventory.csv`.
3. **Provenance/version banner:** display dataset build date/source commit or manifest hash in header to prevent stale-snapshot confusion.
4. **Wire or clearly separate Phase 5 datasets:** either load selected `phase5_*` artifacts into views or mark them explicitly as ?archived copies, not rendered? to avoid misinterpretation.
5. **Add lightweight automated checks:** extend `scripts/phase5_qa.py` (or sibling) to validate app load-map file existence, JSON/CSV parse, and hash parity against `data/` for canonical files; keep read-only.
6. **Accessibility/usability:** add table sorting/filter persistence indicators, column explanations for verification/evidence fields, and clearer distinction between ?reported/unverified? vs ?verified primary? in list badges (LP005 case highlights importance).
7. **Encoding/robustness:** retain UTF-8 handling; consider BOM-safe parsing consistently (already mostly fine) and graceful per-file load warnings instead of single failure mode where feasible.

## 6. Risks
- **Provenance misstatement risk:** stale app records (e.g. LP005) can understate verification level or show outdated source linkage compared to master.
- **User misinterpretation:** heuristic category labels and dense evidence fields require careful reading; drift/incomplete Phase 5 integration can confuse ?available in folder? vs ?surfaced in UI?.
- **Data governance:** duplicated datasets across `data/`, app, and reports increase divergence likelihood; no enforced single source of truth visible.
- **Known substantive gaps (from QA):** pending S017 visual verification, missing AU primary records, open contradictions ? correctly flagged but must remain prominent.

## Artifacts produced by this agent
- `reports/phase8/agents/agent_16/REPORT.md` (this report)
- `reports/phase8/agents/agent_16/test_results.csv`
- `reports/phase8/agents/agent_16/phase5_qa_output.txt` (captured QA run output)
