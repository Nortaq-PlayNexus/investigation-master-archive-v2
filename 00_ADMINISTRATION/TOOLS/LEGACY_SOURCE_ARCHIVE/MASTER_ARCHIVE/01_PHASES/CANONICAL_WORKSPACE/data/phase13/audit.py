import os, csv, hashlib, json
from datetime import datetime
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1024*1024),b''): h.update(c)
    return h.hexdigest().upper()

# integrity compare against phase11 baseline
bpath=os.path.join(base,r"reports\phase11\omnisearch\PROTECTED_BASELINE_INVENTORY.csv")
rows=[]
with open(bpath,newline='',encoding='utf-8-sig') as f:
    r=csv.DictReader(f)
    bfields=r.fieldnames
    for row in r: rows.append(row)
out=[]
mismatch=missing=okc=0
for row in rows:
    rel=row.get('Path') or row.get('path') or ''
    # try as relative to base
    cand=os.path.join(base, rel.replace('/',os.sep))
    exp=(row.get('SHA256') or '').upper()
    status=''; act=''; size=''; note=''
    if os.path.exists(cand):
        act=sha(cand); size=os.path.getsize(cand)
        if exp and act==exp: status='MATCH'; okc+=1
        elif exp: status='MISMATCH'; mismatch+=1; note='hash differs from baseline'
        else: status='NO_BASELINE_HASH'; note='baseline row missing SHA256'
    else:
        status='MISSING'; missing+=1; note='file not found at baseline relative path'
    out.append({'baseline_path':rel,'resolved_path':cand if os.path.exists(cand) else '', 'baseline_sha256':exp,'actual_sha256':act,'baseline_bytes':row.get('Bytes',''),'actual_bytes':size,'baseline_lastwrite':row.get('LastWrite',''),'category':row.get('Category',''),'status':status,'notes':note})
outp=os.path.join(base,r"data\phase13\PHASE13_INPUT_INTEGRITY.csv")
with open(outp,'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0].keys()))
    w.writeheader(); w.writerows(out)
print('baseline_fields',bfields)
print('rows',len(out),'match',okc,'mismatch',mismatch,'missing',missing)
# page counts for S017 PDFs
try:
    from pypdf import PdfReader
    pdfs=[r"sources\originals\PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf",r"sources\originals\PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00002.pdf",r"sources\originals\PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00003.pdf"]
    for p in pdfs:
        fp=os.path.join(base,p)
        if os.path.exists(fp):
            print('PDF',p, 'pages', len(PdfReader(fp).pages), 'sha', sha(fp))
except Exception as e:
    print('pdf_err',e)
