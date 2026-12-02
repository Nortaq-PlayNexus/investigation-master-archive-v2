# Phase 9 - Agent 10: Provenance and Entity/Claim-Graph Review

**Date:** 2026-11-16  
**Agent:** 10 - Provenance and entity/claim-graph reviewer  
**Project:** `C:\Users\PlayNexus\investigations\lake-eildon-the-family`  
**Write scope:** `reports/phase9/agents/agent_10/` only (no master/shared registers edited)

## Mission
Map provenance links between: S009 extradition record, the ~400-page Australian evidentiary package (9 July 1993), possible Australian police/solicitor affiants (leads only), extradition charges, AU prosecution leads (LP003/LP004, [1995] 1 VR 129), Operation Forest/PDR006 materials, and related entities (E002, E006, E014, etc.). Classify links as **documented**, **hypothesized**, or **contradicted** based on reviewed evidence.

## Inputs reviewed
- Phase 9 agent outputs: `reports/phase9/agents/agent_01/` through `agent_08/` (`REPORT.md` and CSV deliverables)
- Core registers: `data/entities.csv`, `data/relationships.csv`, `data/timeline_events.csv`, `data/legal_proceedings.csv`, `data/master_claim_source_crossref.csv`
- Source: `sources/S009_extradition_1993.md`

## Provenance map (summary)

### 1) S009 -> ~400-page Australian evidentiary package (9 July 1993) — **Documented**
- S009 (reported opinion text, *Matter of Extradition of Hamilton-Byrne*, 831 F. Supp. 287 (S.D.N.Y. 1993)) states that on **9 July 1993** the U.S. Attorney presented papers furnished by the **Government of Australia** consisting of **approximately 400 pages**, including **affidavits by an Australian police officer and an Australian solicitor together with numerous attached exhibits**. The materials were found sufficient to support custody/bail revocation pending extradition proceedings (Fox M.J./Broderick J.).
- **Provenance limits:** secondary-host/user-provided capture in workspace (not PACER-certified). Exact filing title/caption, exhibit inventory, affidavit texts/dates, and case-specific retention/custody are **not established** (Agent 01).

### 2) ~400-page package -> components — **Documented (existence/composition only)**
- **Australian police officer affidavit:** component documented; affiant identity, rank/role, agency/unit, date, and scope **unknown** (Agent 02).
- **Australian solicitor affidavit:** component documented; affiant identity, professional capacity/title, date, and scope **unknown** (Agent 03).
- **Numerous attached exhibits:** component documented; **unitemized/unreproduced** in S009 (Agents 01, 04).

### 3) Possible affiants (leads only) — **No established identities; non-conflation documented**
- **Police affiant:** No name recovered. Victoria Police/Operation Forest investigative context (E011, R006, EV007-EV008; investigators such as E005 in testimony context) is a **hypothesized** provenance environment only; S009 does not name agency or officer and no source links any named person to this affidavit (Agent 02).
- **Solicitor affiant:** No name recovered. Materials were government-furnished/requesting-state evidence in posture, but precise institutional role is **unresolved** (hypothesized as requesting/prosecution-support context only). **Documented non-link:** E014 (Peter Kibby) must **not** be conflated with the unnamed S009 solicitor affiant; no evidence supports authorship/role in the 9 July 1993 US submission despite separate cooperation/perjury context (LP013, Agent 03).

### 4) Package/affidavits/exhibits -> extradition charges — **Documented (procedural/contextual)**
- S009 describes Australia’s extradition request on charges of **conspiracy to commit perjury involving false documents** and **common law conspiracy to defraud**, with alleged factual basis of **falsification of birth certificates** to retain children fraudulently brought into a cult under guise of being natural children (LP001/LP002; CL004/CL005). The ~400-page submission was presented in support of detention/probable cause in that context and was procedurally significant to bail revocation.
- **Limits:** S009 does not map specific affidavits/exhibits to charge elements; exhibit contents remain unknown. Probable-cause findings are not merits adjudications of guilt.

