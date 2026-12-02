# Phase 8 - Agent 15: Data and Entity Graph Specialist Report

**Date:** 2026-11-16  
**Scope:** Consistency review of Wave 1 outputs (`reports/phase8/agents/agent_02/`-`agent_13/`) against existing registers: `data/entities.csv`, `data/relationships.csv`, `data/master_timeline.json`, `data/timeline_events.csv`, `data/master_claim_source_crossref.csv`, `data/legal_proceedings.csv`, `data/primary_document_requests.csv`, `sources/source_registry.csv`.  
**Outputs (this folder only):** `REPORT.md`, `candidate_new_entities.csv`, `candidate_new_relationships.csv`, `candidate_new_timeline_events.csv`. No master/shared registers modified.

## 1. Overall consistency assessment
- **Wave 1 alignment:** Agent findings are largely consistent with current registers and prior contradiction/provenance posture. Key unresolved items remain unresolved (PDR001, PDR004, PDR005, PDR006/PDR011, S017 visual verification). No Wave 1 report produced recovered primary AU criminal/operational/disciplinary records sufficient to upgrade reported outcomes.
- **Source/provenance:** `sources/source_registry.csv` now includes S018-S024 used by Wave 1 (secondary reproductions, procedural guidance, Bound by Fear compilation). Wave 1 correctly treats these as secondary/procedural context, not independent primary corroboration. S017 remains `retrieved_scans_user_ocr_metadata_partially_unverified`; all S017-derived claims in Wave 1 are appropriately flagged pending visual verification.
- **Claim cross-references:** `data/master_claim_source_crossref.csv` (CL016-CL018, etc.) and `data/legal_proceedings.csv` (LP003/LP004/LP009-LP013) remain consistent with agent conclusions: reported outcomes pending primary records; S017 probate/copy claims pending visual verification.
- **Timeline:** `data/timeline_events.csv` / `master_timeline.json` entries (notably EV005, EV007-EV011, EV015, EV019-EV020) remain directionally consistent with agent chronologies; unresolved contradictions C001, C002, C004, C006 persist and were not resolved by Wave 1.

