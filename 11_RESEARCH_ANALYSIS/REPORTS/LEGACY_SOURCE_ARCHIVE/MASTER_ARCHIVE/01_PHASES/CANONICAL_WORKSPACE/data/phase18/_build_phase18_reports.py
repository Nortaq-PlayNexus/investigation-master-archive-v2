import os
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
p18=os.path.join(base,"reports","phase18")
today="2026-11-16"

def w(rel,content):
    path=os.path.join(p18,rel)
    os.makedirs(os.path.dirname(path),exist_ok=True)
    with open(path,'w',encoding='utf-8',newline='\n') as f: f.write(content)

hdr = f"**Date:** {today}  \n**Phase:** 18 — Primary Evidence Acquisition and Archival Recovery  \n**Standard:** Evidence-bounded; no presumption of wrongdoing. Docket entry ≠ exhibit; affidavit reference ≠ affidavit; catalogue/accession lead ≠ recovered/included document; secondary reproduction/quotation ≠ authenticated original; transcription/OCR ≠ visually verified; dispatch/listing ≠ receipt/examination/storage/return; mention ≠ recovered; likely custodian ≠ confirmed holding. Missing/not recovered/not located ≠ destroyed/non-existent. No-result in searched collection ≠ record does not exist.  \n**External actions:** None taken (all drafts/recommendations review-only, unsent).\n\n"

w('400_PAGE_PACKAGE_RECOVERY_REPORT.md', f"""# 400-Page Extradition Package Recovery Report

{hdr}## Target
The ~400 pages of Australian Government material reportedly presented to the U.S. District Court for the Southern District of New York on **9 July 1993** in *Matter of Extradition of Hamilton-Byrne*, 831 F. Supp. 287 (S.D.N.Y. 1993), No. 93 Cr Misc 1 (VLB), including:
- affidavit(s) by an Australian police officer (identity unknown)
- affidavit(s) by an Australian solicitor (identity unknown; **Peter Kibby must not be assumed**)
- numerous attached exhibits (unspecified; not catalogued in recovered materials)

## Evidence of existence (recovered/inspected in workspace)
- **S009** (`sources/S009_extradition_1993.md`, secondary capture, **not PACER-certified**): opinion states the U.S. Attorney presented ~400 pages furnished by the Australian Government including affidavits by an Australian police officer and an Australian solicitor plus numerous exhibits at the 9 July 1993 bail hearing.
- **Status:** `RECOVERED AND INSPECTED` as a reported description in secondary opinion text only. The package, affidavits, and exhibits themselves are **not recovered/inspected**.

## Recovery attempts and findings (Phase 18, workspace-only)
| Component | Searched in workspace/prior registers | Result | Notes |
|---|---|---|---|
| Full 400-page package | S009, Phase 14/15/17 reports/registers, primary request registers | `SEARCHED — NOT LOCATED` | No copy in workspace; no authenticated court/agency retrieval. |
| Australian police officer affidavit(s) | Same | `SEARCHED — NOT LOCATED` | Affiant identity, agency, date, oath, and exhibits unknown. |
| Australian solicitor affidavit(s) | Same | `SEARCHED — NOT LOCATED` | Affiant identity unknown; no basis to identify as Kibby or any other person. |
| Exhibit index/schedule | Same | `SEARCHED — NOT LOCATED` | No index/list recovered. |
| Individual exhibits (witness statements, NZ records, police documents, photos, correspondence etc.) | Same | `SEARCHED — NOT LOCATED` | Contents entirely unverified. |
| Transmission/cover letters, authentication/certification, chain-of-custody | Same | `SEARCHED — NOT LOCATED` | No transmission file recovered. |

## Possible custodians (unconfirmed unless noted)
- **SDNY Clerk/Records Management Unit** — court file/filings/exhibits if filed; possible transfer to NARA/FRC. Holding **not confirmed**.
- **NARA/Federal Records Center** — possible RG21 (District Courts) or other accessioned court/agency records. No accession/catalogue confirmation located.
- **US DOJ Office of International Affairs / USAO SDNY** — executive extradition correspondence/supporting materials (FOIA pathway distinct from judicial court records). Holding **not confirmed**.
- **US Department of State** — diplomatic transmission/correspondence. Holding **not confirmed**.
- **Australian Attorney-General’s Department** — outbound extradition request/supporting package/transmission. Holding **not confirmed** (NAA previously contacted for related records; do not duplicate).
- **Victoria Police / DPP / Victorian courts** — source materials used to compile Australian evidence. Holdings **not confirmed**.
- **National Archives of Australia** — possible AGD/international legal cooperation records. Existing request context preserved.

## Legal/procedural notes (evidence-bounded)
- Do not assume the treaty/protocol/Extradition Act 1988 (Cth) provisions applied to this outbound request without confirming the operative text on 9 July 1993 and correct framing (treaty + protocol + domestic implementation).
- A package “presented” at hearing is not proof it was fully filed as a complete, preserved court record or that every component survives in accessible form.

## Gaps
- No component recovered; no affiant identities; no exhibit list; no chain-of-custody; no filing/transfer/disposal record; no confirmation of completeness or survival.

## Recommended next lawful steps (draft-only, approval required)
1. SDNY records request for case file/index/filings/exhibits for No. 93 Cr Misc 1 (VLB) and related identifiers (`SDNY_COURT_FILE_REQUEST_DRAFT.md`).
2. NARA catalogue/accession search and potential copy request after custodian confirmation.
3. DOJ OIA/USAO SDNY and State Department FOIA/request drafts (`US_DOJ_FOIA_DRAFT.md`, `US_STATE_DEPARTMENT_REQUEST_DRAFT.md`) — submit only with approval.
4. Australian-side traces via AGD/NAA/VicPol/DPP/courts (coordinate with existing request statuses; no duplicates).

**Overall status:** `SEARCHED — NOT LOCATED` (primary package and components). Reported existence in S009 is preserved but not treated as recovery.
""")

