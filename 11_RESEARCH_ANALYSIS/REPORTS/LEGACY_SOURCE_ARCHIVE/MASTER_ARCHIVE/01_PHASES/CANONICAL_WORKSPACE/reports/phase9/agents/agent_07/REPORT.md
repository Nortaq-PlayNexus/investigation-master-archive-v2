# Phase 9 - Agent 07: PROV and National Archives Research Report

**Date:** 2026-11-16  
**Agent:** 07 - PROV and National Archives researcher  
**Project:** `C:\Users\PlayNexus\investigations\lake-eildon-the-family`  
**Outputs (this folder only):** `REPORT.md`, `custodian_leads.csv`  
**Scope constraint:** No edits to master/shared registers. No claim of recovery from catalogue listing alone.

## Mission recap
Identify likely PROV/NAA series, agencies, and search strategies for:
- **(a)** Victorian prosecution/court files 1993-94 (Hamilton-Byrne, PDR001)
- **(b)** Operation Forest/Victoria Police records/extradition briefs that may relate to 400-page package (PDR006/PDR011)
- **(c)** Mutual assistance/extradition correspondence if transferred

Find specific catalogue references if lawfully discoverable.

## Inputs reviewed (workspace)
- `reports/phase7/PRIMARY_DOCUMENT_ACQUISITION_MATRIX.csv` (PDR001, PDR006, PDR011, S017-VV context)
- `reports/phase7/OPERATION_FOREST_ARCHIVAL_STATUS.md`
- `reports/phase7/HAMILTON_BYRNE_RECORDS_STATUS.md`
- `data/primary_document_requests.csv`, `data/phase5_archival_search_log.csv`
- `reports/phase8/agents/agent_05/REPORT.md`, `reports/phase8/agents/agent_11/acquisition_additions.csv`
- `sources/source_registry.csv` (incl. S023 PROV criminal court-case guidance)

## Lawful searches performed (2026-11-16, in-session)
| Source / method | Query/target | Result | Limitation |
|---|---|---|---|
| Web search (PROV guidance) | PROV catalogue search, criminal court/case register guidance, Victoria Police record series (Operation Forest/Hamilton-Byrne terms) | Located PROV guidance/pages: "Summary case details", "Court cases", "Justice, crime and law", PROV collection API; identified example VicPol series metadata (VPRS 807, VPRS 937, VPRS 2985, VPRS 5481, VPRS 10257) via public descriptions; CSV/FOI guidance distinguishing court documents from agency records | No direct PROV catalogue item/series-unit hit returned for "Operation Forest" or Hamilton-Byrne 1993-94 case files in web snippets; PROV catalogue is often JS-rendered and requires interactive/API search for definitive results. |
| Web search (NAA/mutual assistance) | NAA RecordSearch Hamilton-Byrne/extradition/Victoria Police/mutual assistance; AGD mutual assistance process | Located NAA "Search for people" guidance context and AGD mutual assistance overview (ICCCA/AFP/police-to-police assistance distinctions) | No specific NAA series, item, control symbol, or barcode identified for targets. |
| Web search (case context) | 831 F. Supp. 287 (SDNY 1993) context for 400-page package; press-kit/reporting on Operation Forest/FBI extradition | Confirmed opinion describes ~400 pages including Australian police officer/solicitor affidavits and exhibits submitted in U.S. proceedings (secondary access to text context in prior phases; Justia blocked in-session earlier) | Australian-origin custody/transfer location of that package not established from public catalogue discovery. |
| Workspace review | Phase 5/7/8 logs and agent reports | Confirmed prior unsuccessful attempts to expose PROV catalogue metadata in-session and no recovered primary operational/court files | N/A |

**Specific catalogue references discoverable in-session:** **None identified** for PDR001 case files, Operation Forest operational records, or mutual assistance/extradition correspondence transfers. General/likely series and agencies are documented as leads (not recoveries).

## Findings and search strategies

### (a) Victorian prosecution/court files 1993-94 (Hamilton-Byrne, PDR001)
**Status:** No primary AU criminal records recovered (unchanged). Case numbers, exact charges/statutes, pleas, sentencing remarks, penalties, and discontinuance reasons remain unverified.

