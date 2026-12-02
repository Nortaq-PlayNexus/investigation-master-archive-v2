import os, csv
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
p18=os.path.join(base,"reports","phase18")
today="2026-11-16"

def w(path,content):
    os.makedirs(os.path.dirname(path),exist_ok=True)
    with open(path,'w',encoding='utf-8',newline='\n') as f: f.write(content)

def wcsv(path,headers,rows):
    os.makedirs(os.path.dirname(path),exist_ok=True)
    with open(path,'w',encoding='utf-8',newline='') as f:
        wr=csv.writer(f); wr.writerow(headers)
        for r in rows: wr.writerow(r)

wcsv(os.path.join(p18,'EXTRADITION_DOCUMENT_TIMELINE.csv'),
['event_id','date','event','source','document_status','custodian_hypothesis','notes'],
[
['EX-01','1974','Australia–US Extradition Treaty (relevant framework; operative text not fully verified in-session)','Phase 18 legal lead; prior phases','NOT YET INVESTIGATED','Official treaty repositories/AustLII/DFAT','Verify operative text on 9 July 1993 including 1990 Protocol.'],
['EX-02','1988','Extradition Act 1988 (Cth) s40 and related provisions (lead)','Phase 18 directive','NOT YET INVESTIGATED','AustLII/official legislation','Do not assume inbound provisions apply to outbound request without confirmation.'],
['EX-03','1990/1992 (reported)','Treaty Protocol reportedly entered into force 21 Dec 1992','Prior dossier/Phase 15 (unverified)','SEARCHED — NOT LOCATED','Official treaty sources','Requires authoritative verification.'],
['EX-04','1993-03-03 (reported)','Victorian warrant issued (reported)','Prior phases (unverified)','SEARCHED — NOT LOCATED','Victorian courts/police','Primary verification required.'],
['EX-05','1993-06-03','Extradition complaint filed (as stated in S009)','S009 831 F. Supp. 287 (secondary capture)','RECOVERED AND INSPECTED (reported in opinion text only)','SDNY court file','Complaint document not recovered.'],
['EX-06','1993-06-04','Anne and William Hamilton-Byrne arrested and brought before Mag. Judge Fox (as stated)','S009','RECOVERED AND INSPECTED (reported in opinion text only)','SDNY/USMS','Arrest/warrant documents not recovered.'],
['EX-07','1993-06-16','Mag. Judge Fox memorandum/order denied motion to dismiss arrest warrant (as stated)','S009','RECOVERED AND INSPECTED (reported in opinion text only)','SDNY','Order not separately recovered.'],
['EX-08','1993-06-17','Bail initially denied (as stated)','S009','RECOVERED AND INSPECTED (reported in opinion text only)','SDNY',''],
['EX-09','1993-06-23','Judge Broderick addressed bail; supplementation indicated (as stated)','S009','RECOVERED AND INSPECTED (reported in opinion text only)','SDNY',''],
['EX-10','1993-07-07','Judge Fox set conditions for release as no sufficient affidavits submitted (as stated)','S009','RECOVERED AND INSPECTED (reported in opinion text only)','SDNY',''],
['EX-11','1993-07-09','US Attorney presented ~400 pages furnished by Australian Government incl. affidavits by Australian police officer and Australian solicitor plus numerous exhibits; bail revoked (as stated)','S009','SEARCHED — NOT LOCATED (package not recovered; existence reported in opinion)','SDNY court file; possible AGD/VicPol/DPP/DOJ copies','Central missing package. Not same as proven filed complete court record.'],
['EX-12','1993-08-02 (reported)','Certification of extraditability reportedly occurred','Prior phases (unverified)','SEARCHED — NOT LOCATED','SDNY/DOJ/State','Primary verification required.'],
['EX-13','1993-08-17 (reported)','Extradition/surrender to Australia (reported; date varies)','S006 press kit/prior leads (secondary)','SEARCHED — NOT LOCATED','DOJ/State/USMS/SDNY','Verify with primary surrender records.'],
['EX-14','1993-09-08','Broderick memorandum declined to disturb bail revocation (as reported)','S009','RECOVERED AND INSPECTED (reported in opinion text only; not PACER-certified)','SDNY',''],
])

wcsv(os.path.join(p18,'EXTRADITION_EXHIBIT_RECOVERY_REGISTER.csv'),
['item_id','document_or_exhibit','described_in','date_reported','recovery_status','custodian_unconfirmed_or_possible','evidence_notes','next_action'],
[
['EXH-01','~400-page Australian Government package presented 9 July 1993','S009 judgment','1993-07-09','SEARCHED — NOT LOCATED','SDNY Records/Clerk, NARA FRC/RG21, AGD, VicPol, DPP, DOJ OIA/USAO SDNY','Presented per opinion; not recovered/inspected.','SDNY/NARA/agency records requests (draft only, approval required).'],
['EXH-02','Affidavit by Australian police officer','S009 judgment','1993-07-09','SEARCHED — NOT LOCATED','SDNY, AGD, VicPol, DPP','Affiant identity unknown; do not guess.','Trace via court file and AU transmission/prosecution records.'],
['EXH-03','Affidavit by Australian solicitor','S009 judgment','1993-07-09','SEARCHED — NOT LOCATED','SDNY, AGD, DPP, VicPol','Affiant identity unknown; Peter Kibby must not be assumed.','Trace via original affidavit/signature/authentication records.'],
['EXH-04','Numerous attached exhibits (unspecified)','S009 judgment','1993-07-09','SEARCHED — NOT LOCATED','SDNY, AU custodians','No exhibit index/schedule recovered.','Recover exhibit index/schedules and individual exhibits.'],
['EXH-05','Original extradition complaint and supporting materials','S009 procedural history','1993-06-03','SEARCHED — NOT LOCATED','SDNY, DOJ, State','Mentioned in opinion only.','Court file/agency search.'],
['EXH-06','Arrest/bail/certification/surrender documents','S009 and prior leads','1993','SEARCHED — NOT LOCATED','SDNY, USMS, DOJ, State','Dates partially reported/unverified.','Targeted docket/file retrieval.'],
])