w('EXTRADITION_PACKAGE_RECOVERY_SUMMARY.md', f"""# Extradition Package Recovery Summary
{hdr}
- **Target:** ~400-page AU package (9 July 1993), AU police officer affidavit, AU solicitor affidavit, exhibits, transmission/authentication records.
- **Recovered/inspected:** S009 opinion text only (secondary, not PACER-certified) describing presentation of ~400 pages.
- **Actual package/components:** **None recovered/inspected** (`SEARCHED — NOT LOCATED`).
- **Key constraints:** No PACER/SDNY/NARA/agency file access; affiant identities unknown; exhibit index absent.
- **Drafts prepared (unsent):** SDNY court file request, DOJ FOIA draft, State Department request draft.
- **Full details:** `400_PAGE_PACKAGE_RECOVERY_REPORT.md`, `EXTRADITION_DOCUMENT_TIMELINE.csv`, `EXTRADITION_EXHIBIT_RECOVERY_REGISTER.csv`.
""")

w('PETER_KIBBY_STATEMENT_RECOVERY.md', f"""# Peter Kibby Statement Recovery
{hdr}## Claim/lead
Lex de Man testified (Victorian Parliament Family and Community Development Committee, 20 Oct 2025, S011 transcript extract pp.4,7) that Peter Kibby defected c.1990, was identified as a weak link after ~4-5 months, was arrested/charged with perjury in Camperdown, cooperated with an undertaking of character evidence, and: *“I sat with him for three months, and 365 pages later, giving a handwritten statement, we were able to charge Anne and William with perjury on documents.”*

## Evidence inspected
| Source | What it establishes | Limitation |
|---|---|---|
| S011 / `data/phase17/S011_transcript_extracted.json` (pp.4,7) | Testimony asserts ~365-page handwritten statement, ~3 months, cooperation context, and use to charge AHB/William with perjury on documents | Testimony is not the statement; no original document inspected |
| S016 *Kibby v Registrar of Titles* [1998] VSC 148 (extracted text) | Kibby’s roles in association/property context; references membership Exhibit 10 (30 July 1994) | Civil proceeding; does not establish perjury outcome or recover the 365-page statement |
| Phase 17/15 registers | Prior identification of this as unrecovered critical document | No new recovery |

## Recovery status
- **Original handwritten statement:** `SEARCHED — NOT LOCATED`
- **Signed/witnessed copy, typed copy, annexures/attachments:** `SEARCHED — NOT LOCATED`
- **Exhibit registration / brief of evidence entry / disclosure record:** `SEARCHED — NOT LOCATED` / `NOT YET INVESTIGATED`
- **Use in extradition package/proceedings:** `SEARCHED — NOT LOCATED` (S009 does not identify solicitor affiant as Kibby; do not assume)
- **Use in Victorian prosecution/public exhibition:** `NOT YET INVESTIGATED`
- **Current custody/survival:** `CUSTODIAN UNCONFIRMED` (S011 p.7 refers generally to >40,000 pages filed at state archives after collection, but specific inclusion of Kibby statement is unverified)

## Possible custodians
Victoria Police (Operation Forest/Historical Records/FOI), PROV/state archives, OPP/DPP prosecution files, Victorian court registries/archives, possible AGD/extradition compilation traces (speculative, unconfirmed).

## Gaps
Exact date; confirmation of 365 pages/handwriting throughout; signatures/witnessing; attachments; exhibit number; copies/distribution; provenance; relationship to extradition affidavit(s); perjury charge outcomes and any professional discipline records.

## Draft (unsent)
See `VICTORIA_POLICE_KIBBY_REQUEST_DRAFT.md` and `TASKFORCE_RECORDS_REQUEST_DRAFT.md`. No request sent.
""")

w('KIBBY_MEMBERSHIP_LIST_RECOVERY.md', f"""# Kibby / Membership List Recovery
{hdr}## Findings
- **S016 [1998] VSC 148** (inspected extracted text) refers to evidence of a **“list of members as at 30 July 1994 (Exhibit 10)”** and to witness James Roland Buchanan stating the “vast majority” on that list had been regular attendees since erection of the hall. This supports that a membership list existed as an exhibit in that proceeding’s evidentiary context, but the exhibit document itself was **not recovered/inspected**.
- The Phase 18 directive phrased a lead as “approximately 80% continuously since 1970.” In inspected S016 text, the formulation is **“vast majority … since erection of the hall”** (not verified as identical to 80% continuously since 1970). Treat 80%/1970 as `SEARCHED — NOT LOCATED` / unverified unless confirmed in full judgment or primary exhibit.
- S011 testimony (p.4) reports a separate **~365-page handwritten statement** by Peter Kibby. No evidence indicates this is the same document as Exhibit 10/membership list.

## Status
- Exhibit 10 / membership list: `HOLDING CONFIRMED — NOT ACCESSIBLE` as a referenced exhibit in S016 context; actual document `SEARCHED — NOT LOCATED`.
- Compiler, purpose, exact contents, inclusion of former members/children/aliases/dates, custody, and survival: unknown.

## Custodian map
See `MEMBERSHIP_LIST_CUSTODIAN_MAP.csv` and `ORIGINAL_MEMBERSHIP_LIST_INVESTIGATION.md`.
""")