**Likely custodians/agencies:** County Court of Victoria and Magistrates' Court of Victoria (registries; current custody or archival transfer), PROV (transferred court records/registers), Office of Public Prosecutions Victoria (prosecution briefs/indexes; possible transfer).

**Likely PROV/record leads (discoverable series types, not confirmed hits):**
- **Court summary registers:** PROV "Summary case details" / "Criminal court cases" guidance indicates registers by court location (Melbourne Magistrates' Court/"Melbourne Courts", County Court in Melbourne via "County", Court of General Sessions historical naming). 1993-94 matters post-date Petty/General Sessions naming changes in many contexts but registers remain the discovery starting point.
- **Prosecution records (if transferred/indexed):** **VPRS 30 Criminal Trial Briefs** (1841-1996, PROV) is a relevant series for Crown prosecution briefs in County/Supreme Courts; **VPRS 14427 CMS Database** (c.1987-1997, PROV custody as described in public metadata) may contain name/case-number/charge indexing useful to locate briefs/files. These are **series-level references** (publicly described) - no Hamilton-Byrne item located.

**Search strategy (lawful):**
1. **PROV catalogue:** search by court/location ("Melbourne", "County Court", magistrates venue if identified) + year 1993-1994; filter to registers/court records; use name variants in keyword/text where supported (`Anne Hamilton-Byrne`, `Hamilton Byrne`, `William Eric Hamilton-Byrne`).
2. **Registry enquiries:** request historical file/register search via County Court and Magistrates' Court processes (court documents outside FOI; CSV guidance). Provide name/date range and reported context only as lead.
3. **OPP/DPP trail:** search PROV for VPRS 30/VPRS 14427 entries by accused name (catalogue or on-site/digital access as available); if indexed, follow to brief/case references.
4. **Corroborative leads only:** contemporaneous newspaper reports (Trove/library) for possible case references - not primary court records.

**Constraints:** Registers may omit sentencing remarks/full file; process/case files may be incomplete, transferred, restricted, or destroyed for some courts/periods; access subject to court/PROV conditions and privacy/suppression.

### (b) Operation Forest/Victoria Police records and extradition briefs relating to 400-page package (PDR006/PDR011)
**Status:** No primary operational records, warrants, inventories, statements, interview indexes, photographs, or child removal/court orders recovered. No confirmed PROV/NAA catalogue identifiers discovered.

**Likely custodians/agencies:** Victoria Police (historical records/taskforce/briefing materials), PROV (if transferred), DPP/OPP (if prosecution/extradition brief copies held), AFP/AGD (international liaison/extradition handling) - transfer to NAA possible but unconfirmed.

**Likely PROV Victoria Police series (contextual leads, with constraints):**
- **VPRS 807 Inward Correspondence Files (1894-1935)**, **VPRS 937 Police Correspondence Records (1853-1920)**, **VPRS 10257 Index to Correspondence** - **date-range mismatch** for 1987-1994 but relevant to understanding VicPol correspondence systems/indexing.
- **VPRS 2985 Crime Reports / Criminal Offence & Modus Operandi Reports** - series description states 1975-1993 records were held by PROV until **returned to Victoria Police as temporary value records in 2000** (and earlier microfilm subsets limited). Therefore **not a discoverable PROV-held pathway** for direct access; any extant records would be an agency matter.
- **VPRS 5481 Victoria Police Gazettes** (1856-1970, as described) - outside period but sometimes useful for personnel/context; unlikely to document Operation Forest.
- **Unidentified/later series:** Taskforce files, warrants, seizure logs, interview materials, and extradition/briefing compilations for 1987-1994 may reside in later Victoria Police series not identified in public snippets or remain in agency custody.

**400-page package (extradition brief) trace hypothesis (evidence-limited):** SDNY extradition proceedings (Matter of Hamilton-Byrne, 831 F. Supp. 287, 1993) involved Australian-supplied materials including affidavits by an Australian police officer and an Australian solicitor with exhibits (~400 pages referenced). Possible Australian provenance/custody chains include Victoria Police/Operation Forest investigators, Victorian or Commonwealth prosecuting authorities, and Commonwealth agencies coordinating extradition/mutual assistance (AFP/AGD). **No catalogue reference confirms creation, retention, transfer, or location.**

**Search strategy (lawful):**
1. **PROV catalogue (interactive/API):** agency = Victoria Police (and related justice agencies); keywords `Operation Forest`, `Hamilton-Byrne`, `Hamilton Byrne`, `Lake Eildon`, `Kai Lama`, `Uptop`, `Eildon`, `1987`, `extradition`; date 1987-1994; attempt variant spellings. Record any VPRS/consignment/unit/item numbers found (discovery only).
2. **NAA RecordSearch:** keywords above plus `FBI`, `extradition`, `mutual assistance`; filter by agencies AFP/Attorney-General's Department/Victoria Police-related transfers if any; inspect series/item descriptions and access status.
3. **Agency pathways (human-approved):** Victoria Police historical information/records access; for releasable material consider FOI/RTI eligibility with narrow scope (existence/metadata/warrant references where possible) acknowledging likely exemptions (investigations, privacy, children). Court/child-welfare orders via court/department archival processes, not FOI.
4. **Prosecution linkage:** search OPP/PROV prosecution indexes (VPRS 14427/VPRS 30) for matters arising from Operation Forest period/names as a cross-check.

**Constraints:** High likelihood of closure/restriction (law enforcement, child protection, third-party privacy). Catalogue non-discovery in-session is not evidence records do not exist.

### (c) Mutual assistance/extradition correspondence if transferred
**Status:** No specific transferred record identified in PROV or NAA.

**Likely custodians/agencies:** Attorney-General's Department (ICCCA) and AFP for mutual assistance/extradition coordination; originating investigators/prosecutors for brief materials; possible transfer to NAA under Commonwealth records management (not confirmed).

**Search strategy (lawful):**
1. **NAA RecordSearch:** agency-focused search (Attorney-General's Department, Australian Federal Police) with keywords `Hamilton-Byrne`, `extradition`, `United States`, `mutual assistance`, `New York`, 1992-1994; review series descriptions for international crime cooperation/extradition functions.
2. **AGD/ICCCA/APF enquiries:** request guidance on historical case-file holdings/access pathways (human-approved; expect restrictions).
3. **Cross-reference:** use known public anchors (arrest/extradition June-Aug 1993, SDNY proceedings) to bound date ranges; distinguish police-to-police assistance from formal mutual assistance requests.

**Constraints:** International relations, law-enforcement methods, personal data, and legal privilege commonly restrict access; even where transferred, items may be closed/not yet examined.

## Classification of outcomes (this task)
- **Recovered primary records:** None.
- **Specific catalogue references (series/item/accession) for targets:** None lawfully discovered in-session.
- **Series/agency/guidance leads identified:** Yes (documented in `custodian_leads.csv` and above), including PROV court/prosecution series leads (VPRS 30, VPRS 14427) and VicPol series constraints (e.g. VPRS 2985 returned to agency 2000).
- **Overall:** Unresolved; targeted interactive catalogue searches and/or formal custodian enquiries required.

## Recommended next actions (lawful, human-approved)
1. Run interactive PROV catalogue searches (and/or PROV API) for (a) court registers and VPRS 30/14427 name hits, and (b) Victoria Police 1987-1994 Operation Forest keywords; record exact identifiers and access statuses.
2. Run NAA RecordSearch with bounded agency/keyword/date queries for extradition/mutual assistance; capture series/item citations if any.
3. Prepare narrowly scoped registry/agency enquiries referencing discovered identifiers (if found) or precise name/date parameters (if not), consistent with `data/requests/PDR001...` and `PDR006_PDR011...` drafts.
4. Treat all leads as discovery until documents are lawfully accessed and verified; do not infer content from titles/catalogue presence.

## Deliverables
- `C:\Users\PlayNexus\investigations\lake-eildon-the-family\reports\phase9\agents\agent_07\REPORT.md`
- `C:\Users\PlayNexus\investigations\lake-eildon-the-family\reports\phase9\agents\agent_07\custodian_leads.csv`
