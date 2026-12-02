import csv, os, hashlib, datetime
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1024*1024),b''): h.update(c)
    return h.hexdigest().upper()

# PHASE13_SOURCE_REGISTER.csv (master)
rows=[]
# key S017 and case sources
items=[
 ('SRC-P13-001','S017','sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf','original scan PDF','primary_record_image','25 pages','text aids exist; no embedded text','NOT_VISUALLY_INSPECTED','PROV VPRS 28/P16 unit 434 (9BF05092)'),
 ('SRC-P13-002','S017','sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00002.pdf','original scan PDF','primary_record_image','25 pages','text aids exist; no embedded text','NOT_VISUALLY_INSPECTED',''),
 ('SRC-P13-003','S017','sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00003.pdf','original scan PDF','primary_record_image','7 pages','text aids exist; no embedded text','NOT_VISUALLY_INSPECTED',''),
 ('SRC-P13-004','S017','sources/extracted_text/S017_page_images/','derived page images (57)','derivative_images','57 images','Complete_Archive_Text/Research_Notes/RAW_OCR','NOT_VISUALLY_INSPECTED','Requested groups G01,G08-12,G17-21,G26,G32-37,G44-51,G53'),
 ('SRC-P13-005','S017','sources/extracted_text/PROV_9BF05092_Complete_Archive_Text.txt','OCR/transcription aid','derivative_text','n/a','self','TEXT_ONLY_NOT_VISUAL_PROOF','Alignment to images unverified'),
 ('SRC-P13-006','S009','sources/S009_extradition_1993.md','secondary capture summary','secondary_capture','n/a','n/a','REVIEWED_SECONDARY','831 F. Supp. 287 not PACER-certified'),
 ('SRC-P13-007','CASE','https://victorianreports.com.au/judgment/1995-1-VR-129','official index/citation page','index_only','n/a','n/a','CITATION_LOCATED_FULL_TEXT_UNRETRIEVED','[1995] 1 VR 129'),
 ('SRC-P13-008','CASE','web search (public, 2026-11-16)','Catanzariti [1995] SASC 5298 discovery attempts','search_results_secondary','n/a','n/a','UNRETRIEVED_IDENTITY_UNCONFIRMED','Authoritative full text not retrieved'),
 ('SRC-P13-009','LEAD','https://www.findagrave.com/memorial/232137094/','crowdsourced memorial','tertiary_crowdsourced','n/a','n/a','LEAD_ONLY','William Eric Hamilton-Byrne death date match (16 May 2001) - not authoritative'),
]
for sid,src,ref,stype,cls,pc,ocr,vis,notes in items:
    p=os.path.join(base,ref.replace('/',os.sep))
    sh=''; sz=''; exists=''
    if os.path.exists(p) and os.path.isfile(p):
        sh=sha(p); sz=os.path.getsize(p); exists='YES'
    elif os.path.isdir(p):
        exists='YES_DIR'
    else:
        exists='NO/EXTERNAL'
    rows.append({'source_id':sid,'source_code':src,'reference_or_path':ref,'source_type':stype,'classification':cls,'page_count_or_units':pc,'ocr_transcription_availability':ocr,'visual_or_access_status':vis,'sha256':sh,'bytes':sz,'exists_or_accessible':exists,'notes':notes})