w('ORIGINAL_MEMBERSHIP_LIST_INVESTIGATION.md', f"""# Original Membership List Investigation
{hdr}## Objective
Investigate existence, contents, custody, and recoverability of any original association membership list (especially pre-1994 incorporation context and Exhibit 10 referenced in *Kibby v Registrar of Titles* [1998] VSC 148).

## Evidence
- **S016**: refers to “list of members as at 30 July 1994 (Exhibit 10)”. Buchanan evidence: vast majority on list had been regular attendees since erection of hall. Court examined association incorporation/vesting issues (No. 6729 of 1996 context).
- No membership list document, image, annexure, or exhibit file recovered in workspace.

## Questions and status
| Question | Status | Notes |
|---|---|---|
| Did a list exist? | `HOLDING CONFIRMED — NOT ACCESSIBLE` (as referenced exhibit) | Existence as exhibit referenced in judgment; document not inspected. |
| Date/version(s)? | Partially known | “As at 30 July 1994” (Exhibit 10). Earlier lists unknown. |
| Compiler/purpose? | Unknown | Not established in inspected text. |
| Contents (adults, former members, children, aliases, join/leave dates)? | Unknown | No contents recovered. |
| Filed in court? custody? survives? | Unknown / `CUSTODIAN UNCONFIRMED` | Possible SCV court file 6729/1996; not accessed. |
| “~80% continuously since 1970”? | `SEARCHED — NOT LOCATED` (precise claim not verified) | Different formulation in inspected S016 text. |

## Possible custodians
Supreme Court of Victoria archives/registry (file 6729/1996), Consumer Affairs Victoria, Santiniketan Park Association Inc/trustees/successors (unconfirmed), PROV, land-title/property records (contextual only). No private individuals contacted.

## Next lawful steps
Draft court/registry/PROV/CAV records enquiries (approval required). Verify exact language in full judgment and court exhibits before relying on percentage/date continuity claims.
""")

w('OPERATION_FOREST_PRIMARY_RECORDS.md', f"""# Operation Forest Primary Records
{hdr}## Summary
Operation Forest was the Victoria Police taskforce investigation referenced in testimony and secondary sources (Drug Squad context per prior phases). **No original operational files recovered/inspected in Phase 18.**

## Timeline leads (inspected sources)
| Date/period | Lead | Source | Status |
|---|---|---|---|
| Dec 1987 | Lex de Man contacted regarding Monbulk school arson; police report taken | S011 p.3 | `SEARCHED — NOT LOCATED` |
| early 1988 | Instructed to drop as welfare issue (reported) | S011 p.4 | `SEARCHED — NOT LOCATED` |
| mid-1989 | Given ~2 weeks to write report recommending taskforce (child stealing/LSD allegations) | S011 p.4 | `SEARCHED — NOT LOCATED` |
| Dec 1989 | Operation Forest taskforce established | S011 p.4, prior phases | `SEARCHED — NOT LOCATED` |
| c.1990 | Kibby cooperation/~365-page statement (reported) | S011 pp.4,7 | `SEARCHED — NOT LOCATED` |
| 1989–c.1994 | ~4.5 years involvement; statements, warrants, seizures, liaison (leads) | S011/prior phases | `SEARCHED — NOT LOCATED` |
| end of investigation | >40,000 pages of documents and tapes filed at state archives after VicPol collection (testimony) | S011 p.7 | `CUSTODIAN UNCONFIRMED` / unverified inventory |

## Records sought (none recovered)
File numbers/registers, operational orders/running sheets, witness statements, search warrants/inventories/property receipts/seizure schedules, financial/identity/property investigation records, international correspondence, briefs/evidence compilations, exhibit schedules, final report/royal commission recommendation, and state-archives transfer inventory.

## Custodians
Victoria Police (FOI/Historical Records/Records Management), PROV, OPP/DPP, courts. **VicPol FOI acknowledgement 2026-11-16** recorded delays (existing status preserved; no duplicate request).

## Outputs
See `OPERATION_FOREST_FILE_INDEX.csv`, `OPERATION_FOREST_EVIDENCE_MAP.md`, `1989_DE_MAN_REPORT_RECOVERY.md`, `TASKFORCE_RECORDS_REQUEST_DRAFT.md`.
""")

