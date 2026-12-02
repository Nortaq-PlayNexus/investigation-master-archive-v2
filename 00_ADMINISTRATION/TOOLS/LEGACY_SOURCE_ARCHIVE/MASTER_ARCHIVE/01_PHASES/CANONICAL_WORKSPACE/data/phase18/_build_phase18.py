import os, csv

base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
p18=os.path.join(base,"reports","phase18")
d18=os.path.join(base,"data","phase18")
today="2026-11-16"

def w(path,content):
    os.makedirs(os.path.dirname(path),exist_ok=True)
    with open(path,'w',encoding='utf-8',newline='\n') as f: f.write(content)

def wcsv(path,headers,rows):
    os.makedirs(os.path.dirname(path),exist_ok=True)
    with open(path,'w',encoding='utf-8',newline='') as f:
        wr=csv.writer(f); wr.writerow(headers)
        for r in rows: wr.writerow(r)

agent_summaries = [
("01","US 400-page extradition package","Reviewed S009 (*Matter of Extradition of Hamilton-Byrne*, 831 F. Supp. 287 (S.D.N.Y. 1993), secondary capture) and Phase 14/15/17 registers. S009 states ~400 pages of Australian Government material were presented 9 July 1993 including affidavits by an Australian police officer and an Australian solicitor with numerous exhibits. No package, affidavits, exhibit index/schedule, or underlying court file recovered/inspected in workspace. Custodians mapped (SDNY Records, NARA, DOJ OIA/USAO SDNY, State, AGD, VicPol, DPP, NAA).","400_PAGE_PACKAGE_RECOVERY_REPORT.md; EXTRADITION_DOCUMENT_TIMELINE.csv; EXTRADITION_EXHIBIT_RECOVERY_REGISTER.csv","SEARCHED — NOT LOCATED (reported in opinion; not recovered). No authenticated PACER/SDNY/NARA access."),
("02","SDNY court file and NARA","Distinguished judicial court file (SDNY clerk/records/FRC transfer) from executive FOIA records. Case identifiers: No. 93 Cr Misc 1 (VLB), Mag. Judge Fox, Dist. Judge Broderick (per S009). No docket, file index, transfer/disposal record, or holding confirmation obtained. Prior notes referenced SDNY records page but not independently re-verified this phase. Draft request prepared (not sent).","SDNY_COURT_FILE_REQUEST_DRAFT.md; 400_PAGE_PACKAGE_RECOVERY_REPORT.md","CUSTODIAN UNCONFIRMED (holding not confirmed) / SEARCHED — NOT LOCATED for actual file."),
("03","US DOJ and State Department records","Mapped executive channels: DOJ Office of International Affairs, USAO SDNY, Department of State (diplomatic/extradition correspondence). Federal court judicial records are not FOIA records; pathways separated. No confirmation of holdings; no requests sent. Draft FOIA/request letters prepared for review only.","US_DOJ_FOIA_DRAFT.md; US_STATE_DEPARTMENT_REQUEST_DRAFT.md","No submissions. Portals/contacts must be verified at time of use."),
("04","Peter Kibby handwritten statement","Inspected S011 transcript extract (20 Oct 2025, pp.4,7): Lex de Man testified Kibby defected c.1990, identified as weak link after ~4-5 months, arrested/charged with perjury in Camperdown, cooperated with undertaking of character evidence; 'I sat with him for three months, and 365 pages later, giving a handwritten statement, we were able to charge Anne and William with perjury on documents.' Exact date, formal status, attachments, copies/distribution, use in extradition/prosecution/public exhibition, and custody not established. S016 civil judgment does not establish perjury outcome.","PETER_KIBBY_STATEMENT_RECOVERY.md; KIBBY_DOCUMENT_CROSS_REFERENCE.csv; KIBBY_EVIDENCE_GAP_REGISTER.csv; VICTORIA_POLICE_KIBBY_REQUEST_DRAFT.md","SEARCHED — NOT LOCATED (testimony lead requiring primary corroboration)."),
("05","Original membership list","Inspected S016 [1998] VSC 148 (extracted text): evidence referred to 'list of members as at 30 July 1994 (Exhibit 10)' and witness James Roland Buchanan said the 'vast majority' on that list had been regular attendees since erection of the hall. Judgment in inspected extract does not state 'approximately 80% continuously since 1970' in that formulation. Compiler, exact purpose, inclusion of former members/children/aliases/dates, filing/custody/survival not established. Possible custodians: Supreme Court of Victoria court file No. 6729 of 1996, Consumer Affairs Victoria, Santiniketan Park Association Inc/trustees/solicitors, PROV, land-title/property records. No list recovered.","ORIGINAL_MEMBERSHIP_LIST_INVESTIGATION.md; KIBBY_MEMBERSHIP_LIST_RECOVERY.md; MEMBERSHIP_LIST_CUSTODIAN_MAP.csv; ASSOCIATION_MEMBERSHIP_TIMELINE.csv","HOLDING CONFIRMED — NOT ACCESSIBLE (as referenced exhibit in judgment) / SEARCHED — NOT LOCATED (document not recovered). 80%/1970 figure treated as unverified lead."),
("06","Operation Forest police files","Mapped timeline leads: Dec 1987 Monbulk arson contact; early 1988 instructed to drop (welfare, per testimony); mid-1989 ~2 weeks to write report recommending taskforce; Dec 1989 Operation Forest established (Drug Squad context per prior phases); ~4.5 years involvement. S011 p.7: Lex de Man testified 'over 40,000 pages of documents and tapes' filed at state archives after VicPol collection. No operational files, file numbers/registers, warrants, inventories, running sheets, statements, exhibit schedules, or confirmed archival inventory recovered. VicPol FOI acknowledgement 2026-11-16 recorded (no confirmation of holdings).","OPERATION_FOREST_PRIMARY_RECORDS.md; OPERATION_FOREST_FILE_INDEX.csv; OPERATION_FOREST_EVIDENCE_MAP.md; TASKFORCE_RECORDS_REQUEST_DRAFT.md; POLICE_RECORDS_NEGATIVE_SEARCH_REGISTER.md","SEARCHED — NOT LOCATED. Restricted records; holdings not confirmed."),
("07","1989 Lex de Man report","S011 testimony (p.4): in mid-1989 given two weeks to write report about thoughts on cult and what VicPol should do; recommended taskforce because of allegations of child stealing and administration of LSD to children; taskforce established Dec 1989. Exact date, addressees, registration/file number, draft/final status, attachments, and current location not established. S006 press kit states 'about June' 1989 (secondary). Report not located.","1989_DE_MAN_REPORT_RECOVERY.md; OPERATION_FOREST_PRIMARY_RECORDS.md","SEARCHED — NOT LOCATED. No primary report recovered."),
("08","1987 Lake Eildon raid records","Consolidated Phase 17 findings: reported 14 Aug 1987 combined police raid at Kai Lama/Lake Eildon/Taylor Bay Rd context. S006 states six rescued, S001 states seven removed; S011 refers to joint Vic/federal raid Aug 1987. No warrants, operational orders, running sheets, inventories, photographs, removal/custody/placement records, statements, medical assessments, evidence registers, or inter-agency correspondence recovered. Discrepancy unresolved; no inference of missing record or dishonesty.","1987_RAID_PRIMARY_RECORD_RECOVERY.md; RAID_DOCUMENT_INDEX.csv; CHILD_REMOVAL_SEQUENCE_RECONSTRUCTION.md; RAID_RECORDS_REQUEST_DRAFT.md","SEARCHED — NOT LOCATED. Primary records not accessed; counts/categories ambiguous."),
("09","Child protection and guardianship records","Mapped likely custodians (DFFH predecessors, courts, PROV) and record types (protective custody, placement, guardianship, welfare assessments, referrals). No records accessed; privacy/child welfare restrictions apply. Phase 17 child identity/number findings preserved (no verified complete 28-name roster).","CHILD_PROTECTION_ARCHIVAL_MAP.md; DOCUMENT_RECOVERY_REGISTER.csv","SEARCHED — NOT LOCATED / restricted; no holdings confirmed."),
("10","Financial structure and banking evidence","Reviewed workspace for evidence of reported 10% income contributions, ~500 followers, Kibby treasurer/banking/signatory roles, association contributions/meeting payments. S011 estimates ~500 members at height (testimony). S016 refers to treasurer, bank account in Santiniketan Park Association name, signatories (Johnson/Lugton; plaintiff later treasurer/signatory), weekly meeting donations/contributions used for acquisition/conservation/improvement; no 10% figure found in inspected sources. No original bank statements, contribution records, or audited financials recovered.","FINANCIAL_STRUCTURE_RECONSTRUCTION.md; FINANCIAL_EVIDENCE_GAPS.md; COMPANY_AND_ASSOCIATION_REGISTER.csv","SEARCHED — NOT LOCATED for primary records. 10% contribution claim unsubstantiated in inspected sources; ~500 members treated as estimate/testimony."),
("11","Property and land-title records","Compiled leads from S016 (Ferny Creek/Santiniketan land CT Vol 4668 Fol 495, incorporation 31 Aug 1994, vesting application 1996), S017/probates context (transcription-only, unverified), S006/S011 (Kai Lama/Lake Eildon/Taylor Bay, Kent/Catskills/Hawaii properties reported). No title searches, trust deeds, mortgages/caveats, or company/association property registers obtained in-session.","PROPERTY_OWNERSHIP_CHRONOLOGY.csv; COMPANY_AND_ASSOCIATION_REGISTER.csv","SEARCHED — NOT LOCATED (primary records). Leads only."),
("12","Newhaven hospital and foundation records","S011 describes Newhaven private psychiatric hospital in Kew as recruiting ground/context (LSD administered by psychiatrists Whitaker/Mackay, licensed per testimony) and Hamilton-Byrne as director (press kit lead). No original ownership, operating entity, directors/trustees, foundation, title, financial relationship, or administrative-role documents recovered. No presumption of wrongdoing by associated professionals.","NEW_HAVEN_PRIMARY_RECORDS.md; FINANCIAL_STRUCTURE_RECONSTRUCTION.md","SEARCHED — NOT LOCATED. Primary hospital/foundation records not located."),
("13","New Zealand birth and court records","Preserved Phase 17/prior leads: alleged false triplet registrations for Sarah Dominique, James Peter, Lyndon Edward (NZ, 16 Nov 1970 registration alleged) discussed in context of *Re Anne Hamilton-Byrne and Others* [1995] 1 VR 129 and extradition materials; no NZ declarations, registrations, affidavits, Registrar-General/police/court/correspondence/amendment records accessed. Full 1 VR 129 text not retrieved in-session. Lawful access pathways identified (NZ DIA/BDM, Archives NZ, courts/police) with privacy restrictions.","NEW_ZEALAND_RECORD_RECOVERY.md; NZ_TRIPLET_REGISTRATION_EVIDENCE.csv; NZ_ARCHIVAL_REQUEST_DRAFTS.md","SEARCHED — NOT LOCATED. No NZ primary records recovered."),
("14","International community records","Assessed reported overseas links (Venezuela, Italy, Argentina, Spain, UK, Norway, Peru, France, US, Belgium, Sweden, Australia) as leads requiring per-country verification of legal name, location, years, leaders, Melbourne relationship, police/court intervention, children, and primary records. No assumption that same-name groups were controlled by The Family. No primary overseas records recovered; Argentine interventions/cases not verified from original records in-session.","INTERNATIONAL_NETWORK_EVIDENCE_MAP.md; INTERNATIONAL_RECORDS_RECOVERY.md; OVERSEAS_INVESTIGATION_REGISTER.csv","NOT YET INVESTIGATED to primary-record standard; leads only."),
("15","Archive discovery and document recovery","Consolidated custodians, document recovery targets, negative searches, and existing request statuses (NAA sent, PROV148202 submitted 2026-11-16, SDNY PDR002 draft not posted, VicPol FOI acknowledgement 2026-11-16 with delays, William/UK drafts; no duplicates). Produced cross-phase registers and ensured drafts are review-only/unsent.","DOCUMENT_RECOVERY_REGISTER.csv; ARCHIVAL_CUSTODIAN_REGISTER.csv; NEGATIVE_SEARCH_REGISTER.md/.csv; PHASE18_AGENT_COMPLETION_MATRIX.csv; SOURCE_PROVENANCE_REGISTER.csv; RECOVERED_DOCUMENT_INVENTORY.csv; REQUESTS_READY_FOR_USER_APPROVAL.md","Access constraints prevent confirmation/recovery. No external actions taken."),
("16","Independent forensic red-team auditor","Challenged central claims: 400-page package mentioned in S009 but not recovered/filed-status unknown; Kibby 365-page statement based on testimony only (date/form/custody/use unproven); membership list Exhibit 10 referenced but not recovered and '80% since 1970' not confirmed in inspected text; 1989 report and Operation Forest files not recovered; 40,000 pages/state archives claim unverified. Downgraded holdings assumptions, separated mention from recovery, and required explicit status labels.","PHASE18_RED_TEAM_AUDIT.md; PHASE18_EXECUTIVE_SUMMARY.md; PHASE18_NEXT_ACTIONS.md","No findings upgraded without primary evidence."),
]