wcsv(os.path.join(p18,'KIBBY_DOCUMENT_CROSS_REFERENCE.csv'),
['ref_id','document_or_claim','source','date_or_context','what_is_established','what_is_not_established','cross_reference'],
[
['KDX-01','Kibby supplied handwritten statement ~365 pages after ~3 months cooperation','S011 transcript (Lex de Man testimony, 20 Oct 2025, extracted pp.4,7)','c.1990 per testimony context','Testimony reports 365 pages, handwritten, ~3 months, used to charge Anne and William with perjury on documents','Exact date, formal statement status, signature/witness, exhibit number, attachments, copies, custody, use in extradition/prosecution, public exhibition','KDX-02,KDX-03,EXH-01,OF-011'],
['KDX-02','Kibby identified as weak link, arrested/charged with perjury in Camperdown; undertaking for character evidence','S011 transcript p.7','~4-5 months into taskforce per testimony','Testimony describes arrest/charge and cooperation arrangement','Perjury charge disposition, court outcome, professional discipline outcome, formal records','PDR005; S016 silent on perjury outcome'],
['KDX-03','Kibby roles in association/property (plaintiff, registered proprietor; earlier treasurer/signatory/member) and membership evidence','S016 [1998] VSC 148 and extracted text','1964-1996; Exhibit 10 as at 30 July 1994','Judgment records Kibby as solicitor/plaintiff/proprietor; discusses committee/treasurer/bank account; references Exhibit 10 list of members','Whether Exhibit 10 is complete roster/children list; survival/custody; not same document as 365-page statement (no evidence)','MEM-01/MT-05, OF files'],
['KDX-04','>40,000 pages of documents and tapes filed at state archives (and VicPol collected materials)','S011 transcript p.7','end of investigation per testimony','Testimony asserts large volume and state archives filing after collection','Exact inventory, VPRS/series/item numbers, what survives, whether Kibby statement included','OF-011, PROV/VicPol leads'],
])

wcsv(os.path.join(p18,'KIBBY_EVIDENCE_GAP_REGISTER.csv'),
['gap_id','issue','current_evidence','status','priority','next_lawful_step'],
[
['KG-01','Exact date, page count confirmation, handwriting throughout, signatures/witnessing of Kibby statement','S011 testimony (~365 pages, handwritten)','SEARCHED — NOT LOCATED (primary)','Critical','Victoria Police/PROV/court/DPP record searches (draft requests).'],
['KG-02','Attachments/annexures and exhibit registration','No primary evidence','NOT YET INVESTIGATED','High','Seek exhibit registers, evidence schedules, brief indices.'],
['KG-03','Copying/distribution/disclosure to prosecutors','No primary evidence','NOT YET INVESTIGATED','High','DPP/brief of evidence records.'],
['KG-04','Use in Australian extradition package or US proceedings','S009 does not identify solicitor affiant as Kibby; package unrecovered','SEARCHED — NOT LOCATED','Critical','Recover extradition package/affidavits; do not assume identity or use.'],
['KG-05','Use in Victorian prosecution/public exhibition','No primary evidence','NOT YET INVESTIGATED','High','Court files, transcripts, exhibit lists.'],
['KG-06','Current custody/location and survival','S011 refers to materials filed at state archives (general); specific statement not traced','CUSTODIAN UNCONFIRMED','Critical','VicPol records mgmt, PROV series, DPP/court files.'],
['KG-07','Perjury charge/arrest outcome and any professional discipline for Kibby','S011 testimony of arrest/charge; S016 silent on perjury outcome','SEARCHED — NOT LOCATED (outcome records)','High','Court registers, legal profession regulator historical records (PDR005).'],
])

wcsv(os.path.join(p18,'OPERATION_FOREST_FILE_INDEX.csv'),
['file_id','record_type','description','date_or_period','reported_source','recovery_status','possible_custodian','notes'],
[
['OF-001','Initial reports','1987 Monbulk school arson inquiry contact/reports','Dec 1987','S011 p.3','SEARCHED — NOT LOCATED','Victoria Police, PROV','Testimony lead.'],
['OF-002','Instruction/administrative decision','Early 1988 instruction to drop matter as welfare issue (reported)','early 1988','S011 p.4','SEARCHED — NOT LOCATED','Victoria Police','Testimony lead.'],
['OF-003','Taskforce recommendation report','1989 Lex de Man report recommending taskforce (child stealing/LSD allegations)','mid-1989 (~2 weeks)','S011 p.4; S006 ~June 1989 (secondary)','SEARCHED — NOT LOCATED','Victoria Police, PROV','Exact date/addressees/file no. unknown.'],
['OF-004','Taskforce establishment records','Operation Forest establishment (Drug Squad context per prior)','Dec 1989','S011 p.4, prior phases','SEARCHED — NOT LOCATED','Victoria Police','File number/register unknown.'],
['OF-005','Operational orders/plans/running sheets','Taskforce operations 1989–c.1994','1989-1994','lead','SEARCHED — NOT LOCATED','Victoria Police, PROV','Not recovered.'],
['OF-006','Witness statements/interviews','Including survivors, members, Kibby cooperation materials','1989-1994','S011/prior phases','SEARCHED — NOT LOCATED','Victoria Police, DPP, courts','Sensitive/restricted likely.'],
['OF-007','Kibby handwritten statement','~365-page handwritten statement (reported)','c.1990','S011 pp.4,7','SEARCHED — NOT LOCATED','VicPol/DPP/PROV/courts','See Kibby recovery report.'],
['OF-008','Search warrants/inventories/seizures','Property/document seizures and evidence handling','1987-1994','prior leads','SEARCHED — NOT LOCATED','Victoria Police, courts, PROV','Not recovered.'],
['OF-009','Financial/property/identity investigation records','Document fraud, identity, financial/property inquiries','1989-1994','S011, S006','SEARCHED — NOT LOCATED','Victoria Police, DPP','No inventory recovered.'],
['OF-010','International liaison correspondence','AU/UK/US/NZ cooperation (reported)','1989-1994','prior phases/S009 context','SEARCHED — NOT LOCATED','VicPol, AFP, AGD, NAA','Not recovered.'],
['OF-011','Briefs/evidence compilation and filing','Lex de Man testimony: original briefs filed at state archives; >40,000 pages documents/tapes later collected/filed','end of taskforce (reported)','S011 p.7','CUSTODIAN UNCONFIRMED','PROV/state archives, Victoria Police','No inventory/VPRS reference confirmed.'],
['OF-012','Final report/royal commission recommendation','Taskforce end report and recommendation for royal commission (reported)','c.1994','S011/prior leads','SEARCHED — NOT LOCATED','Victoria Police, government, PROV','Unverified testimony/lead.'],
])