### 5) Extradition charges/S009 -> AU prosecution leads (LP003/LP004, [1995] 1 VR 129) — **Hypothesized / contextual (not proven by primary linkage)**
- **LP003/LP004:** Registers record reported AU criminal proceedings (1993-1994) with reported guilty plea to false declaration/fine and other charges reported dropped; outcomes **reported/unverified** by primary AU records in workspace (PDR001). Subject-matter congruence with S009 (false documents/declarations/birth registration context) supports a **thematic/hypothesized** follow-on link, but presentments, exact counts/statutes, discontinuance reasons, orders, and evidentiary linkage to the extradition package are **unresolved** (Agents 05, 08).
- **[1995] 1 VR 129 (Re Anne Hamilton-Byrne and Others):** Verifiable AU judicial citation/lead (VSC App Div reserved questions, 16 Aug 1994) concerning County Court presentment/counts context (conspiracy and false statutory declaration matters, including NZ declarations re three children) factually congruent with extradition subject matter. **Hypothesized** relevance as procedural/judicial signpost; full text not retrieved in-session and it does **not** provide sentencing/disposition or disclose S009 affidavit/exhibit contents. No located later judicial decision was found to itemize the 9 July 1993 package (Agent 08).

### 6) Operation Forest / PDR006 materials -> ~400-page package — **Hypothesized lead only**
- Operation Forest (E011) is the reported investigation context for 1993 arrests/extradition-related proceedings; S009 indicates Australian police involvement in furnished materials. However, **no primary Operation Forest records, warrants, inventories, extradition briefs, or catalogue identifiers** have been recovered, and no document establishes that specific PDR006/PDR011 materials overlap with or originated the 9 July 1993 submission (Agents 02, 05, 07; Phase 7/8 statuses). Custodian/series search strategies identified, but discovery in-session yielded no specific hits.

### 7) Related entities (documented register links)
- **E002/E006:** documented respondents in S009 (LP001/LP002) and subjects of reported AU proceedings (LP003/LP004).
- **E011/E005:** documented reported/testimony investigative context; **not** established as S009 affiant sources.
- **E014:** documented in LP013/cooperation and separate civil matters; **no established link** to S009 solicitor affidavit.

## Documented vs hypothesized vs contradicted
| Category | Items (representative) |
|---|---|
| **Documented** | S009 describes ~400-page package presented 9 July 1993 with police officer affidavit + solicitor affidavit + numerous attached exhibits and its procedural role; extradition charges/factual basis as stated; respondents E002/E006 in S009/LP001-LP002; E011 investigative context leading to extradition proceedings; S009 supports CL004/CL005; no located contemporaneous newspaper mention of package details (Agent 06, in-session); explicit non-link between unnamed solicitor affiant and E014 (no evidence). |
| **Hypothesized** | Any affiant identity/agency/role attribution; exhibit categories/contents (Agent 04 hypotheses only); custody/filing/retention of package in SDNY or AU systems; thematic/procedural linkage from S009/charges to LP003/LP004 outcomes and to [1995] 1 VR 129; overlap/origin with Operation Forest/PDR006 materials or extradition briefs; solicitor’s requesting-state capacity beyond generic posture. |
| **Contradicted** | **None identified** in reviewed materials for the assessed provenance links. Uncertainty/absence of evidence was not treated as contradiction. |

## Key gaps
- Underlying US extradition file materials (docket entries, 9 July 1993 submission, affidavits, exhibits) not retrieved (PDR002).
- Primary AU prosecution/court records for 1993-1994 not recovered (PDR001): no case numbers, presentments, pleas/orders, sentencing remarks, or discontinuance reasons verified.
- No primary Operation Forest/Victoria Police records or confirmed PROV/NAA identifiers (PDR006/PDR011).
- No recovered record identifying police/solicitor affiants or itemizing exhibits.

## Deliverables
- `REPORT.md` - this report
- `provenance_graph.csv` - structured provenance links (`from_item,to_item,relationship_type,evidence_basis,status,source_refs,notes`)
- `entity_link_notes.md` - entity-focused link notes and uncertainty handling

**Evidentiary caution:** Reported allegations and extradition probable-cause statements are not findings of guilt. Catalogue/listing or thematic congruence does not equal recovered or linked primary evidence. No links were invented.