## 2. Duplicate entities / merge-risk review
| Subject | Register/context | Risk | Assessment |
|---|---|---|---|
| Welfare-fraud associates (E016 Elizabeth Whitaker, E017 Margot MacLellan, E018 Joy Travellyn, E019 Helen Buchanan) | `entities.csv`, LP009-LP012 | **High if conflated** (name variants/common surnames; "Travellyn Buchanan" query) | **No merge.** Agent 04 found no primary records and no evidence establishing "Travellyn Buchanan" as E018 or E019; variants (MacLellan/McLellan, Travellyn/Travelyn) require case-number/court/date corroboration before attribution. E018 must remain distinct from E012 (Joy, Ben Shenton's mother). |
| Peter Kibby (E014) | `entities.csv`, LP013, R012/R025, S016 | **Moderate same-name ambiguity** | **No merge/change.** Agent 03 confirms S016 civil judgment is a separate matter and does not establish criminal/disciplinary outcome; external hits require corroboration (solicitor/Operation Forest/Camperdown/Santiniketan context, era). R025 correctly scoped to civil property dispute. |
| Anne Hamilton-Byrne (E002) aliases | `entities.csv` (Evelyn Grace Victoria Edwards; Fiona McDonald per S017 pending visual) | Low-moderate | **No new merge.** Alias "Fiona McDonald" already recorded as pending visual verification; Wave 1 (agent 06/07/12) does not provide visual confirmation to upgrade. Do not add further aliases without scan-verified evidence. |
| Santiniketan entities/names (E009, "Santiniketan Lodge", "White Lodge"/property names) | `entities.csv`, R007/R025, agent 07/08 | Moderate conceptual conflation risk | **No merge.** Agent 08 distinguishes Santiniketan Lodge/White Lodge/The Hall (venue/property names) from fraternal Freemasonry; R007 ambiguity remains appropriate. Do not conflate property/venue naming with organisational identity or Masonic affiliation. |
| LFAC (E026) and proposed LFAC trusts (UK/USA) | `entities.csv`, R023/R024/R026, agent 07/12 | Moderate scope creep | **No merge.** Proposed UK/USA trusts appear as testamentary references in S017 copies (pending visual) and are not the same as E026 (Life For All Creatures Ltd). Keep separate; any trust entities require verified constitutive/registry evidence. |

**Incorrectly merged identities found in registers:** none identified. **Caution maintained:** association/proximity/name similarity must not be treated as identity.

## 3. Potential new entities, relationships, timeline events (implied by Wave 1)
Wave 1 implies several persons/places/entities in S017 probate materials and secondary journalism leads (e.g. executors Roger Leonard Butcher and Geoffrey John Benjamin Dawes; Keith Macdonald/Corelaw, Crowborough; other names in affidavits/inventory; newspaper titles/authors as leads). However:
- **S017-derived persons/organisations/contacts:** directly implied by supplied probate texts but **not visually/semantically verified against scans** (Agent 06). Adding as master entities now would risk unverified identity/role attribution.
- **Journalistic lead items (Agent 02/13):** contemporaneous article leads (e.g. *The Age* 17 Aug 1987, 23/27 Sep 1994; [1995] 1 VR 129 summary) are acquisition leads, not evidenced entities/events suitable for register insertion without retrieval.
- **Candidate additions recorded conservatively** in accompanying CSVs are limited to S017-implied items with explicit `verification_status=pending_visual_verification` or `needs_verification` and are **not approved for master-register upgrade**.

## 4. Timeline consistency and contradictions
- **Consistent with registers:** 1987 raid/intervention context (EV005, IA001) remains reported/disputed; Operation Forest investigation framing (EV007, IA002) reported; extradition (EV008-EV009, LP001/LP002, S009) partially documented via captured opinion text; AU 1993-94 outcomes (EV010-EV011, LP003/LP004) remain reported-unverified-primary (Agent 02); Creese settlement approval (EV015, LP005, S014) remains primary-documented as to settlement terms/approval without merits findings (Agent 05/11/12 context); death/probate copies (EV019-EV020) remain pending visual verification (Agent 06).
- **Unresolved contradictions (unchanged):** **C001** raid date precision/details, **C002** raid/site naming (Kai Lama/Uptop/Lake Eildon), **C004** 1993-94 AU charge/plea/date/court wording (Agent 02 reinforces), **C006** Operation Forest start/scope/mandate (Agent 05). No Wave 1 evidence supports resolving or silently normalising these.
- **No new timeline contradictions introduced by registers observed**, but Agent 13 highlights judicial signpost `[1995] 1 VR 129` as a lead relevant to PDR001 chronology-context (not an ingested primary record).

## 5. Claim-source / provenance gaps
- **Critical gaps unchanged:** exact AU case numbers/statutes/pleas/sentencing/discontinuance for LP003/LP004 (PDR001); welfare-fraud primary outcomes for E016-E019 (PDR004); Kibby arrest/charge/disposition and solicitor discipline/registration (PDR005); Operation Forest warrants/logs/inventories/statements/removal orders (PDR006/PDR011); US extradition official copy (PDR002); S017 full visual/page-semantic verification and record-level PROV metadata.
- **S017-specific:** grant limitation wording, originals-to-England/Corelaw custody assertions, inventory figures/entities (incl. Royal Freemasons Ltd RAD/Centennial Lodge naming as facility/provider context only), and property/name mentions (e.g. White Lodge/The Hall) are **provenance-present but unverified**.
- **Repetition vs corroboration:** Agent 02/13 correctly note repeated secondary reporting of "$5,000 fine/26 Sep 1994" and welfare-fraud amounts does not constitute independent primary corroboration.
- **Masonic/connection claims:** Agent 07/08 found no positive documentary evidence of Masonic membership/organisational relationship; name collisions/facility/property references must not be upgraded to relationship claims.

## 6. Research gap ranking implications
- **Remain highest priority:** PDR001 (AU 1993-94 primary criminal records), PDR006/PDR011 (Operation Forest operational/removal records), PDR004/PDR005 primary outcomes, and S017 authoritative visual verification/court-PROV confirmation, as these gate resolution of C001/C002/C004/C006 and multiple `reported_unverified` statuses.
- **Elevated acquisition value (from Wave 1):** retrieve `[1995] 1 VR 129` full text (Agent 13) as a judicial lead for PDR001; recover cited contemporaneous *Age* items (23/27 Sep 1994, 17 Aug 1987) via Trove/library originals; targeted PROV/court/VCAT/VLSB+ enquiries per agent matrices.
- **Do not downgrade gaps** based on repeated secondary narratives or absence of accessible records (absence != proof of no record/outcome).

## 7. Validated candidate additions (evidence-referenced)
**None approved for master-register insertion.** No Wave 1 output provides newly recovered, visually/officially verified primary evidence sufficient to add/merge entities or to add relationships/events as established facts under project standards. Candidate rows in CSVs are **proposed only** (all pending visual verification or needs verification) for coordinator/human review.

## 8. Rejected / needs-verification items
| Item | Disposition | Reason | Evidence/classification |
|---|---|---|---|
| "Travellyn Buchanan" as same person as E018 or E019 | **Rejected merge; needs verification as any identity** | No corroborating identifiers/records linking names | Agent 04 search/review: reported query unresolved; `reported_unverified` context only |
| Any Masonic membership/organisational relationship for AHB/The Family/associates inferred from "Royal Freemasons"/"lodge"/property names | **Rejected** | Name-collision/facility/property/ideological naming only; no positive documentary support | Agent 08/07; S017 pending visual: `disproven/not supported on available evidence` for specific inference |
| Upgrade of LP003/LP004, LP009-LP012, LP013 outcomes to verified/established | **Rejected** | No primary AU court/disciplinary records recovered | Agent 02/03/04/13: `reported_unverified_primary` |
| Treating S017 testamentary/custody/property assertions as established facts | **Needs visual/primary verification** | Scan semantic verification not performed; originals/copy-probate assertions unresolved | Agent 06/07/12: `directly documented in copies (pending visual verification)` / affidavit assertions |
| Proposed LFAC UK/USA trusts as operational/controlled entities equivalent to E026 | **Needs verification; not mergeable** | Testamentary references only pending verification; no constitutive/registry proof | Agent 07/12: `reported/documented-in-copies pending verification` |
| S017-named persons (executors, Corelaw contact, affidavit/receipt names) as master entities now | **Needs verification** | Roles/names pending scan confirmation and relevance scoping | Agent 06/12: candidates only, `pending_visual_verification` |
| Newspaper/judicial leads (Age 23/27 Sep 1994, [1995] 1 VR 129, etc.) as timeline/provenance facts | **Needs verification/retrieval** | Not retrieved as primary/full records in-session | Agent 02/13: `reported_secondary` / lead |

## 9. Data quality notes
- **Strengths:** Registers maintain cautious status language (reported/testimony/pending verification); Wave 1 agents consistently separated testimony, reporting, civil findings, and absence-of-evidence. S014/S016 primary civil materials remain appropriately bounded (no merits findings/admissions where stated).
- **Weaknesses/risks:** (1) S017 is high-value but entirely pending visual verification - downstream extraction risks OCR/interpretation error. (2) Source registry mixes statuses; consumers must not treat secondary reproductions (CEI, compilations) as primary. (3) Multiple entities/claims lack stable identifiers in external systems (case numbers, PROV VPRS items) limiting de-duplication/corroboration. (4) `master_timeline.json` and `timeline_events.csv` should be checked for field-level parity if/when candidates are later accepted (not modified here).
- **Graph hygiene:** Keep relationship/event `status_basis` and classifications explicit; prefer `needs_verification`/`reported_unverified` over inferred upgrades. Do not create edges from name collisions or facility/payee mentions.

## 10. Recommended coordinator actions
1. Prioritise primary retrieval/visual verification (PDR001/004/005/006/011; S017 scans) before any candidate promotion.
2. If S017 visually verified, re-assess candidate entities/relationships/events (executors, Corelaw/2012 dispatch, LFAC trust/property text, inventory lines) with page-cited evidence.
3. Obtain full `[1995] 1 VR 129` and contemporaneous *Age* originals to strengthen (not replace) provenance for PDR001/C004 tracing.
4. Maintain identity controls for E014/E016-E019 in all future acquisition requests (require corroborating identifiers).