wcsv(os.path.join(p18,'RAID_DOCUMENT_INDEX.csv'),
['doc_id','record_type','date_reported','reported_details','source','status','custodian'],
[
['RD-001','Police/Community Services operational action','1987-08-14 (reported)','Combined raid at Kai Lama/Lake Eildon; Taylor Bay Rd referenced in testimony','S006, S011','SEARCHED — NOT LOCATED','Victoria Police, PROV'],
['RD-002','Warrants/authority','1987','Not described in recovered sources','lead','SEARCHED — NOT LOCATED','Victoria Police, courts'],
['RD-003','Running sheets/orders','1987','Not recovered','lead','SEARCHED — NOT LOCATED','Victoria Police'],
['RD-004','Search inventories/seizure schedules/property receipts','1987','Not recovered','lead','SEARCHED — NOT LOCATED','Victoria Police'],
['RD-005','Child removal/custody/placement records','1987-08-14 onward','Six rescued (S006) / seven removed (S001); disposition not evidenced','S001,S006,S008','SEARCHED — NOT LOCATED','DFFH predecessors, courts, PROV'],
['RD-006','Statements/interviews/medical assessments','1987 onward','Not recovered','lead','SEARCHED — NOT LOCATED','Victoria Police, child protection agencies'],
['RD-007','Photographs/evidence registers','1987','Not recovered','lead','SEARCHED — NOT LOCATED','Victoria Police'],
['RD-008','Inter-agency correspondence (VicPol/Community Services)','1987','Not recovered','lead','SEARCHED — NOT LOCATED','Victoria Police, DFFH predecessors, PROV'],
])

wcsv(os.path.join(p18,'MEMBERSHIP_LIST_CUSTODIAN_MAP.csv'),
['custodian_id','custodian','record_sought','relevance','access_pathway','contact_verification_status','notes'],
[
['MC-01','Supreme Court of Victoria (Archives/Registry)','Court file No. 6729 of 1996 exhibits incl. Exhibit 10 (list of members as at 30 July 1994)','Primary judicial record context','Court records request/process (draft only)','NOT INDEPENDENTLY VERIFIED IN PHASE 18','S016 references Exhibit 10; exhibit not recovered.'],
['MC-02','Consumer Affairs Victoria / historical incorporation records','Santiniketan Park Association Inc incorporation and association records','Pre/post incorporation membership evidence','Official CAV records enquiry (draft only)','NOT INDEPENDENTLY VERIFIED','Certificate granted 31 Aug 1994 per S016.'],
['MC-03','Santiniketan Park Association Inc / trustees / successors','Original or copies of membership list and committee records','Possible holder of association records','Lawful records request (draft only)','UNCONFIRMED CUSTODIAN','Do not assume current custody/contact.'],
['MC-04','Peter Kibby / legal representatives or estate records (if applicable)','Personal/solicitor-held copies of membership-related documents','Mentioned in association/property context','No contact; do not approach private individuals','NOT APPROPRIATE/UNCONFIRMED','Only public/professional archival routes if any.'],
['MC-05','Public Record Office Victoria (PROV)','Transferred court/association/government records','Possible archival holding','PROV catalogue/request (draft only)','NOT VERIFIED FOR SPECIFIC ITEM','No VPRS/series confirmed for Exhibit 10.'],
['MC-06','Land Use Victoria / land title records (supporting)','Records of proprietors/transactions linked to association members','Contextual only','Title search (lawful access pathways)','NOT PERFORMED','Not a substitute for membership list.'],
])