w('OPERATION_FOREST_EVIDENCE_MAP.md', f"""# Operation Forest Evidence Map
{hdr}
```
S011 testimony / prior leads
  ├─ 1987 Monbulk contact -> initial police reports [NOT LOCATED]
  ├─ 1988 welfare-drop instruction [NOT LOCATED]
  ├─ mid-1989 de Man report recommending taskforce [NOT LOCATED]
  ├─ Dec 1989 Operation Forest established [NOT LOCATED]
  ├─ ~1990 Kibby cooperation / ~365-page handwritten statement [NOT LOCATED]
  ├─ 1989-1994 operational records (orders, statements, warrants, inventories) [NOT LOCATED]
  ├─ International/AU agency liaison [NOT LOCATED]
  ├─ Extradition-related evidence compilation/use [NOT LOCATED; package itself not recovered]
  └─ End of investigation: >40,000 pages/tapes filed at state archives (claimed) [CUSTODIAN UNCONFIRMED]
       ├─ Victoria Police collection/transfer records [NOT LOCATED]
       └─ PROV/state archives series/inventory/VPRS? [NOT YET IDENTIFIED]
```
All nodes represent leads or reported materials unless independently recovered and inspected.
""")

w('1989_DE_MAN_REPORT_RECOVERY.md', f"""# 1989 Lex de Man Report Recovery
{hdr}## Lead
- **S011 (Lex de Man testimony, p.4):** In mid-1989 given two weeks to write a report about thoughts on the cult and what Victoria Police should do; recommended a taskforce because of allegations of child stealing and administration of LSD to children. Taskforce established December 1989.
- **S006 (secondary press kit timeline):** states “about June” 1989 report submitted (treat as secondary lead only).

## Status: `SEARCHED — NOT LOCATED`
No report document, draft, memorandum, file registration, addressee list, attachment, or archival reference recovered.

## Unknowns
Exact date, author signature/form, addressees/chain of command, registration/file number, whether draft/final/multiple versions exist, attachments/annexures, distribution, and current location.

## Possible custodians
Victoria Police records, PROV transferred records, government/ministerial correspondence archives (if applicable). Draft request: `TASKFORCE_RECORDS_REQUEST_DRAFT.md`.
""")

w('1987_RAID_PRIMARY_RECORD_RECOVERY.md', f"""# 1987 Lake Eildon Raid Primary Record Recovery
{hdr}## Known/reported leads (evidence-bounded)
- **Date reported:** 14 August 1987 (S006 press kit, secondary) at Kai Lama / Lake Eildon / Taylor Bay Rd context (S011 testimony).
- **Action reported:** joint Victoria Police and federal police/Community Services raid/rescue (S011, S006; prior phases).
- **Count discrepancy:** S006 reports **six** children rescued; S001 reports **seven** removed. Discrepancy remains unresolved; do not infer missing record or dishonesty.

## Records sought and status
| Record type | Status |
|---|---|
| Warrants/authorities | `SEARCHED — NOT LOCATED` |
| Operational orders/running sheets | `SEARCHED — NOT LOCATED` |
| Search inventories/seizure schedules/property receipts | `SEARCHED — NOT LOCATED` |
| Child removal/custody/placement records | `SEARCHED — NOT LOCATED` |
| Witness statements/interviews | `SEARCHED — NOT LOCATED` |
| Medical/psychological assessments | `SEARCHED — NOT LOCATED` |
| Photographs/evidence registers | `SEARCHED — NOT LOCATED` |
| Inter-agency correspondence | `SEARCHED — NOT LOCATED` |

## Constraints
Child protection and welfare records are likely restricted; no restricted records accessed. No verified identities of removed children established from primary records in Phase 18.

## Outputs
`RAID_DOCUMENT_INDEX.csv`, `CHILD_REMOVAL_SEQUENCE_RECONSTRUCTION.md`, `RAID_RECORDS_REQUEST_DRAFT.md`.
""")

w('CHILD_REMOVAL_SEQUENCE_RECONSTRUCTION.md', f"""# Child Removal Sequence Reconstruction (1987 Raid)
{hdr}## Reconstructed sequence (reported only — not primary-confirmed)
1. **Pre-raid context:** Allegations and investigations preceded August 1987 action (timeline leads in S001/S006/S011; details not fully evidenced by recovered primaries).
2. **14 Aug 1987 (reported):** Joint raid/rescue at Kai Lama/Lake Eildon area (Taylor Bay Rd referenced in S011). Exact operational sequence unknown.
3. **Children removed/rescued:** Reported as six (S006) or seven (S001). Names/ages/identities and legal basis for each removal **not established from primary records**.
4. **Immediate custody/placement/medical assessment:** **Not documented** in recovered sources.
5. **Subsequent investigations/proceedings:** Operation Forest and later matters followed, but linkage of specific removal records to later files is **not established**.

## Evidentiary note
This is a **lead reconstruction from secondary/testimony sources only**. No running sheet, warrant return, removal order, or placement record has been recovered to confirm sequence, count, or identities.
""")

w('CHILD_PROTECTION_ARCHIVAL_MAP.md', f"""# Child Protection Archival Map
{hdr}## Record types sought
Protective intervention records, child removal/custody documentation, placement/foster/guardianship records, welfare assessments, medical/psychological referrals, inter-agency correspondence, court orders relating to children, and follow-up case files.

## Likely custodians (unconfirmed holdings)
| Custodian | Jurisdiction | Notes |
|---|---|---|
| Department of Families, Fairness and Housing (and predecessors, e.g. Community Services Victoria) | Victoria | Primary child welfare custody likely; strict privacy/access controls |
| Children’s Court / relevant courts | Victoria | Orders/removal authorities if any; access restricted |
| Public Record Office Victoria | Victoria | Possible transferred historical records subject to closure/access rules |
| Victoria Police | Victoria | Operational/statement records intersecting welfare action |
| Health/medical providers/archives (if identifiable) | Victoria | Highly restricted; no direct access |

## Status
`SEARCHED — NOT LOCATED` / restricted. No child protection records accessed or recovered in Phase 18. No sensitive survivor information exposed.
""")

