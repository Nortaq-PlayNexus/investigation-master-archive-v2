# Phase 3 research plan

**Status:** Planned, not authorized for execution.  
**Planning date:** 2026-12-02  
**Controlling audit:** `phase2_independent_audit_20261202.md`  
**Controlling action register:** `phase2_top25_research_actions.csv`

## 1. Phase 3 decision boundary

Phase 3 is a staged documentary-research plan, not permission to acquire documents or resume discovery. It begins only after an operator-approved preflight. Until then:

```text
resume_authorized=false
deletion_authorized=false
mass_acquisition_authorized=false
pilot_executed=false
```

The 75 unavailable/quarantined sidecars remain untouched. No database, queue, corpus, manifest or canonical register may be modified by this plan.

## 2. Objectives

1. Resolve record identity before examining record contents.
2. Resolve Kew/East Kew Newhaven Private Hospital separately from St Paul's/Mission institutions at Newhaven, Phillip Island.
3. Recover the highest-value original-record routes without broad discovery or name-only matching.
4. Separate facts about a record from facts about its contents, relationships, allegations, ownership or legal outcomes.
5. Resolve the most material person, address, chronology and entity-continuity conflicts.
6. Recover or definitively qualify an independently verified Family-linked institutional positive control.
7. Preserve negative and unresolved results with a bounded search scope.

## 3. Operating rules

- Use exact catalogue, case, item, exhibit, DOI, ABN, title and address identifiers wherever available.
- Search variants must be retained, not silently normalised: `85/86 Normanby`, `Normanby/Normandy`, `Wondong/Wodonga`, `Storey/Story`, `Villimek/Vilimek`, `Kai Lama/Uptop`.
- A shared name is a collision until location, function, operator, legal identity or independent person identifiers establish continuity.
- Secondary scholarship and testimony may identify a lead but cannot be promoted to primary proof.
- A catalogue record proves record identity and scope; it does not prove contents.
- An allegation, pleading, settlement statement, extradition finding or reported police role is not a criminal, professional, clinical or ownership finding.
- Metadata-first resolution precedes any document request. Restricted records require lawful access, consent and privacy review.
- Stop on unexpected redirects, access barriers, wrong entity, wrong institution, unrecognised file type or identity ambiguity.

## 4. Preflight gate — `P3-G0`

No workstream may start until all items below are recorded:

1. Fresh before-hashes and byte observations for the protected manifest, canonical register, checkpoint, discovery database, relevance database, classifier code and prior reports.
2. Confirmation that the Phase 1 worker is still paused at checkpoint 100.
3. Written approval naming exact repositories/identifiers and whether metadata, page images, excerpts or full documents are allowed.
4. New isolated output directory under the Phase 2 root.
5. A per-action request ledger with timestamp, final URL/path, status, content type, bytes, SHA-256 and disposition.
6. A privacy/access decision for child-welfare, coronial, police and institutional records.
7. Confirmation that no action includes sidecar reconstruction, mass discovery, queue insertion or live database writes.

## 5. Workstream A — Newhaven Private Hospital, Kew/East Kew

**Goal:** establish date-specific registration, address, personnel, legal entity and reported inquest routes without importing later claims into earlier periods.

| Order | Action | Documentary target | Dependency | Acceptance test |
|---:|---|---|---|---|
| 1 | `P3-A01` | VPRS 17369/P0001/2990, PID `6E0B4451-F9F0-11E9-AE98-8756CFF6F4BB` | `P3-G0` | Registration/proprietor/transfer record identifies entity, dates and Kew/East Kew address, or records a bounded non-match |
| 2 | `P3-A02` | VPRS 17369/P0001/8037, PID `193E5D28-F9F2-11E9-AE98-2347FF12866A` | `P3-A01` preferred | Plan/approval resolves a date-specific building, lot or address; otherwise 85/86 remains unresolved |
| 3 | `P3-A03` | VPRS 17369/P0001/6616, PID `A19CE86B-F9F1-11E9-AE98-97E7C8035C3C` | `P3-A01` and identity controls | Personnel/approval record identifies a person, role, period and site with enough independent detail to avoid a name-only match |
| 4 | `P3-A04` | VPRS 267/P0002/194845, PID `A5E38430-F35D-11E9-AE98-9F498F017C74` | `P3-A01` useful, not mandatory | Pleadings/orders disclose legal entity, address, cross-reference or outcome; defendant status is not promoted to liability |
| 5 | `P3-A05` | Kew rate books, Sands and McDougall, map `820 BJE`, Goldthorns subdivision | `P3-A01/P3-A02` | Independent date-matched records reconstruct or disprove address/property continuity |
| 6 | `P3-A06` | Existing preserved Trove page images/PDFs, 1952–1959 | `P3-A05` preferred | Page images confirm or correct OCR for locality, address, proprietors, staff or institutional wording; no new fetch |
| 7 | `P3-A07` | Storey/Story death and reported Newhaven inquest | `P3-A06` and metadata resolution | Primary death/coronial identity, case number, date, finding and custody route are established or the search is bounded |
| 8 | `P3-A08` | Department of Health file `F12/0316`, including 2012 FOI route | `P3-G0`; `P3-A09` related | Agency, series, box/item and access route are resolved without assuming the thesis citation is the original file |
| 9 | `P3-A09` | 1967 Poisons (Hallucinogenic Drugs) Regulations, Gazette No. 9 p.281, statutory rule 20/1967 | `P3-A08` | Official instrument and commencement chronology are resolved; no Newhaven implementation is inferred from the rule alone |
| 10 | `P3-A10` | Existing F26-3943/File 562 page-register material | `P3-A08/P3-A09` | Existing preserved pages are visually checked and OCR corrections are logged; no reacquisition or sidecar reconstruction |