wcsv(os.path.join(p18,'ASSOCIATION_MEMBERSHIP_TIMELINE.csv'),
['time_id','date_or_period','event_or_claim','source','evidence_status','notes'],
[
['MT-01','1964 onward','Plaintiff (Kibby) initiated/involved with group meetings (as recounted)','S016','RECOVERED AND INSPECTED (judgment text)','Background facts in civil proceeding.'],
['MT-02','c.1968-1971','Ferny Creek land purchase/transfer/registration and hall development; committee/treasurer/bank account emerge (disputed timing)','S016','RECOVERED AND INSPECTED','Court found no unincorporated association proven at 1968 transfer/registration.'],
['MT-03','1970 onward (claimed in Phase 18 directive)','~80% continuous membership since 1970','Directive lead; not confirmed in inspected S016 extract as stated','SEARCHED — NOT LOCATED (precise formulation not verified in inspected text)','S016 cites witness saying "vast majority" regular attendees since erection of hall (Exhibit 10 context) — different formulation; verify against full judgment/court record.'],
['MT-04','1987','Kibby severed contacts with group/association (reported in S016 background)','S016','RECOVERED AND INSPECTED','As stated in judgment.'],
['MT-05','1994-07-30','List of members as at 30 July 1994 (Exhibit 10)','S016','HOLDING CONFIRMED — NOT ACCESSIBLE (referenced exhibit; document not recovered)','Exhibit in court file? custody unknown.'],
['MT-06','1994-08-31','Santiniketan Park Association Inc incorporated (certificate granted)','S016','RECOVERED AND INSPECTED','Judgment finding/context.'],
['MT-07','1996','Vesting application and proceeding No. 6729 of 1996','S016','RECOVERED AND INSPECTED','Court file may contain exhibits.'],
])

wcsv(os.path.join(p18,'PROPERTY_OWNERSHIP_CHRONOLOGY.csv'),
['entry_id','asset_or_entity','location_or_identifier','date_or_period','event','source','status','notes'],
[
['PR-01','Ferny Creek land (Santiniketan Park)','Belgrave-Ferny Creek Road, Ferny Creek; CT Vol 4668 Fol 495','1968; 1994; 1996','Seven joint proprietors incl. Peter Kibby; vesting claim by Santiniketan Park Association Inc refused in [1998] VSC 148','S016','RECOVERED AND INSPECTED (judgment context)','Full title history not reconstructed.'],
['PR-02','Kai Lama / "Uptop" (Lake Eildon)','Taylor Bay/Bolte Bay references (leads)','1960s/70s–1987 reported','Reported children\'s compound; 1987 raid site context','S001,S006,S011,prior phases','SEARCHED — NOT LOCATED (primary title/identity records)','Exact lot/plan/title chain not established.'],
['PR-03','Santiniketan Lodge / Ferny Creek properties','Ferny Creek/Dandenong Ranges','1960s onward reported','Meeting place/property context','S006,S011,S016','SEARCHED — NOT LOCATED (primary records)','Distinguish from other properties.'],
['PR-04','UK/US/Hawaii properties (reported)','Kent (Tunbridge Wells), Catskill Mountains NY, Hawaii','reported periods','Reportedly used by Hamilton-Byrnes/group','S006,S011,prior leads','SEARCHED — NOT LOCATED','No deeds/title records recovered.'],
])

wcsv(os.path.join(p18,'COMPANY_AND_ASSOCIATION_REGISTER.csv'),
['entity_id','name','type','jurisdiction','key_dates','known_roles_or_links','source','status','notes'],
[
['ENT-01','Santiniketan Park Association Inc','Incorporated association','Victoria','Certificate 31 Aug 1994; vesting application 29 Apr 1996','Successor claimed re unincorporated association; Ferny Creek land dispute','S016','RECOVERED AND INSPECTED (judgment)','Full incorporation/member records not obtained.'],
['ENT-02','Santiniketan Park Association (unincorporated, alleged)','Association/group','Victoria','Existence/timing disputed in 1968 context; possible existence by ~1969-70 per S016','Meetings, hall, bank account/committee as described in evidence','S016','RECOVERED AND INSPECTED (judgment discussion)','Not proven to exist at 1968 transfer/registration per court.'],
['ENT-03','The Family / Great White Brotherhood','Group names (reported)','Australia/intl','various','Subject organisation/context','prior sources','SEARCHED — NOT LOCATED (legal entity status unclear)','Do not treat names as identical legal entities without records.'],
['ENT-04','Life for All Creatures Ltd (formerly Hamilton-Byrne Ltd, reported)','Company (reported)','Australia (reported)','name change/details unverified','Mentioned in prior phases/civil settlement context','prior phases','NOT YET INVESTIGATED','Company extracts not obtained.'],
['ENT-05','Newhaven psychiatric hospital / foundation (operating entities unknown)','Hospital/institution','Victoria','historic operations reported','Recruitment/treatment context alleged in testimony/leads','S011, prior leads','SEARCHED — NOT LOCATED','Legal ownership/entity records not recovered.'],
])

wcsv(os.path.join(p18,'NZ_TRIPLET_REGISTRATION_EVIDENCE.csv'),
['evidence_id','item','person(s)_named_in_allegation','date_reported','alleged_or_reported_basis','source_lead','recovery_status','custodian'],
[
['NZ-01','NZ birth registration entries (alleged triplets)','Sarah Dominique; James Peter; Lyndon Edward','1970-11-16 (registration date alleged)','Alleged false registration as triplets born to Anne Hamilton-Byrne','Prior phases/Phase 15 intake; [1995] 1 VR 129 context (unretrieved full text)','SEARCHED — NOT LOCATED','NZ DIA/BDM, Archives NZ'],
['NZ-02','Statutory declarations/affidavits under NZ Oaths and Declarations Act 1957 (alleged)','Not fully specified in inspected sources','c.1984 alleged','Allegedly used to obtain registrations','Prior phases','SEARCHED — NOT LOCATED','NZ/AU custodians, court/prosecution files'],
['NZ-03','Registrar-General correspondence/corrections/amendments','N/A','unknown','Possible administrative records','lead','NOT YET INVESTIGATED','NZ DIA/BDM, Archives NZ'],
['NZ-04','Victorian prosecution/court records relating to NZ allegations','AHB, William, co-accused (reported)','1993-1995','Presentment, case stated, [1995] 1 VR 129, outcomes','prior phases','SEARCHED — NOT LOCATED (full primary set)','Vic courts/DPP/AustLII/law libraries'],
['NZ-05','Extradition exhibits/supporting material referencing NZ matter','Unknown','1993','Possible inclusion in AU materials/extradition package','S009 shows general charges; package unrecovered','SEARCHED — NOT LOCATED','SDNY, AGD, VicPol, DPP'],
])