w('FINANCIAL_STRUCTURE_RECONSTRUCTION.md', f"""# Financial Structure Reconstruction
{hdr}## Evidence-bounded observations
- **S011 (testimony):** Lex de Man estimated “about 500 members” at the height (testimony/estimate, not audited count).
- **S016 (1998 VSC 148):** describes association/committee arrangements in dispute; refers to a bank account in the name of Santiniketan Park Association, signatories (Johnson/Lugton; plaintiff later treasurer and signatory), and weekly meeting donations/contributions used for acquisition, conservation and improvement of the Ferny Creek land. Does not establish a uniform 10% income rule.
- **S011/S006/leads:** Newhaven and property links reported; no primary financial records recovered.
- **Reported 10% income contribution:** **No primary record found in inspected workspace sources** substantiating a 10% rule, amount, payer list, or collection mechanism. Treat as `unsubstantiated in inspected sources`.

## Reconstructed elements (limited)
| Element | Evidence | Status |
|---|---|---|
| Meeting donations/contributions to association | S016 | Reported in judgment evidence context |
| Association bank account/signatories/treasurer role | S016 | Reported in judgment context |
| Membership size (~500) | S011 testimony | Estimate only |
| Systematic 10% member income contributions | Not found in inspected sources | `SEARCHED — NOT LOCATED` / unsubstantiated |
| Kibby banking control | Role as treasurer/signatory in period(s) per S016 | Partial; not “complete financial control” proven |
| Property/company financial flows | Leads only | `SEARCHED — NOT LOCATED` |

## No primary financial records recovered
Bank statements, ledgers, contribution schedules, receipts, audited accounts, trust deeds, loan documents, and tax/ASIC records not obtained.
""")

w('FINANCIAL_EVIDENCE_GAPS.md', f"""# Financial Evidence Gaps
{hdr}
| Gap | Why material | Status | Potential sources |
|---|---|---|---|
| 10% income contribution rule/collection records | Central financial claim; currently unsubstantiated in inspected sources | `SEARCHED — NOT LOCATED` | Association/company records, bank statements, witness statements, court exhibits, Operation Forest financial investigation files |
| Member payment/contribution lists | Could support network/obligation claims | `SEARCHED — NOT LOCATED` | Same; membership/committee records |
| Association/company bank statements and signatory history | Provenance of funds and control | `SEARCHED — NOT LOCATED` | Banks/archives (subject to law), exhibits, DPP/VicPol files |
| Property acquisition funding and trust structures | Ownership/control reconstruction | `SEARCHED — NOT LOCATED` | Land titles, trust deeds, solicitor files, court exhibits |
| Newhaven financial/ownership links | Institutional relationship claims | `SEARCHED — NOT LOCATED` | Corporate/land/health/foundation records |
| International transfers/assets | Cross-border claims | `NOT YET INVESTIGATED` | Financial intelligence/court records (restricted) |
""")

w('NEW_HAVEN_PRIMARY_RECORDS.md', f"""# New Haven Primary Records
{hdr}## Leads (inspected workspace)
- **S011 transcript:** references Newhaven private psychiatric hospital in Kew as a context for recruitment/treatment allegations (including administration of LSD by psychiatrists John Mackay and Howard Whitaker, described as licensed in testimony) and mentions Anne Hamilton-Byrne as director (also a press-kit lead). These are testimony/reported leads; no clinical or institutional primary records recovered.
- No presumption of wrongdoing by named professionals or institutions beyond what primary records establish.

## Records sought (not recovered)
Ownership and operating entity records, registration/licensing files, directors/trustees, foundation/charitable records, property/title records, staff/administrative records, financial relationship records, and any formal role/appointment documentation for Hamilton-Byrne.

## Status
`SEARCHED — NOT LOCATED` in workspace; primary institutional records not accessed. Possible custodians: hospital/foundation successor archives (if any), health regulators/archives, land titles, corporate registries, PROV, court/prosecution exhibits (unconfirmed).
""")

w('NEW_ZEALAND_RECORD_RECOVERY.md', f"""# New Zealand Record Recovery
{hdr}## Allegation/lead (unresolved)
Prior phases and Phase 15 intake reference alleged false registration of triplets in New Zealand (Sarah Dominique, James Peter, Lyndon Edward; registration date 16 Nov 1970 alleged) and use of false statutory declarations/affidavits (c.1984 alleged), connected to Victorian proceedings including *Re Anne Hamilton-Byrne and Others* [1995] 1 VR 129 (full text not retrieved in-session).

## Sought records and status
| Record | Status | Custodian (possible) |
|---|---|---|
| NZ birth registration entries/certificates | `SEARCHED — NOT LOCATED` | NZ DIA/BDM, Archives NZ |
| Statutory declarations/affidavits (Oaths and Declarations Act 1957 context alleged) | `SEARCHED — NOT LOCATED` | NZ agencies/courts; AU prosecution/extradition files |
| Registrar-General correspondence/amendments | `NOT YET INVESTIGATED` | NZ DIA/BDM |
| NZ police/court files | `SEARCHED — NOT LOCATED` | NZ Police/courts/archives |
| Victorian prosecution/court files and 1 VR 129 full text | `SEARCHED — NOT LOCATED` | Vic courts, DPP, AustLII/law libraries |

## Constraints
Privacy and access eligibility restrictions apply in NZ and Australia. No restricted records accessed. No charges/outcomes should be inferred beyond recovered primary records.

## Drafts
See `NZ_ARCHIVAL_REQUEST_DRAFTS.md` (unsent, review-only).
""")

