# Phase 2 independent audit

**Audit date:** 2026-12-02  
**Scope:** Existing Phase 2 targeted-recovery artifacts and the local source registers cited by them.  
**Audit mode:** Read-only review. No database, queue, manifest, corpus, sidecar, source document, or protected input was changed.

## 1. Executive result

**Result: BLOCKED for documentary acquisition and discovery resumption.**

The Phase 2 package is useful as a bounded metadata and research-planning set, but it is not an evidentiary clearance. The strongest results establish record identities, catalogue routes, institutional distinctions, legal-record citations, and research dependencies. They do not establish the contents of unexamined files, ownership, misconduct, institutional control, or every person/entity relationship asserted in secondary material.

The following state remains mandatory:

| Flag | Value |
|---|---:|
| `resume_authorized` | `false` |
| `deletion_authorized` | `false` |
| `mass_acquisition_authorized` | `false` |
| `pilot_executed` | `false` |

## 2. Materials and coverage

| Area | Audited result |
|---|---|
| Target registries | 60 rows across archival, court/police, institution, property/entity, person/relationship and academic domains |
| Positive controls | 4 controls; 2 independently examined target positives; 1 synthetic gate-path control; 1 metadata-only contextual lead |
| Negative controls | 4 controls; only the Crossref-backed generic-name control is independently traceable as presented |
| Mocked v7 validation | 8 controls; `all_pass=true`; 2 directly relevant, 2 investigative leads, 2 irrelevant, 2 unresolved relevance |
| Fetch activity | 0 document fetches; no rejected control was fetched |
| Academic access | 2020 Cusack and 2026 Watts/Clark/Munday full texts remain `FULL_TEXT_UNAVAILABLE` |
| Missing sidecars | 75 remain unavailable/quarantined; no reconstruction or reacquisition occurred |
| Protected inputs | Existing Phase 2 report records no live discovery/relevance database change and no deletion |

Primary Phase 2 references:

- `D:\INVESTIGATION_MASTER\CASE35_DOCHUNTER_DISCOVERY\08_PHASE2_TARGETED_RECOVERY\00_CONTROL\phase2_scope_and_protected_inputs_20261202.json`
- `D:\INVESTIGATION_MASTER\CASE35_DOCHUNTER_DISCOVERY\08_PHASE2_TARGETED_RECOVERY\00_CONTROL\phase2_provenance_register_20261202.csv`
- `D:\INVESTIGATION_MASTER\CASE35_DOCHUNTER_DISCOVERY\08_PHASE2_TARGETED_RECOVERY\04_INTEGRITY\phase2_integrity_report_20261202.json`

## 3. Audit findings

### A. What is adequately supported

1. **Record identity:** The PROV catalogue identities for VPRS 17369/P0001 items 2990, 6616, 8037 and 6676, and VPRS 267/P0002/194845, are supported at catalogue level.
2. **Institutional separation:** Newhaven Private Hospital in Kew/East Kew and St Paul's Training School/Home in Newhaven, Phillip Island are separate search entities. Shared wording is a collision risk, not a relationship finding.
3. **Legal-record identity:** The existence/citation of the listed Victorian and US proceedings is useful, subject to the limits stated in the court register.
4. **Research leads:** VPRS 17369, VPRS 267, VPRS 18069, F12/0316, the reported Newhaven inquest, Operation Forest, property/address records and the Whitaker identity question are rational documentary leads.
5. **Preservation boundary:** The Phase 2 workspace was kept separate from the live discovery/relevance system, and the existing report records zero document fetches.

### B. Material qualification required

#### 1. Catalogue metadata is not file content

`P2-ARCH-001` through `P2-ARCH-005` establish catalogue identity and a research scope, not the contents of the physical records. In particular:

- VPRS 17369/P0001/2990 does not yet prove proprietorship, ownership, control or transfer outcome.
- VPRS 17369/P0001/6616 does not yet prove that a named person held a particular role or that two people with similar names are the same person.
- VPRS 17369/P0001/8037 does not yet resolve 85 versus 86 Normanby Road.
- VPRS 267/P0002/194845 establishes a defendant name in catalogue metadata, not liability, operation or outcome.

#### 2. OCR and page-register material is provisional

`P2-ARCH-007` and `P2-ARCH-008` contain OCR/page-register observations whose identifiers and dates require visual verification. The existence of the local register can be treated as a fact; transcribed names, dates, file numbers and contents must remain `REPORTED` or `UNRESOLVED` until the preserved pages are visually checked.

#### 3. Court and legal records have bounded meanings

- `P2-COURT-001` supports citation and truncated-view metadata, not complete reasons or outcome.
- `P2-COURT-002` supports settlement procedure and the no-admission boundary, not proof of pleaded abuse.
- `P2-COURT-003` supports the preserved property judgment and title context, not a separate criminal or professional outcome for Peter Kibby.
- `P2-COURT-004` supports the reported extradition proceeding and its procedural account, not an Australian merits judgment or the detailed contents of the underlying exhibit package.
- `P2-COURT-005` through `P2-COURT-008` remain reported or lead-level pending primary police, child-welfare, coronial or court records.
- `P2-COURT-009` is a scope-specific negative from examined excerpts; it does not establish that every unexamined CCI/CTJH/VPOL/EXH/Searson record is unrelated.

#### 4. Secondary scholarship remains secondary

The 2020 Cusack and 2026 Watts/Clark/Munday articles have recoverable bibliographic/abstract metadata, but their full texts remain unavailable. The 2017 thesis and 2025 article/excerpts can generate source leads; they do not authenticate every archival citation or historical proposition they report.

#### 5. Target-registry field semantics are unsafe