**Workstream A false-positive controls**

- Do not back-project the 86 Normanby address into 1952 without date-matched evidence.
- Do not equate Wondong, Wodonga and Newhaven because of similar spelling.
- Do not equate Robert Kiel, R. Kiel, or any Whitaker/Villimek variant without independent identity markers.
- Do not treat an inquest lead as proof of cause, treatment, misconduct or institutional liability.
- Do not treat the 1967 regulation as proof that Newhaven used LSD or violated a rule.

## 6. Workstream B — Mission, St Gabriel's and St Paul's, Phillip Island

**Goal:** document the Phillip Island institutional/property stream and test, without assuming, any specific transfer or cross-institution relationship.

| Order | Action | Documentary target | Dependency | Acceptance test |
|---:|---|---|---|---|
| 11 | `P3-A11` | VPRS 18069/P0002 and exact VH items for Seaside Garden/St Paul's/Mission homes | `P3-G0` | Exact PROV item, custody, restriction and target passage are established; guide-level VH labels are not treated as exact items |
| 12 | `P3-A12` | Mission/Anglicare admission, discharge, transfer and ward records | `P3-A11` | A record names sending institution, receiving St Paul's site, date and lawful context, or a bounded negative is recorded |
| 13 | `P3-A13` | Mission annual and institutional reports | `P3-A11/P3-A12` | Contemporaneous report distinguishes sites, operators, staff, transfers or property events |
| 14 | `P3-A14` | Boys Home Road/Seaside Garden/St Paul's/St Barnabas title and lease records | `P3-A11` | Title/lease establishes the Phillip Island parcel and preserves separation from Kew |
| 15 | `P3-A15` | St Gabriel's, 201 Whitehorse Road, Balwyn transfer and successor records | `P3-A12/P3-A13` | Original title/vesting/closure record confirms or limits the 1974 transfer chronology |

**Workstream B false-positive controls**

- `Newhaven, Phillip Island` is not `Newhaven Private Hospital, Kew/East Kew`.
- A Mission-wide statement about “problem boys” is not a specific St Gabriel's-to-St Paul's transfer.
- A finding aid or custodian route is not proof that an individual file contains a claimed event.
- Restricted child records must not be copied or exposed beyond the lawful access decision.

## 7. Workstream C — Family, police, court and property records

**Goal:** move from reported/testified events to stable primary-record routes for Operation Forest, the 1987 intervention, extradition exhibits and Australian dispositions.

| Order | Action | Documentary target | Dependency | Acceptance test |
|---:|---|---|---|---|
| 16 | `P3-A16` | ASIC/ACNC/ABR, title and trustee/company records | `P3-A01`, `P3-A04`, `P3-A14`, `P3-A15` | A contemporaneous legal record links the same entity/person and site for the claimed period, or entities are kept separate |
| 17 | `P3-A17` | Stable Operation Forest series/item/file identifiers | `P3-G0` | VicPol/PROV/NAA metadata identifies a target-specific file or records a bounded custody/access/disposal result |
| 18 | `P3-A18` | Operation Forest briefs, warrants, seizure logs, exhibits and charging advice | `P3-A17` | Primary operational material identifies operation, site/persons, evidence or formal decision |
| 19 | `P3-A19` | 1987 Children's Court, child-welfare and police orders/custody records | `P3-A17` and `P3-A18` useful | Primary record fixes date/site/count and links the documentary chain, or preserves separate reported versions |
| 20 | `P3-A20` | US extradition docket, complaint, affidavits and exhibit package | `P3-A17/P3-A18` | Official docket/exhibit metadata identifies source documents and originating Australian references |
| 21 | `P3-A21` | Australian charge, plea, sentencing and disposition records | `P3-A04/P3-A20` | Certified court record fixes the legal disposition; extradition probable cause is not substituted for it |
| 22 | `P3-A22` | Peter Kibby criminal/professional records, if a specific identity route is found | `P3-A17/P3-A18/P3-A21` | Official record identifies the same person and disposition; the Kibby property judgment alone is not enough |

**Workstream C false-positive controls**