for aid,mission,work,outputs,status in agent_summaries:
    content = f"""# Agent {aid} — {mission}

**Date:** {today}  
**Phase:** 18  
**Status:** Completed (evidence-bounded, workspace-only)

## Mission
{mission}

## Work performed
{work}

## Sources/inputs consulted (provenance)
- Phase 17 outputs: `reports/phase17/*`, `reports/phase17/agents/agent_01..14/notes.md`, `data/phase17/S011_transcript_extracted.json`
- `sources/S009_extradition_1993.md` (secondary capture of *Matter of Extradition of Hamilton-Byrne*, 831 F. Supp. 287 (S.D.N.Y. 1993); not PACER-certified)
- `sources/S011_transcript_deMan_Shenton_2025-10-20.md` and `data/phase17/S011_transcript_extracted.json`
- `sources/S016_kibby_v_registrar_of_titles_1998.md` and `sources/extracted_text/S016_VSC148_pdf_extracted.txt`
- `data/primary_document_requests.csv`, `reports/phase14/PHASE14_ACCESS_AND_REQUEST_REGISTER.csv`, `reports/phase15/REQUEST_STATUS_REGISTER.csv`
- `reports/phase10/VICTORIA_POLICE_FOI_CORRESPONDENCE.md`

## Key outputs contributed
{outputs}

## Recovery/result status
{status}

## Limitations
- No authenticated PACER/SDNY/NARA/FRC, agency, court, archive, BDM, land, probate, or subscription/on-site access.
- No primary restricted records accessed or recovered in Phase 18.
- No external correspondence submitted/sent; no duplication of existing requests.
- Missing/not recovered/not located ≠ destroyed/non-existent/non-held.

## Duplicate-search avoidance
Focused on Phase 18 recovery targets and cross-referencing existing inspected workspace evidence; did not re-extract sources already covered by Phase 17 unless required for verification.
"""
    w(os.path.join(p18,'agents',f'agent_{aid}','REPORT.md'), content)

print('agent reports done')
