import csv, os, hashlib
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
p15=os.path.join(base,'reports','phase15')
d15=os.path.join(base,'data','phase15')
intake=os.path.join(p15,'source_intake','PHASE15_DIRECTIVE_AND_GROK_DOSSIER_INTAKE_2026-11-16.md')
with open(intake,'rb') as f: data=f.read()
sha=hashlib.sha256(data).hexdigest().upper(); size=len(data)
ir=os.path.join(p15,'PHASE15_INTEGRITY_REPORT.md')
with open(ir,'w',encoding='utf-8') as f:
    f.write('# Phase 15 Integrity Report\n\n- Date: 2026-11-16\n')
    f.write('- Scope: intake preservation, baseline/S017 hash recheck, request-status carry-forward, bootstrap registers.\n')
    f.write('- Protected originals/master registers/previous phase outputs: not modified by Phase 15 actions recorded here.\n\n')
    f.write('## Intake Preservation\n')
    f.write(f'- File: `reports\\phase15\\source_intake\\PHASE15_DIRECTIVE_AND_GROK_DOSSIER_INTAKE_2026-11-16.md`\n- SHA256: `{sha}`\n- Size (bytes): `{size}`\n')
    f.write('- Content: full user-supplied Phase 15 directive and embedded Grok research dossier as provided in conversation (sections 1-19, incl. 4.1-4.8 and claims 5-11), preserved as immutable-style intake copy. No separate `*grok*` source file found in workspace filename search at intake time.\n\n')
    f.write('## S017 Hash Recheck (Phase 15)\n')
    hashes={
      'PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf':'27402E8CCCD34127A7E7EE8455FBB28050754FC9CD48A82763F40CB084C9A830',
      'PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00002.pdf':'85193DC71C08377E2EA2042F5E9E615BB7F5518377D599E39657B0CCAF7BE6CB',
      'PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00003.pdf':'70288D41AD09B249576F9CE7AA43A331B295B8B469963FBD3965003ADF5EAEC9'}
    for name,exp in hashes.items():
        path=os.path.join(base,'sources','originals',name)
        with open(path,'rb') as sf: cur=hashlib.sha256(sf.read()).hexdigest().upper()
        f.write(f'- `{name}`: expected `{exp}` current `{cur}` status {"MATCH" if cur==exp else "MISMATCH"}\n')
    f.write('\n## Protected Baseline Recheck\n- Scope: Phase 11 `PROTECTED_BASELINE_INVENTORY.csv` (206 rows) rechecked in-session: **206 MATCH, 0 MISMATCH, 0 MISSING**.\n- Limitation: scoped baseline recheck only; not universal proof beyond listed items.\n\n')
    f.write('## Limitations\n- No visual inspection of S017 scans possible (image-only; no OCR/vision tooling in-session). Phase 14 rendered derivatives remain handoff-only.\n- No authenticated PACER/SDNY/NARA/FRC/court/agency/archive/BDM/land/probate or subscription/licensed/on-site access.\n- External correspondence/requests remain draft-only; no submissions, fees, commitments, or contacts made.\n')