wcsv(os.path.join(p18,'OVERSEAS_INVESTIGATION_REGISTER.csv'),
['country','reported_location_or_group','reported_years','claimed_melbourne_link','known_police_court_intervention','primary_records_identified','status','notes'],
[
['Australia','Melbourne/Lake Eildon/Ferny Creek (core)','1960s-2010s','Core organisation','Yes (reported/proceedings)','Partial secondary/judgment sources in workspace','SEARCHED — NOT LOCATED (many primaries)','Primary recovery focus priorities A-G.'],
['United States','Catskill Mountains NY; Hawaii; extradition proceedings','1980s-1993','Reported properties/arrest/extradition','Extradition case 831 F. Supp. 287 (S.D.N.Y. 1993)','Opinion text captured (secondary); underlying file not recovered','SEARCHED — NOT LOCATED','Do not assume all US links controlled operations.'],
['United Kingdom','Kent (Tunbridge Wells) reported; other links','reported','Reported properties/contacts','Unknown in-session','None recovered','NOT YET INVESTIGATED','Verify from primary records.'],
['New Zealand','Birth registration matter','c.1970/1984-1995 proceedings context','Alleged document fraud linked to AU proceedings','Proceedings referenced','None recovered','SEARCHED — NOT LOCATED','See NZ deliverables.'],
['Argentina','Reported communities/interventions','reported (incl. 1993)','Unverified direct control link','Reported interventions; evidence may complicate allegations','None recovered','NOT YET INVESTIGATED','Investigate carefully with primary sources.'],
['Venezuela','Reported','reported','Unverified','Unknown','None','NOT YET INVESTIGATED','Same-name group assumption prohibited.'],
['Italy','Reported','reported','Unverified','Unknown','None','NOT YET INVESTIGATED',''],
['Spain','Reported','reported','Unverified','Unknown','None','NOT YET INVESTIGATED',''],
['Norway','Reported','reported','Unverified','Unknown','None','NOT YET INVESTIGATED',''],
['Peru','Reported','reported','Unverified','Unknown','None','NOT YET INVESTIGATED',''],
['France','Reported','reported','Unverified','Unknown','None','NOT YET INVESTIGATED',''],
['Belgium','Reported','reported','Unverified','Unknown','None','NOT YET INVESTIGATED',''],
['Sweden','Reported','reported','Unverified','Unknown','None','NOT YET INVESTIGATED',''],
])

wcsv(os.path.join(p18,'DOCUMENT_RECOVERY_REGISTER.csv'),
['doc_id','document','priority','related_agent','custodian_possible','evidence_of_existence','recovery_status','next_action'],
[
['DR18-001','~400-page Australian Government extradition package (9 July 1993) with affidavits and exhibits','Critical','01,02,03,15','SDNY, NARA, AGD, VicPol, DPP, DOJ, State','S009 states ~400 pages presented incl. AU police officer and AU solicitor affidavits and numerous exhibits','SEARCHED — NOT LOCATED','Targeted court/NARA/agency record requests (drafts prepared).'],
['DR18-002','SDNY court file, docket, orders, exhibit index, certification/surrender records (93 Cr Misc 1 VLB)','Critical','02,15','SDNY Records/Clerk, NARA FRC','Case exists per S009 citation; file contents not inspected','CUSTODIAN UNCONFIRMED (holding not confirmed)','Verify clerk records pathway and transfer status; draft request.'],
['DR18-003','Peter Kibby handwritten statement (~365 pages, reported)','Critical','04,06,15','Victoria Police, PROV, DPP, courts','S011 testimony (Lex de Man, 20 Oct 2025)','SEARCHED — NOT LOCATED','Identify file/exhibit/provenance; draft VicPol/PROV/DPP inquiries.'],
['DR18-004','Original association membership list (Exhibit 10, 30 July 1994 referenced in S016)','Critical','05,15','SCV court file 6729/1996, CAV, association/trustees, PROV','S016 refers to list of members as at 30 July 1994 (Exhibit 10)','HOLDING CONFIRMED — NOT ACCESSIBLE (as exhibit reference only; document not recovered)','Seek court file exhibit access/copy (draft).'],
['DR18-005','1989 Lex de Man taskforce recommendation report','Critical','07,06,15','Victoria Police, PROV','S011 testimony; S006 secondary timeline','SEARCHED — NOT LOCATED','Search taskforce establishment records and archives.'],
['DR18-006','Operation Forest original files/briefs/running sheets/exhibit registers/warrants/inventories/final report','Critical','06,07,08,15','Victoria Police, PROV, DPP','S011 testimony incl. >40,000 pages filed at state archives (unverified); prior leads','SEARCHED — NOT LOCATED','Identify record series/file numbers; track PROV148202/VicPol FOI (no duplicates).'],
['DR18-007','1987 Lake Eildon raid warrants, orders, inventories, removal/custody records','High','08,09,15','Victoria Police, DFFH predecessors, courts, PROV','S001/S006/S011 reported raid and removals','SEARCHED — NOT LOCATED','Targeted records requests (draft).'],
['DR18-008','NZ birth/declaration/affidavit/court records for alleged triplet registrations','High','13,15','NZ DIA/BDM, Archives NZ, NZ courts/police, Vic courts/DPP','Prior proceedings/extradition context; [1995] 1 VR 129 unretrieved full text','SEARCHED — NOT LOCATED','Lawful NZ/Vic access pathways (draft).'],
['DR18-009','Newhaven ownership/operating entity/director/foundation/title/financial records','Medium','12,10,11,15','Hospital/foundation archives, land titles, corporate regulators, PROV','S011/S006/prior leads','SEARCHED — NOT LOCATED','Targeted corporate/land/archive searches.'],
['DR18-010','Original financial contribution/banking records (incl. any 10% contribution evidence)','Medium','10,15','Association/company/bank archives, court exhibits, VicPol/DPP files','S011 ~500 members (testimony); 10% claim not substantiated in inspected sources','SEARCHED — NOT LOCATED','Seek primary accounting/exhibit records; treat 10% as unverified.'],
])