w('INTERNATIONAL_RECORDS_RECOVERY.md', f"""# International Records Recovery
{hdr}## Scope
Reported links/communities in Australia, USA, UK, New Zealand, Venezuela, Italy, Argentina, Spain, Norway, Peru, France, Belgium, Sweden (and related leads). Phase 18 treated these as **leads requiring verification**, not established branch structure.

## Status
`NOT YET INVESTIGATED` to primary-record standard for most overseas locations. No primary overseas records recovered.

## Key cautions
- Do not assume same-name groups were controlled by The Family.
- Do not claim direct leader control, regular meetings, child placements, or police/court intervention without jurisdiction-specific primary records.
- Argentine interventions/cases (reported 1993 in prior leads) must be investigated carefully and may complicate allegations; no original records verified in-session.

See `INTERNATIONAL_NETWORK_EVIDENCE_MAP.md` and `OVERSEAS_INVESTIGATION_REGISTER.csv`.
""")

w('INTERNATIONAL_NETWORK_EVIDENCE_MAP.md', f"""# International Network Evidence Map
{hdr}
```
Reported international leads (NOT established as controlled network)
  ├─ Australia (core) — partial documented proceedings/sources; many primaries NOT LOCATED
  ├─ United States — extradition opinion captured (secondary); NY/Hawaii property leads NOT LOCATED
  ├─ United Kingdom — property/contact leads NOT YET INVESTIGATED
  ├─ New Zealand — triplet registration/prosecution leads NOT LOCATED (primaries)
  ├─ Argentina — reported interventions/cases NOT YET INVESTIGATED (may complicate allegations)
  └─ Venezuela/Italy/Spain/Norway/Peru/France/Belgium/Sweden — leads NOT YET INVESTIGATED

Each edge requires verification of: legal name, location, years, leaders, Melbourne relationship,
police/court intervention, children linked, and primary records.
```
""")

w('POLICE_RECORDS_NEGATIVE_SEARCH_REGISTER.md', f"""# Police Records Negative Search Register
{hdr}
| Target | Searched (Phase 18) | Result | Notes |
|---|---|---|---|
| Operation Forest operational files/file numbers/registers | S011, Phase 17/15 registers, workspace | `SEARCHED — NOT LOCATED` | VicPol FOI ack 2026-11-16 exists (not confirmation). |
| 1989 Lex de Man taskforce report | S011, S006, workspace | `SEARCHED — NOT LOCATED` | Date/file no. unknown. |
| 1987 raid warrants/inventories/running sheets/removal records | S001,S006,S011, Phase 17 | `SEARCHED — NOT LOCATED` | Primary records not accessed. |
| Kibby 365-page statement in police/prosecution custody | S011, workspace | `SEARCHED — NOT LOCATED` | Testimony lead only. |
| 40,000-page transfer inventory/VPRS reference | S011 p.7, workspace | `SEARCHED — NOT LOCATED` / `CUSTODIAN UNCONFIRMED` | Filing at state archives claimed in testimony, unverified. |

No negative result should be read as proof records do not exist or were destroyed.
""")

# Draft requests (all unsent)
w('SDNY_COURT_FILE_REQUEST_DRAFT.md', f"""# DRAFT — SDNY Court File Records Request (NOT SENT)
{hdr}**Status:** DRAFT ONLY. Do not send, submit, post, pay fees, or make commitments without explicit human + trusted-adult approval.

**To (verify current):** U.S. District Court, Southern District of New York — Clerk’s Office / Records Management Unit (verify address, email, and procedure at https://nysd.uscourts.gov/programs/records before use)

**Subject:** Records inquiry/request — *Matter of Extradition of Anne Hamilton-Byrne and William Hamilton-Byrne* (S.D.N.Y. 1993, No. 93 Cr Misc 1 (VLB))

Dear Records Officer,

I am seeking information on the existence, location, access pathway, and copy procedures for judicial records relating to:
- *Matter of Extradition of Hamilton-Byrne*, 831 F. Supp. 287 (S.D.N.Y. 1993)
- Court No. 93 Cr Misc 1 (VLB) (as cited in opinion)
- Magistrate Judge Mark D. Fox (bail/probable cause proceedings, June–July 1993, as reported)
- District Judge Vincent L. Broderick (bail review, 23 June and 8 September 1993, as reported)

If available and releasable, I request guidance on obtaining: docket/case index, complaint, arrest/warrant materials, bail filings/orders, certification of extraditability records, surrender/commitment records (if any in file), exhibit/filing index, and any materials described in the 8 September 1993 memorandum as approximately 400 pages furnished by the Australian Government on 9 July 1993 (including affidavits by an Australian police officer and an Australian solicitor and attached exhibits), to the extent such materials are part of the court file or otherwise accessible through court records channels.

I understand some materials may be sealed, transferred to NARA/FRC, restricted, or unavailable. If records have been transferred, please advise the accession/transfer reference and the appropriate NARA/FRC contact.

This request is for historical research. I am not alleging the contents of unrecovered materials.

Sincerely,  
[NAME — to be completed by requester]  
[CONTACT DETAILS — to be completed by requester]
""")

