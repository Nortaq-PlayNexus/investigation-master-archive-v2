import os,csv,hashlib,datetime
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
def sha(p):
    h=hashlib.sha256();
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1024*1024),b''): h.update(c)
    return h.hexdigest().upper()

# unresolved lead register from phase12 new_leads + key phase11/12 gaps
rows=[]
# phase12 leads
p=os.path.join(base,r"data\phase12\new_leads.csv")
with open(p,newline='',encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        rows.append({
            'lead_id':r.get('stable_id',''), 'title':r.get('lead_title',''), 'source_phase':'phase12', 'source_refs':r.get('source_id',''),
            'original_relative_path':r.get('original_relative_path',''), 'page_or_paragraph':r.get('precise_page_or_paragraph',''),
            'current_status':r.get('current_status',''), 'evidence_class':r.get('evidence_class',''), 'confidence':r.get('confidence',''),
            'blocking_dependency':r.get('blocking_dependency',''), 'next_action':r.get('next_action',''), 'priority':'critical/high/medium per lead', 'notes':r.get('notes','')
        })
# add phase13-specific visual/verification gaps
extra=[
 ('P13-L-VIS-001','S017 requested pages visual inspection','phase13','S017 page images','sources/extracted_text/S017_page_images/','G01,G08-12,G17-21,G26,G32-37,G44-51,G53','BLOCKED','PRIMARY_RECORD_NOT_INSPECTED','low','No human/vision-capable image inspection in-session; Tesseract binary unavailable for OCR','Create handoff package/contact sheets and obtain qualified visual review on copies','critical','OCR/transcription aids exist but cannot substitute for visual verification.'),
 ('P13-L-BASE-001','Protected-file integrity baseline comparison','phase13','phase11 baseline','reports/phase11/omnisearch/PROTECTED_BASELINE_INVENTORY.csv','','COMPLETED_WITH_SCOPE_LIMIT','PROJECT NOTES','high','Baseline covers 206 entries present; not a universal proof of no other changes','See PHASE13_INPUT_INTEGRITY.csv and hash report','medium','206/206 matched against available baseline rows.'),
 ('P13-L-AUTH-001','Authenticated court/archive/registry access unavailable','phase13','external custodians','','','BLOCKED','NOT_ACCESSIBLE','high','No PACER/SDNY/NARA/BDM/land registry/subscription DB credentials or access','Prepare drafts only; lawful access pathways documented','critical','403/paywall/credential barriers expected/observed historically.'),
]
for e in extra:
    rows.append(dict(zip(['lead_id','title','source_phase','source_refs','original_relative_path','page_or_paragraph','current_status','evidence_class','confidence','blocking_dependency','next_action','priority','notes'],e)))
out=os.path.join(base,r"data\phase13\PHASE13_UNRESOLVED_LEAD_REGISTER.csv")
with open(out,'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print('leads',len(rows))