- Do not use press-kit, testimony or secondary chronology as a police finding.
- Do not collapse Kai Lama, Uptop and all Lake Eildon properties into one proven parcel.
- Preserve the six/seven-child and August/14 August 1987 variants until primary records resolve them.
- Do not treat extradition-stage findings as Australian guilt or as proof of every exhibit content.
- Do not infer organisational continuity from later ABR names.

## 8. Workstream D — Whitaker identity and academic reference recovery

**Goal:** resolve whether the Mayday Hills Howard Whitaker and the Newhaven Lance Howard Whitaker are the same person, while using inaccessible scholarship only as a lawful source-chasing route.

| Order | Action | Documentary target | Dependency | Acceptance test |
|---:|---|---|---|---|
| 23 | `P3-A23` | Professional registration, employment, biographical and VPRS personnel identifiers | `P3-A03` | Independent identifiers show same person or different people; institution-specific roles remain distinct |
| 24 | `P3-A24` | Lawful metadata/reference route for the 2026 Mayday Hills article | `P3-A23` | Article/reference list yields stable Mayday Hills/archive sources or confirms a Mayday Hills-only boundary |
| 25 | `P3-A25` | Lawful metadata/reference route for the 2020 Cusack article | `P3-A17` through `P3-A23` as applicable | Bibliography identifies a stable police, court, correspondence or archive record; historical claims remain secondary until verified |

**Workstream D false-positive controls**

- The 2026 article title is Mayday Hills Psychiatric Hospital, Beechworth; it is not a Newhaven article.
- A common name, publication citation or abstract does not prove identity overlap.
- Full text remains unavailable unless lawful access and separate approval are obtained.
- No paywall, 403 response or access restriction may be bypassed.

## 9. Dependency and scheduling model

### First sequence

1. `P3-G0` preservation/authorization gate.
2. `P3-A01`, `P3-A02`, `P3-A03` and `P3-A04` as the core Kew identity set.
3. `P3-A05` and `P3-A06` for address continuity.
4. `P3-A07` and `P3-A08`; then `P3-A09` and `P3-A10`.
5. `P3-A11` to `P3-A15` for the distinct Phillip Island stream.
6. `P3-A17` before `P3-A18` through `P3-A21`.
7. `P3-A16` after the relevant property/legal identities are available.
8. `P3-A23` before interpreting `P3-A24`.
9. `P3-A25` only as secondary bibliography/source discovery.

### Limited parallelism after Gate 0

The following may be planned in parallel if access approvals are independent:

- Kew property/address work: `P3-A01`, `P3-A02`, `P3-A05`, `P3-A06`.
- Phillip Island finding-aid and property metadata: `P3-A11`, `P3-A13`, `P3-A14`.
- Legal metadata resolution: `P3-A04`, `P3-A08`, `P3-A17`, `P3-A20`.

No parallel work may bypass an identity dependency or create an untracked document copy.

## 10. Evidence packet standard

For each approved source, create a bounded evidence packet with:

```text
phase3_action_id
source_id
repository_or_custodian
series_collection_item_case_exhibit
title_creator_date
source_url_or_local_path
access_date
request_or_response_metadata
content_type_bytes_sha256
record_identity_facts
contents_facts
relationship_claims
allegation_or_legal_status
exact_page_folio_passage
contrary_or_limiting_passages
classification
privacy_and_access_limit
reviewer_and_recheck
```

Every packet must state separately:

1. what proves the record is the record;
2. what the record actually says;
3. what relationship, if any, it supports;
4. what remains reported, alleged, hypothetical or unresolved.

## 11. Positive-control checkpoint

Before any Phase 3 classifier conclusion is promoted, apply `phase2_positive_control_recovery_plan_20261202.md`. The control gap is closed only if an independently examined institutional record passes the stable-identity, provenance, target-specificity, institutional-context and independent-recheck tests. Synthetic controls, `example.edu` records, generic “family” wording, and the defective Newhaven-labelled Mayday Hills control cannot satisfy this checkpoint.

## 12. Phase 3 deliverables if later authorized

The approved work should produce, in a new isolated directory:

1. metadata-resolution ledger;
2. source request/response ledger;
3. one evidence packet per examined item;
4. conflict-resolution updates retaining superseded values;
5. independent positive-control worksheet and recheck;
6. bounded negative-result register;
7. updated dependency graph;
8. fresh integrity report covering every protected input and every new artifact;
9. a decision memo that leaves resumption and mass acquisition flags false unless separately authorized.

## 13. Exit criteria

Phase 3 may be reported complete only when:

- every executed action has a stable provenance record;
- no Kew/Phillip Island merge occurred;
- critical address, person and record-identity conflicts are either resolved or explicitly retained;
- full-text limitations remain visible;
- no secondary source has been promoted to an original finding;
- the institutional-positive-control result is explicitly `CLOSED`, `NARROWED` or `RETAINED`;
- protected-input hashes and before/after observations are complete;
- no unauthorized database, queue, deletion, mass acquisition or sidecar action occurred.

If these conditions are not met, the result remains **BLOCKED**, not a license to resume discovery.