w('US_DOJ_FOIA_DRAFT.md', f"""# DRAFT — US DOJ FOIA Request (NOT SENT)
{hdr}**Status:** DRAFT ONLY. Verify correct component(s), portal, and fees before any submission. No submission without explicit human + trusted-adult approval.

**Potential components (verify):** DOJ Office of International Affairs (OIA), U.S. Attorney’s Office SDNY, other relevant DOJ components as appropriate. Use FOIA.gov / component FOIA pages to confirm current process.

**Subject (draft):** FOIA request — extradition records re Anne Hamilton-Byrne and William Hamilton-Byrne (S.D.N.Y. 1993, 93 Cr Misc 1 (VLB))

I request copies of records (to the extent releasable) concerning the extradition proceedings and related executive communications involving Anne Hamilton-Byrne and William Hamilton-Byrne, including *Matter of Extradition of Hamilton-Byrne*, 831 F. Supp. 287 (S.D.N.Y. 1993), complaint filed on or about 3 June 1993, and materials furnished by the Australian Government and presented on or about 9 July 1993 (described in the opinion as approximately 400 pages including affidavits by an Australian police officer and an Australian solicitor with exhibits). I also request any indices, transmittal/certification correspondence, and records identifying where associated files are held or transferred.

I understand judicial court records may be maintained by the court/NARA rather than under FOIA, and that records may be exempt, withheld, or require referral. Please process segregable portions as appropriate.

[Requester identity, contact, fee category/waiver request, and certification to be completed at time of approved submission.]
""")

w('US_STATE_DEPARTMENT_REQUEST_DRAFT.md', f"""# DRAFT — US Department of State Request (NOT SENT)
{hdr}**Status:** DRAFT ONLY. Verify current FOIA/request channel and requirements before use. No submission without explicit human + trusted-adult approval.

**Subject (draft):** FOIA/request — extradition/diplomatic transmission records re Anne Hamilton-Byrne and William Hamilton-Byrne (1993)

I request records concerning diplomatic notes, transmission/certification, and correspondence relating to the extradition of Anne Hamilton-Byrne and William Hamilton-Byrne from the United States to Australia in 1993, including materials associated with *Matter of Extradition of Hamilton-Byrne*, 831 F. Supp. 287 (S.D.N.Y. 1993), No. 93 Cr Misc 1 (VLB), and any Australian Government materials transmitted in support of extradition/provisional arrest (including records related to materials described as presented 9 July 1993).

I seek releasable records, file indices, and transfer/retention information. I understand records may be exempt, referred, or located in other agencies.

[Requester details, date range (suggest 1992–1995), and fee/expedited treatment statements to be completed at time of approved submission.]
""")

w('TASKFORCE_RECORDS_REQUEST_DRAFT.md', f"""# DRAFT — Operation Forest / Taskforce Records Request (NOT SENT)
{hdr}**Status:** DRAFT ONLY. Coordinate with existing Victoria Police FOI acknowledgement (2026-11-16) and PROV148202 (submitted 2026-11-16). Do not duplicate. No submission without explicit human + trusted-adult approval.

**To (verify):** Victoria Police — Freedom of Information / Historical Records / Records Management (as appropriate)

**Subject (draft):** Historical records inquiry — Operation Forest taskforce, 1989 Lex de Man report, and associated evidence files (1987–1995)

I seek access information and, where lawfully releasable, copies/indexes of records relating to:
- 1989 report by then Detective Sergeant Lex de Man recommending establishment of a taskforce concerning allegations involving “The Family”/Santiniketan Park Association (reported mid-1989 in parliamentary testimony, 20 Oct 2025)
- Establishment and operation of Operation Forest (reported Dec 1989–c.1994), including file/register numbers, operational orders, running sheets, briefs, exhibit/evidence registers, and final report/recommendations
- Records associated with Lex de Man’s testimony that original briefs and later a large volume of documents/tapes (reported as >40,000 pages) were filed at state archives after Victoria Police collection (if held or transferred), including transfer/consignment inventories
- Any records cross-referenced to the 1993 extradition of Anne and William Hamilton-Byrne and related Victorian investigations

I understand records may be restricted, exempt, transferred to PROV, or not held. I request advice on the correct pathway, identifiers, and any existing access determinations.

[Requester details to be completed.]
""")

w('RAID_RECORDS_REQUEST_DRAFT.md', f"""# DRAFT — 1987 Lake Eildon Raid Records Request (NOT SENT)
{hdr}**Status:** DRAFT ONLY. Coordinate with existing Victoria Police/PROV request statuses. No submission without explicit human + trusted-adult approval.

**To (verify):** Victoria Police / relevant child welfare records authority / PROV (pathway to be confirmed)

**Subject (draft):** Historical records inquiry — 14 August 1987 operation at Kai Lama/Lake Eildon (reported)

I seek information on the existence, custody, and lawful access pathway for records relating to the reported 14 August 1987 joint operation at Kai Lama/Lake Eildon (Taylor Bay Rd context), including: warrants/authorities, operational orders/running sheets, search inventories/property receipts, evidence registers/photographs, inter-agency correspondence, and (subject to strict privacy/child welfare restrictions) any non-identifying indexes or access pathways for removal/custody/placement records.

I understand child welfare records are highly restricted and may not be releasable. I do not seek identifying information about children or survivors through improper channels.

[Requester details to be completed.]
""")