wcsv(os.path.join(p18,'ARCHIVAL_CUSTODIAN_REGISTER.csv'),
['custodian_id','custodian','jurisdiction','record_types','verified_contact_or_portal_status','access_pathway','phase18_notes'],
[
['AC-01','US District Court SDNY - Clerk/Records Management Unit','US','Criminal misc/extradition court file, docket, orders, filings, exhibits (if filed)','Previously noted: Daniel Patrick Moynihan U.S. Courthouse, 500 Pearl St, NY NY 10007; https://nysd.uscourts.gov/programs/records (verify current)','Court records request / records management; possible FRC transfer','Holding not confirmed; PDR002 draft exists but posting not confirmed.'],
['AC-02','National Archives and Records Administration (NARA)','US','Transferred federal court/agency records (RG21 possible lead; other RGs potential)','https://www.archives.gov/research/court-records (verify)','Catalogue/accession/FRC search; copy requests','No confirmed accession for this case located.'],
['AC-03','US DOJ Office of International Affairs / USAO SDNY','US','Extradition requests, correspondence, supplemental evidence (executive records)','Agency FOIA portals/pages to be verified at submission time','FOIA (where applicable; not for court judicial records)','No holding confirmation.'],
['AC-04','US Department of State','US','Diplomatic/transmission correspondence related to extradition','State Dept FOIA portal to be verified','FOIA/request channels','No holding confirmation.'],
['AC-05','Australian Attorney-General\'s Department','AU','Outbound extradition request, authorisation, transmission, supporting/supplementary records','Official AGD contact/FOI channels to be verified','FOI/records request (draft only)','No holding confirmation; NAA previously contacted for related records.'],
['AC-06','Victoria Police (FOI, Historical Records, Records Mgmt, Legal Services)','AU-VIC','Operation Forest files, 1989 report, raid records, statements, exhibits, Kibby materials','FOI acknowledgement received 2026-11-16 (processing delays); OVIC enquiries@ovic.vic.gov.au; subpoena-service-smu@police.vic.gov.au (reference only, as reported)','FOI/historical access pathways (draft only)','Acknowledgement not confirmation of existence/holding.'],
['AC-07','Public Record Office Victoria (PROV)','AU-VIC','Transferred VicPol/court/agency records; PROV148202 context','https://prov.vic.gov.au/ (verify)','Catalogue, access determination, request tracking','PROV148202 submitted 2026-11-16; no response recorded.'],
['AC-08','Office of Public Prosecutions Victoria / DPP','AU-VIC','Prosecution brief, statements, exhibits, presentment, court outcomes','Official OPP/DPP contact to be verified','Request/FOI as applicable (draft only)','Access likely restricted.'],
['AC-09','County Court of Victoria / Supreme Court of Victoria','AU-VIC','Criminal files, exhibits, case stated, [1995] 1 VR 129 materials; SCV file 6729/1996 (Kibby v Registrar)','Court registry/archives contacts to be verified','Registry/archives access request','No files recovered.'],
['AC-10','National Archives of Australia (NAA)','AU','AGD/diplomatic/international legal cooperation records','https://www.naa.gov.au/ (verify)','Existing request tracking (previously sent)','Do not duplicate.'],
['AC-11','NZ DIA/BDM, Archives NZ, NZ courts/police','NZ','Birth registrations, declarations/affidavits, corrections, investigations','Official NZ portals to be verified','Lawful eligibility/access pathways','Privacy restrictions likely.'],
['AC-12','Consumer Affairs Victoria / ASIC / land registries','AU-VIC','Association incorporation, company and property records','Official portals to be verified','Public/regulated searches as lawful','Not performed in-session.'],
])

wcsv(os.path.join(p18,'NEGATIVE_SEARCH_REGISTER.csv'),
['id','date','target','location_or_method','result','opened_inspected','document_recovered','notes'],
[
['N18-001','2026-11-16','~400-page AU extradition package/affidavits/exhibits','Workspace S009 and phase registers','SEARCHED — NOT LOCATED','S009 opinion inspected (secondary)','No','Judgment reports existence; underlying documents not recovered.'],
['N18-002','2026-11-16','SDNY docket/file/index/transfer for 93 Cr Misc 1 (VLB)','Workspace/prior CourtListener note','SEARCHED — NOT LOCATED / CUSTODIAN UNCONFIRMED','Prior notes only','No','No authenticated search this phase.'],
['N18-003','2026-11-16','Kibby ~365-page handwritten statement','S011/S016/workspace','SEARCHED — NOT LOCATED','Testimony/judgment inspected','No','Testimony lead only.'],
['N18-004','2026-11-16','Membership list Exhibit 10 (30 July 1994)','S016/workspace','SEARCHED — NOT LOCATED','Judgment inspected','No','Referenced exhibit not accessed.'],
['N18-005','2026-11-16','1989 Lex de Man report','S011/S006/workspace','SEARCHED — NOT LOCATED','Sources inspected','No','No file/registration found.'],
['N18-006','2026-11-16','Operation Forest files and 40,000-page archive inventory','S011/phase registers/workspace','SEARCHED — NOT LOCATED','Sources inspected','No','State archives filing unverified.'],
['N18-007','2026-11-16','1987 raid warrants/inventories/removal records','S001/S006/S011/Phase 17','SEARCHED — NOT LOCATED','Sources inspected','No','Restricted likely.'],
['N18-008','2026-11-16','10% income contribution primary records','Workspace text review','SEARCHED — NOT LOCATED','Available texts inspected','No','Claim unsubstantiated in inspected sources.'],
['N18-009','2026-11-16','Newhaven primary ownership/entity records','Workspace/prior leads','SEARCHED — NOT LOCATED','Prior notes inspected','No','No primary search executed.'],
['N18-010','2026-11-16','NZ triplet-registration primary/court files','Workspace/prior phases','SEARCHED — NOT LOCATED','Leads inspected','No','1 VR 129 full text not retrieved.'],
['N18-011','2026-11-16','Overseas primary records (reported countries)','Workspace leads','NOT YET INVESTIGATED','Lead list reviewed','No','Per-country research required.'],
])