out=os.path.join(base,r"reports\phase13\PHASE13_SOURCE_REGISTER.csv")
with open(out,'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

# Claim register
claims=[
 ['CLM-P13-001','S017 G36 transcription states William Eric Hamilton-Byrne died 16 May 2001 and probate granted to Anne Hamilton-Byrne 3 Oct 2000','S017/Complete_Archive L1358-1359','sources/extracted_text/S017_page_images/G36_P2_p11.jpg','G36','indirect (transcription of image text)','TRANSCRIPTION_ONLY','UNVERIFIED','S009/context none; tertiary Find a Grave matches death date only','None recovered','OCR/clerical/wrong date/person/different grant/resealing','Chronology inconsistent as written; needs visual + primary records','Visually verify G36; obtain probate/BDM records'],
 ['CLM-P13-002','S017 G36 transcription lists (c) Power of Attorney of Anne Hamilton-Byrne among dispatched items','S017/Complete_Archive L1350','sources/extracted_text/S017_page_images/G36_P2_p11.jpg','G36','indirect','TRANSCRIPTION_ONLY','LEAD_ONLY','None','None','OCR error, item misread, different document','Terms/date/parties/custody unknown','Visual verify G36 and search S017 for PoA document'],
 ['CLM-P13-003','2012 correspondence states will/codicil/PoA/Old Cottages file etc dispatched to Corelaw (G36)','S017 transcription','sources/extracted_text/S017_page_images/G32_P2_p07.jpg;G36;G37','G32-G37','indirect','TRANSCRIPTION_ONLY','LEAD_ONLY','None','None','Dispatch not executed, partial dispatch, OCR error','Stated dispatch != receipt/analysis/storage/return','Visual verify; seek lawful custody/receipt records'],
 ['CLM-P13-004','John Mackay affidavit stated to be forwarded when received','S017 transcription','sources/extracted_text/S017_page_images/G36_P2_p11.jpg','G36','indirect','TRANSCRIPTION_ONLY','UNVERIFIED','None','None','Forwarded later but unrecorded, never received, OCR error','No evidence of forwarding/receipt in available material','Visual verify; search for later correspondence/records'],
 ['CLM-P13-005','2019 inventory transcription: personal estate $259,319.35, liabilities $42,709.34, TOTAL GROSS VALUE $0.00, real estate/assets outside Vic nil','S017 transcription','sources/extracted_text/S017_page_images/G45_P2_p20.jpg;G46_P2_p21.jpg','G45-G46','indirect','TRANSCRIPTION_ONLY','UNVERIFIED','Internal arithmetic of components matches liabilities sum; gross line inconsistent if taken literally','None','OCR error, form-label/layout semantics, accounting classification, documentary inconsistency','No misconduct inferred','Visual inspect G44-G51; confirm labels/stamps/amendments'],
 ['CLM-P13-006','S009 reports ~400 pages Australian Government papers presented 9 July 1993 (affidavits by AU police officer and AU solicitor, exhibits)','S009 secondary capture','sources/S009_extradition_1993.md','S009 summary','indirect','SECONDARY_REVIEWED','SUPPORTED_SECONDARY','Consistent with prior project records','No recovered package contradicts description but absence of recovery is material','Presentation described accurately but components/custody/filing differ from assumptions','Package/components not recovered','Pursue SDNY/NARA/AGD/NAA lawful pathways'],
 ['CLM-P13-007','[1995] 1 VR 129 (Re Anne Hamilton-Byrne and Others) decided 16 Aug 1994','Victorian Reports index/Jade metadata','https://victorianreports.com.au/judgment/1995-1-VR-129','index','indirect','INDEX_ONLY','CORROBORATED_AS_CITATION','Multiple index references found','None known','Citation details incomplete without full text','Full text/holdings/orders unretrieved','Access authoritative full text'],
 ['CLM-P13-008','R v Catanzariti [1995] SASC 5298 relevance to conspiracy-count/VR 129 issue','Phase 12 lead; secondary web mentions','reports/phase13/agents/agent_08/CASE_TEXT_RECOVERY_REGISTER.csv','n/a','indirect','UNVERIFIED','LEAD_ONLY','None verified this phase','Possible misidentification with other Catanzariti matters','Wrong case, overstated relevance, context differs','Case identity/full text unconfirmed','Retrieve and verify authoritative SA judgment and related HCA citations'],
]
out=os.path.join(base,r"reports\phase13\PHASE13_CLAIM_REGISTER.csv")
hdr=['claim_id','exact_wording_or_claim','source_id','document_reference','page_number','direct_or_indirect_evidence','transcription_or_visual_status','confidence','corroborating_sources','contradictory_sources','alternative_explanations','unresolved_questions','next_verification_action']
with open(out,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(hdr); w.writerows(claims)

# Contradiction register
contra=[
 ['CTR-P13-001','William chronology (S017 G36 transcription): death 16 May 2001 vs probate grant 3 Oct 2000','CLM-P13-001','TRANSCRIPTION_ONLY','UNVERIFIED','OCR error, clerical error, wrong date, wrong person, different grant/resealing/procedural event','Visual verify G36; obtain probate/BDM primary records'],
 ['CTR-P13-002','DOB: S017 transcription 30 Dec 1921 vs S002 excerpt 31 Dec 1921 (carried from Phase 12 C001)','Phase 12 P12-C001 / CLM context','TRANSCRIPTION_ONLY+SECONDARY','UNVERIFIED','OCR/transcription error, secondary reporting error, different records','Visual verify S017 G01/G44; trace S002 citation; BDM record'],
 ['CTR-P13-003','Inventory: personal estate/liabilities figures vs TOTAL GROSS VALUE $0.00 (transcribed)','CLM-P13-005','TRANSCRIPTION_ONLY','UNVERIFIED','OCR error, form-label/layout semantics, accounting classification, unexplained inconsistency','Visual inspect G44-G51 and form definitions'],
]
out=os.path.join(base,r"reports\phase13\PHASE13_CONTRADICTION_REGISTER.csv")
with open(out,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['contradiction_id','description','related_claims','evidence_status','confidence','alternative_explanations','next_verification_action']); w.writerows(contra)

# Action/access register
actions=[
 ['ACT-P13-001','Visual inspection of requested S017 page groups on originals/copies','Agent 01 / all S017-dependent agents','access/tooling','BLOCKED','No human/vision-capable inspection in-session; Tesseract binary unavailable','Qualified human/vision review using contact sheets, thumbnails, and originals; optional OCR on copies if Tesseract/OCRmyPDF installed','critical','draft/handoff only'],
 ['ACT-P13-002','Retrieve Victorian probate/BDM records for William Eric Hamilton-Byrne (2000-2002 variants)','Agent 02','records access','NOT_STARTED_BLOCKED','No PROV/Supreme Court/BDM authenticated or paid access; approval required','Use WILLIAM_PRIMARY_RECORD_REQUEST_DRAFT.md as basis for lawful approved request/search','critical','draft only - do not send'],
 ['ACT-P13-003','Trace PoA document/custody (AU/UK lawful pathways)','Agent 03','records access','NOT_STARTED_BLOCKED','No visual confirmation; parties/date unknown; no registry access','Visual verify S017; then narrow custodian-specific draft inquiries with approval','high','draft only'],
 ['ACT-P13-004','UK custody/court/archive/property enquiries (Corelaw/Old Cottage/Crowborough 2010-2014)','Agent 04','records access','NOT_STARTED_BLOCKED','Custodians/case refs unconfirmed; no access; no private contact','Use UK_CUSTODIAN_REQUEST_DRAFTS.md after visual verification and approval','high','draft only - do not send'],
 ['ACT-P13-005','Retrieve [1995] 1 VR 129 full text','Agent 08','library/paywalled access','BLOCKED','Victorian Reports/paywall; not in accessible sources this session','Law/court library or authorized database access','high','no request sent'],
 ['ACT-P13-006','Retrieve and verify R v Catanzariti [1995] SASC 5298 authoritative text','Agent 08','library/archive access','BLOCKED','Authoritative text not retrieved; identity to confirm','AustLII SA archive/State Library SA/authoritative DB','high','no request sent'],
 ['ACT-P13-007','SDNY/NARA/AGD/NAA follow-up for 400-page extradition package','Agent 07','external records access','PENDING_TRACKING','NAA sent; PROV148202 submitted 16 Nov 2026; SDNY draft not posted; no authenticated access','Track responses; refine non-duplicative drafts for approved submission only','critical','draft/track only - do not duplicate'],
 ['ACT-P13-008','Subscription/on-site archival and newspaper searches (SLV NewsBank, Gale, ProQuest, microfilm, ABC/NFSA etc.)','Agent 09','access','BLOCKED','No licensed/on-site access','On-site/library membership or institutional access; targeted 1993-1995/2000-2002/2010-2014 queries','medium','not started'],
]
out=os.path.join(base,r"reports\phase13\PHASE13_ACTION_AND_ACCESS_REGISTER.csv")
with open(out,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['action_id','action','related_agent_or_workstream','action_type','status','blocking_reason','next_lawful_route','priority','request_status_notes']); w.writerows(actions)

# Agent completion matrix
matrix=[
 ['01','S017 Visual Document Examiner','reports/phase13/agents/agent_01','BLOCKED','No','Requested pages inventoried; contact sheets/thumbnails/handoff created; no visual content inspection; OCR-vs-image not assessed','Human/vision-capable review of G01,G08-12,G17-21,G26,G32-37,G44-51,G53 with annotation checklist'],
 ['02','William Hamilton-Byrne Probate Chronology','reports/phase13/agents/agent_02','PARTIALLY_COMPLETED','N/A (no page images inspected)','Pathways searched; tertiary death-date lead noted; contradiction analysis and request draft prepared; no authoritative record retrieved','Obtain PROV/Supreme Court/BDM primary records; visually verify G36'],
 ['03','S017 Power of Attorney Documentary Trace','reports/phase13/agents/agent_03','PARTIALLY_COMPLETED','N/A','Transcription-based extraction and access pathways documented; item not visually confirmed; no PoA document recovered','Visual verify G36/full S017; lawful registry/custodian searches'],
 ['04','2012 UK Dispatch and Custody Investigation','reports/phase13/agents/agent_04','PARTIALLY_COMPLETED','N/A','Status-separated custody matrix created; limited public searches found no verified records; drafts prepared (not sent)','Visual verify G32-G37; lawful archive/court/land-registry pathways'],
 ['05','2019 Probate Inventory Examination','reports/phase13/agents/agent_05','BLOCKED','No','Transcription figures reconciled arithmetically; form labels/stamps/amendments not visually inspected','Visual inspection of G44-G51 and form semantics'],
 ['06','Will and Codicil Version Comparison','reports/phase13/agents/agent_06','BLOCKED','No','Comparison registers created; all elements UNABLE_TO_DETERMINE; no side-by-side visual/text comparison completed','Visual/text comparison of Will A/B/C and Codicil A/B including clause 10'],
 ['07','1993 Extradition Package Recovery','reports/phase13/agents/agent_07','PARTIALLY_COMPLETED','N/A','Custodian hypotheses/matrix/registers updated; request statuses preserved; no primary recovery or authenticated search','Track NAA/PROV; approved SDNY/NARA/AGD inquiries (draft-only)'],
 ['08','Authoritative Legal Decisions Researcher','reports/phase13/agents/agent_08','PARTIALLY_COMPLETED','N/A','Citation/index and project-source review completed; VR 129 and Catanzariti full texts unretrieved/unverified; S009/S014/S016 secondary review noted','Library/authoritative DB access for full texts'],
 ['09','Expanded Archival and Newspaper Research','reports/phase13/agents/agent_09','PARTIALLY_COMPLETED','N/A','Limited public discovery and access barriers documented; no new verified primary records recovered','Licensed/on-site searches (NewsBank/Gale/ProQuest/microfilm/ABC/NFSA/Hansard/Gazette)'],
 ['10','Independent Red-Team Reviewer','reports/phase13/agents/agent_10','COMPLETED','N/A','Independent challenge, unsupported-claim register, confidence reassessment, and corrections produced','Incorporate corrections in final phase outputs (done)'],
]
out=os.path.join(base,r"reports\phase13\PHASE13_AGENT_COMPLETION_MATRIX.csv")
with open(out,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['agent','role','output_folder','completion_status','visual_inspection_performed','actual_work_summary','next_required_action']); w.writerows(matrix)

print('master csvs written')