w('VICTORIA_POLICE_KIBBY_REQUEST_DRAFT.md', f"""# DRAFT — Victoria Police Records Inquiry re Peter Kibby Statement (NOT SENT)
{hdr}**Status:** DRAFT ONLY. Coordinate with existing Victoria Police FOI acknowledgement (2026-11-16). No submission without explicit human + trusted-adult approval.

**To (verify):** Victoria Police — Freedom of Information / Historical Records

**Subject (draft):** Historical records inquiry — Peter Thomas Kibby statement and related Operation Forest/extradition records

I seek information on records relating to a handwritten statement reportedly provided by Peter Thomas Kibby in connection with Operation Forest and subsequent perjury-related proceedings (reported in parliamentary testimony by Lex de Man, 20 Oct 2025, as approximately 365 pages prepared over ~3 months, c.1990 context). If held or traceable, I request guidance on: record identifiers, exhibit/brief registration, attachments/annexures, copying/disclosure records, transfer to PROV/courts/DPP, and lawful access pathways.

I also seek related file indexes for any perjury-related investigation materials, arrest/charge records, and use of such material in extradition or prosecution processes, to the extent lawfully accessible.

I am not asserting the identity of any affiant in the 1993 U.S. extradition proceedings and request that records be identified by their actual provenance.

[Requester details to be completed.]
""")

w('NZ_ARCHIVAL_REQUEST_DRAFTS.md', f"""# DRAFT — New Zealand Archival/Court Request Notes (NOT SENT)
{hdr}**Status:** DRAFT ONLY. Eligibility, identity verification, privacy restrictions, and fees may apply. No submission without explicit human + trusted-adult approval.

## 1) NZ Department of Internal Affairs / Births, Deaths and Marriages (verify portal)
**Purpose:** lawful access pathway inquiry for historical registration records/corrections relating to alleged 16 Nov 1970 triplet registrations (Sarah Dominique, James Peter, Lyndon Edward) and any associated statutory declarations/administrative records, subject to eligibility and privacy law.
**Draft text:** Request confirmation of lawful search/access options, required evidence of eligibility, and whether non-certifying historical/index information is available without breaching restrictions.

## 2) Archives New Zealand Te Rua Mahara o te Kāwanatanga (verify)
**Purpose:** catalogue/access inquiry for transferred government/court/police records relating to the above matter and any 1984 declaration/correction correspondence (if held and accessible).
**Draft text:** Ask for series/item identification guidance and access status; do not assume open access.

## 3) NZ Courts / Police (verify)
**Purpose:** identify whether any investigation/court records exist and the lawful access pathway.
**Draft text:** General inquiry only; expect restriction/refusal where privacy or third-party information applies.

## 4) Victorian courts/DPP (cross-reference, verify)
**Purpose:** access pathway for files related to *Re Anne Hamilton-Byrne and Others* [1995] 1 VR 129 and underlying presentment/exhibit materials (full text not retrieved in-session).

**Note:** Do not state as fact that registrations were false except as alleged in sourced proceedings; seek primary records.
""")

w('REQUESTS_READY_FOR_USER_APPROVAL.md', f"""# Requests Ready for User Approval (Phase 18)
{hdr}**None sent. None duplicated.** All items below are draft/review artifacts only.

| Draft | Purpose | Existing related status — do not duplicate | Approval gate before any action |
|---|---|---|---|
| `SDNY_COURT_FILE_REQUEST_DRAFT.md` | SDNY court file/index/exhibits for 93 Cr Misc 1 (VLB) | `PDR002` in `data/primary_document_requests.csv` is draft; prior user reported drafting/posting not confirmed — verify before acting | Explicit human + trusted-adult approval; verify current SDNY procedure/address/fees |
| `US_DOJ_FOIA_DRAFT.md` | DOJ OIA/USAO SDNY executive extradition records | No known prior submission in registers | Same + verify correct component/portal/identity/fee requirements |
| `US_STATE_DEPARTMENT_REQUEST_DRAFT.md` | State Dept transmission/diplomatic records | No known prior submission in registers | Same |
| `TASKFORCE_RECORDS_REQUEST_DRAFT.md` | Operation Forest files, 1989 report, archive transfer inventory | VicPol FOI acknowledgement 2026-11-16 (processing delays); PROV148202 submitted 2026-11-16 — coordinate, do not duplicate | Same + confirm pathway/identifiers |
| `RAID_RECORDS_REQUEST_DRAFT.md` | 1987 raid operational/custody access pathways | Coordinate with existing VicPol/PROV statuses | Same + child welfare/privacy restrictions |
| `VICTORIA_POLICE_KIBBY_REQUEST_DRAFT.md` | Kibby statement/exhibit/provenance records | Coordinate with existing VicPol FOI | Same |
| `NZ_ARCHIVAL_REQUEST_DRAFTS.md` | NZ BDM/Archives/court access pathways | No known NZ submission in registers | Same + eligibility/privacy checks |

**Already submitted/sent (preserve):** NAA previously sent; PROV148202 submitted 2026-11-16. **Draft-only existing:** William/UK custodian drafts.
""")

print('reports part1 done')