w(os.path.join(p18,'NEGATIVE_SEARCH_REGISTER.md'), """# Phase 18 Negative Search Register

**Standard:** "SEARCHED — NOT LOCATED" means searched in available workspace/public leads in-session but not found/recovered; it is **not** proof of non-existence, destruction, or non-holding. "NOT YET INVESTIGATED" means not searched to a sufficient standard. "CUSTODIAN UNCONFIRMED" means holder/location not verified.

| ID | Date | Target | Where searched / method | Result | Opened/inspected | Actual document recovered | Notes |
|---|---|---|---|---|---|---|---|
| N18-001 | 2026-11-16 | ~400-page AU extradition package, affidavits, exhibits (9 July 1993) | Workspace sources (S009, Phase 14/15/17), prior request registers | SEARCHED — NOT LOCATED | S009 opinion text inspected (secondary) | No | Existence reported in judgment only; no SDNY/NARA/agency file accessed. |
| N18-002 | 2026-11-16 | SDNY docket/court file/index/transfer records for 93 Cr Misc 1 (VLB) | Workspace/prior notes (CourtListener previously checked by user; no public entries reported) | SEARCHED — NOT LOCATED / CUSTODIAN UNCONFIRMED | Prior notes only | No | No authenticated PACER/clerk/NARA search performed this phase. |
| N18-003 | 2026-11-16 | Peter Kibby ~365-page handwritten statement original/copies/exhibits | S011 transcript extract, S016, workspace | SEARCHED — NOT LOCATED | Testimony/judgment text inspected | No | Testimony lead only. |
| N18-004 | 2026-11-16 | Original membership list (Exhibit 10, 30 July 1994) and court-file copy | S016 extracted text, workspace | SEARCHED — NOT LOCATED (exhibit referenced, not recovered) | Judgment text inspected | No | Exhibit in SCV file 6729/1996 possible but not accessed. |
| N18-005 | 2026-11-16 | 1989 Lex de Man taskforce recommendation report | S011, S006 timeline, workspace | SEARCHED — NOT LOCATED | Testimony/secondary sources inspected | No | Date/registration unknown. |
| N18-006 | 2026-11-16 | Operation Forest operational files, 40,000-page archive inventory/VPRS refs | S011 testimony, Phase 17/15 registers, workspace | SEARCHED — NOT LOCATED | Testimony/registers inspected | No | "State archives" filing asserted in testimony but unverified. |
| N18-007 | 2026-11-16 | 1987 raid warrants/inventories/removal-custody records | S001,S006,S011, Phase 17 | SEARCHED — NOT LOCATED | Secondary/testimony sources inspected | No | Restricted likely. |
| N18-008 | 2026-11-16 | Original 10% income contribution records / member contribution ledgers | Workspace keyword review (S011/S016/Phase 17) | SEARCHED — NOT LOCATED | Available texts inspected | No | 10% figure not found in inspected sources; remains unsubstantiated lead. |
| N18-009 | 2026-11-16 | Newhaven ownership/director/foundation/title primary records | Workspace/prior leads | SEARCHED — NOT LOCATED | Prior notes inspected | No | No corporate/land/archive search executed. |
| N18-010 | 2026-11-16 | NZ birth registrations/declarations/affidavits/court files (triplet matter) | Workspace/prior phases | SEARCHED — NOT LOCATED | Prior leads inspected | No | Full [1995] 1 VR 129 not retrieved. |
| N18-011 | 2026-11-16 | Overseas primary records (13 countries/groups) | Workspace leads | NOT YET INVESTIGATED | Lead list reviewed | No | Requires per-country primary-source research. |
""")