In `phase2_target_registry_20261202.csv`, the field named `identity_status` projects acquisition/content-status values for archival, court/police and academic rows. `NOT_ACQUIRED`, `NO PRIMARY RECORD`, `FULL_TEXT_UNAVAILABLE`, `OCR-ONLY` and similar values do not resolve person, site, record or institutional identity. The current file should not be used as an identity finding. A future revision should separate:

- `record_identity_status`
- `site_or_entity_identity_status`
- `contents_status`
- `access_status`
- `full_text_status`

This is a schema qualification only; the existing registry was not rewritten.

## 4. Control and provenance audit

| Control | Independent-audit result |
|---|---|
| `P2-POS-001` | Valid independently examined target-positive control as presented; it supports classifier routing, not every historical proposition in the source |
| `P2-POS-002` | Valid legal target-positive metadata control; truncated/metadata scope remains applicable |
| `P2-POS-003` | Correctly labelled synthetic, but it is not a documentary positive and its apparent archive URLs must not be treated as acquired records |
| `P2-POS-004` | Material defect: the control title/snippet says Newhaven, while the cited 2026 source is about Dr Howard Whitaker and LSD-assisted therapy at Mayday Hills Psychiatric Hospital, Beechworth. It cannot support a Newhaven connection |
| `P2-NEG-001` | Independently traceable generic-name negative based on a DOI/Crossref record |
| `P2-NEG-002` | `example.edu` is a reserved placeholder domain; no underlying Corpus Christi report is identified or examined |
| `P2-NEG-003` | The CTJH identifier may represent a local excerpt, but the control lacks the local path/hash/excerpt record needed to establish independent documentary provenance |
| `P2-NEG-004` | The generic `gov.uk` URL and report description are not tied to an identified examined record; retain as a synthetic ambiguity boundary, not an independent negative |

The mocked validation's `all_pass=true` means only that the expected classifier path matched the supplied mocked inputs. It does not authenticate URLs, prove source independence, establish historical truth, or close the institutional-positive-control gap. The count remains **zero independently verified Family-linked institutional positive controls**.

## 5. Source-traceability exceptions

The following source references are usable as leads but are not sufficiently exact for independent documentary proof without an additional identifier:

- `local Newhaven inquest gap register`
- `PICKERING_POLICE_RECORDS_REGISTER.csv`
- `Local archival lead register`
- broad source bundles such as `LE-SOURCES`, where the exact supporting passage is not identified
- external metadata API observations without preserved response bodies, timestamps and response hashes

For Phase 3, every promoted source should have a stable source ID, exact local path or URL, record/case/item identifier, access date, page or passage, and a statement of what it does **not** establish.

## 6. Relationship and conflict audit

The principal unresolved conflicts are:

1. **Address:** 85 versus 86 Normanby Road.
2. **Property chain:** Goldthorns/Wondong/Wodonga/Newhaven sequence and date continuity.
3. **Institution identity:** Kew/East Kew hospital versus Phillip Island St Paul's/Mission records.
4. **Coronial identity:** Storey/Story, 1975/1976 death, and 1992/1993 inquest chronology.
5. **Regulatory chronology:** making, Gazette publication and claimed commencement/effective dates for the 1967 regulations.
6. **Whitaker identity:** Mayday Hills Dr Howard Whitaker versus Newhaven Lance Howard Whitaker.
7. **Mission transfer:** broad Mission-home summaries versus a specific St Gabriel's-to-St Paul's transfer record.
8. **Operation Forest:** reported dates, sites and child counts versus absent primary operational records.
9. **Entity continuity:** The Family, Santiniketan Park Association, Santiniketan Trust and later LFAC registry observations.

The full row-level audit is in:

`D:\INVESTIGATION_MASTER\CASE35_DOCHUNTER_DISCOVERY\08_PHASE2_TARGETED_RECOVERY\phase2_relationship_conflicts.csv`

## 7. Documentary priority and dependency outcome

The highest-value recovery sequence is:

1. VPRS 17369/P0001/2990 — proprietorship/registration.
2. VPRS 17369/P0001/8037 — building/address identity.
3. VPRS 17369/P0001/6616 — personnel and role identity.
4. VPRS 267/P0002/194845 — legal entity and property/case cross-references.
5. Date-matched Kew property and directory records.
6. Newhaven inquest/death identity and custody route.
7. F12/0316 and the official 1967 regulation route.
8. VPRS 18069 and Mission/Anglicare records for Phillip Island.
9. Operation Forest and 1987 court/child-welfare identifiers.
10. Whitaker identity and lawful academic reference recovery.

The ranked 25-action register and dependency graph are the controlling planning outputs:

- `D:\INVESTIGATION_MASTER\CASE35_DOCHUNTER_DISCOVERY\08_PHASE2_TARGETED_RECOVERY\phase2_top25_research_actions.csv`
- `D:\INVESTIGATION_MASTER\CASE35_DOCHUNTER_DISCOVERY\08_PHASE2_TARGETED_RECOVERY\phase2_documentary_dependency_graph.json`

## 8. Integrity and authorization conclusion

The existing integrity report records unchanged discovery and relevance database hashes, no deletion, no document fetch, no mass acquisition and no pilot execution. Its before/after comparison is strongest for the two databases; several other protected-input observations are baseline/current observations rather than a separately captured before/after pair. That limitation should be disclosed, not silently upgraded.

The new audit outputs are additional planning files and are not represented in the pre-existing Phase 2 hash manifest. Before any Phase 3 execution, take a fresh approved snapshot/hash of all protected inputs and separately hash the completed audit package.

**Final audit disposition:** retain all Phase 2 classifications as provisional where their source limits require it; do not promote the synthetic/placeholder controls; do not merge the two Newhaven institutions; do not resume discovery, acquire documents, reconstruct sidecars or execute the pilot.