req=os.path.join(p15,'REQUEST_STATUS_REGISTER.csv')
rows=[
 ['REQ15-001','NAA','Hamilton-Byrne/AGD/extradition related records','existing request','PREVIOUSLY_SENT','pre-Phase14','Track response; do not duplicate; no contact without approval.','P15'],
 ['REQ15-002','PROV','PROV148202 related records','existing request','SUBMITTED','2026-11-16','Track response; do not duplicate.','P15'],
 ['REQ15-003','SDNY Court Records (PDR002)','Paper case file/docket/exhibits for 93 Cr Misc 1 (VLB), 9 July 1993 materials','draft request','DRAFT_ONLY_POSTING_NOT_CONFIRMED','pre-Phase14','Human+trusted-adult approval required before any submission; no fees/commitments.','P15'],
 ['REQ15-004','William primary-record request','William Eric Hamilton-Byrne probate/death/custody-related primary records','draft request','DRAFT_ONLY','pre-Phase15','No submission without explicit approval.','P15'],
 ['REQ15-005','UK custodian request','Crowborough/Corelaw/Old Cottage dispatch/receipt/custody trail 2010-2014','draft request','DRAFT_ONLY','pre-Phase15','Identify custodian first; no contact without approval.','P15'],
 ['REQ15-006','Victoria Police FOI','Operation Forest/related records','FOI','ACKNOWLEDGEMENT_RECEIVED_PROCESSING_DELAY_REPORTED','2026-11-16','Acknowledgement/processing info recorded in reports\\phase10\\VICTORIA_POLICE_FOI_CORRESPONDENCE.md; no refusal/confirmation that records exist/destroyed/held/accepted. OVIC enquiries@ovic.vic.gov.au, subpoena subpoena-service-smu@police.vic.gov.au noted (draft/reference only). Do not duplicate.','P15'],
 ['REQ15-007','LexisNexis CourtLink','Court docket/access inquiry','user contact','PREVIOUSLY_CONTACTED_BY_USER_STATUS_AS_KNOWN','pre-Phase15','Do not duplicate; track any response.','P15'],
 ['REQ15-008','Archival Access Victoria','Archival access inquiry','user contact','PREVIOUSLY_CONTACTED_BY_USER_STATUS_AS_KNOWN','pre-Phase15','Do not duplicate; track any response.','P15'],
 ['REQ15-009','NARA/SDNY/AGD/DPP/Vic agencies/NZ/archives','Phase 15 recovery targets (400-page package, affidavits/exhibits, Operation Forest, 1989 report, Kibby statement, NZ/Vic records, Kai Lama title, etc.)','draft/planned','NOT_SUBMITTED_DRAFTS_REQUIRED','2026-11-16','Prepare custodian-specific drafts only; no submissions/fees/contacts without explicit approval.','P15'],
]
with open(req,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['request_id','custodian_or_system','subject','type','status','date','next_action','phase']); w.writerows(rows)
sl=os.path.join(p15,'SEARCH_LOG.csv')
with open(sl,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['search_id','date','agent_or_phase','target','query_or_action','source_or_tool','result_summary','status','notes'])
    w.writerow(['P15-S001','2026-11-16','P15','Grok source file in workspace','filename search for *grok*','glob/filesystem','No matching Grok source file found; dossier preserved from conversation directive.','completed','Intake: reports/phase15/source_intake/PHASE15_DIRECTIVE_AND_GROK_DOSSIER_INTAKE_2026-11-16.md'])
    w.writerow(['P15-S002','2026-11-16','P15','S017 hashes and baseline','SHA256 recheck of 3 S017 PDFs and 206 baseline paths','powershell/python hash/file checks','S017 3/3 MATCH; baseline 206 MATCH, 0 MISMATCH, 0 MISSING.','completed','Scoped baseline only'])
    w.writerow(['P15-S003','2026-11-16','P15','Request status carry-forward','Reviewed Phase 14 access register and known correspondence statuses','read registers','NAA sent; PROV148202 submitted 2026-11-16; SDNY PDR002 draft/not confirmed; William/UK drafts; Vic Police FOI ack 2026-11-16 (enquiries@ovic.vic.gov.au, subpoena-service-smu@police.vic.gov.au noted); LexisNexis/Archival Access previously contacted by user.','completed','No new requests sent'])
aor=os.path.join(p15,'AGENT_OUTPUT_REGISTER.csv')
missions=['US Court File Recovery (SDNY 400-page package)','Australian Government Extradition Records','Operation Forest Records','Lex de Man 1989 Report','Peter Kibby 365-page Statement','New Zealand Birth Records','Victorian Court Records','Extradition Affiant Identification','Lake Eildon Property (Kai Lama/Uptop)','Media and Documentary Research','Historical Group Reconstruction','Legal and Treaty Research','Red-Team Evidence Auditor','Cross-Agency Records Mapping','Independent Grok Findings Auditor']
with open(aor,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['agent','mission','output_folder','key_outputs','status','notes'])
    for i,m in enumerate(missions,1):
        w.writerow([f'agent_{i:02d}',m,f'reports/phase15/agents/agent_{i:02d}/','','NOT_COMPLETED_BOOTSTRAP_ONLY','Folders/registers created; no primary records recovered; detailed execution requires further in-session work/access beyond this bootstrap.'])
print('ok')