wcsv(os.path.join(p18,'PHASE18_AGENT_COMPLETION_MATRIX.csv'),
['agent','mission','report_path','status','key_finding_status','drafts_prepared','notes'],
[
['01','US 400-page extradition package','reports/phase18/agents/agent_01/REPORT.md','Completed (evidence-bounded)','SEARCHED — NOT LOCATED (reported in S009, not recovered)','No','No authenticated file access'],
['02','SDNY court file and NARA','reports/phase18/agents/agent_02/REPORT.md','Completed (evidence-bounded)','CUSTODIAN UNCONFIRMED / SEARCHED — NOT LOCATED','Yes','Draft for review only'],
['03','US DOJ and State Department records','reports/phase18/agents/agent_03/REPORT.md','Completed (evidence-bounded)','CUSTODIAN UNCONFIRMED / NOT YET INVESTIGATED to holding confirmation','Yes','FOIA drafts, no submission'],
['04','Peter Kibby handwritten statement','reports/phase18/agents/agent_04/REPORT.md','Completed (evidence-bounded)','SEARCHED — NOT LOCATED (testimony lead)','Yes','VicPol request draft'],
['05','Original membership list','reports/phase18/agents/agent_05/REPORT.md','Completed (evidence-bounded)','HOLDING CONFIRMED — NOT ACCESSIBLE (Exhibit 10 referenced) / document not recovered','No','Custodian map created'],
['06','Operation Forest police files','reports/phase18/agents/agent_06/REPORT.md','Completed (evidence-bounded)','SEARCHED — NOT LOCATED','Yes','Taskforce request draft'],
['07','1989 Lex de Man report','reports/phase18/agents/agent_07/REPORT.md','Completed (evidence-bounded)','SEARCHED — NOT LOCATED','No','Included in taskforce/records requests'],
['08','1987 Lake Eildon raid records','reports/phase18/agents/agent_08/REPORT.md','Completed (evidence-bounded)','SEARCHED — NOT LOCATED','Yes','Raid records draft'],
['09','Child protection and guardianship records','reports/phase18/agents/agent_09/REPORT.md','Completed (evidence-bounded)','SEARCHED — NOT LOCATED / restricted','No','Restricted pathways noted'],
['10','Financial structure and banking evidence','reports/phase18/agents/agent_10/REPORT.md','Completed (evidence-bounded)','SEARCHED — NOT LOCATED (10% unsubstantiated in inspected sources)','No','Gaps documented'],
['11','Property and land-title records','reports/phase18/agents/agent_11/REPORT.md','Completed (evidence-bounded)','SEARCHED — NOT LOCATED','No','Chronology/register compiled from leads'],
['12','Newhaven hospital and foundation records','reports/phase18/agents/agent_12/REPORT.md','Completed (evidence-bounded)','SEARCHED — NOT LOCATED','No','No primary records'],
['13','New Zealand birth and court records','reports/phase18/agents/agent_13/REPORT.md','Completed (evidence-bounded)','SEARCHED — NOT LOCATED','Yes','NZ draft requests'],
['14','International community records','reports/phase18/agents/agent_14/REPORT.md','Completed (evidence-bounded)','NOT YET INVESTIGATED (primary level)','No','Lead register only'],
['15','Archive discovery and document recovery','reports/phase18/agents/agent_15/REPORT.md','Completed synthesis','Synthesis complete','No','Master registers updated'],
['16','Independent forensic red-team auditor','reports/phase18/agents/agent_16/REPORT.md','Completed review','Downgrades applied','No','No findings upgraded without primary evidence'],
])

wcsv(os.path.join(p18,'SOURCE_PROVENANCE_REGISTER.csv'),
['prov_id','source','type','location','date_inspected','reliability_note','phase18_use'],
[
['SP18-01','reports/phase17/* and agent notes 01-14','prior phase outputs','workspace','2026-11-16','Phase 17 evidence-bounded baseline','Gap/lead identification, non-duplication'],
['SP18-02','sources/S009_extradition_1993.md','secondary capture of court opinion','workspace','2026-11-16','Not PACER-certified; verified as project secondary capture','Extradition chronology, ~400-page package description'],
['SP18-03','data/phase17/S011_transcript_extracted.json and S011 PDF','extracted parliamentary testimony','workspace','2026-11-16','Direct testimony; local official PDF extract','Kibby 365pp, 40k pages/state archives, 1989 report, Dec 1989 taskforce, raid leads'],
['SP18-04','sources/S016_kibby_v_registrar_of_titles_1998.md and extracted text','captured primary judgment text','workspace','2026-11-16','User-provided/AustLII-derived capture; originals present','Membership list Exhibit 10 (30 July 1994), roles, incorporation/property context'],
['SP18-05','data/primary_document_requests.csv; phase14/15 request registers; phase10 VicPol FOI correspondence','project registers/correspondence notes','workspace','2026-11-16','Administrative/status records as recorded','Preserve statuses, avoid duplicate requests'],
['SP18-06','data/phase17/S006_presskit_extracted.json','secondary/promotional extract','workspace','2026-11-16','Requires corroboration','Timeline leads only'],
])

wcsv(os.path.join(p18,'RECOVERED_DOCUMENT_INVENTORY.csv'),
['inv_id','document','custodian_or_source','retrieval_date','format','completeness','hash_note','location','inspected','limitations'],
[
['INV18-001','S009 extradition opinion text (831 F. Supp. 287 summary/capture)','workspace secondary capture','pre-Phase18 (inspected 2026-11-16)','Markdown/text','Partial/reported opinion text as captured; not certified full record','Not recomputed in Phase 18','sources/S009_extradition_1993.md','Yes','Not PACER-certified; not a newly recovered court file'],
['INV18-002','S011 parliamentary transcript PDF and extract','workspace original + extracted JSON','pre-Phase18 (inspected 2026-11-16)','PDF + JSON text extract','14-page transcript extract available locally','Original preserved in sources/originals','sources/originals/S011_transcript_deMan_Shenton_2025-10-20.pdf; data/phase17/S011_transcript_extracted.json','Yes','Extraction subject to pdfplumber; verify exact wording in PDF'],
['INV18-003','S016 Kibby v Registrar of Titles [1998] VSC 148 text/extract','workspace captured text + originals','pre-Phase18 (inspected 2026-11-16)','MD/RTF/PDF + extracted text','Judgment text captured/extracted; exhibit documents not included','Originals preserved in sources/originals','sources/S016_kibby_v_registrar_of_titles_1998.md; sources/extracted_text/S016_VSC148_pdf_extracted.txt','Yes','Not official sealed copy; Exhibit 10 not recovered'],
['INV18-004','Phase 18 priority primary targets (400-page package, Kibby statement, membership list original, 1989 report, Operation Forest files, raid primaries)','N/A','N/A','N/A','N/A','N/A','N/A','No','NONE RECOVERED/INSPECTED as primary originals in Phase 18'],
])

print('registers done')
