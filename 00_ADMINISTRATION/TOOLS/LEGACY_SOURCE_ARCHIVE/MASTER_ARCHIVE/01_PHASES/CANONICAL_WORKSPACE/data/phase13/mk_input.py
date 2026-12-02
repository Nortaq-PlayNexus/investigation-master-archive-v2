import os,csv,hashlib
from pypdf import PdfReader
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1024*1024),b''): h.update(c)
    return h.hexdigest().upper()

rows=[]
# S017 images
imgdir=os.path.join(base,r"sources\extracted_text\S017_page_images")
for fn in sorted(os.listdir(imgdir)):
    if not fn.lower().endswith('.jpg'): continue
    fp=os.path.join(imgdir,fn)
    rows.append({
        'source_id':'S017','filename':fn,'relative_path':'sources/extracted_text/S017_page_images/'+fn,
        'source_type':'derived_page_image_jpg','original_or_derivative':'derivative (from scan PDFs)','sha256':sha(fp),
        'bytes':os.path.getsize(fp),'page_count':'1 image','existing_ocr_transcription_availability':'Yes (Complete_Archive_Text/Research_Notes/RAW_OCR text aids; alignment unverified)',
        'visual_inspection_status':'NOT_VISUALLY_INSPECTED_IN_SESSION','known_dependencies':'S017 PDFs part00001-00003; extracted text aids',
        'outstanding_verification_requirements':'Qualified visual inspection of dates/names/stamps/signatures/handwriting/strike-throughs/marginalia/annexures/certification; OCR-vs-image comparison'
    })
# S017 PDFs and key originals/texts
key=[
 ('S017','sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf','original_scan_pdf','original'),
 ('S017','sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00002.pdf','original_scan_pdf','original'),
 ('S017','sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00003.pdf','original_scan_pdf','original'),
 ('S017','sources/S017_PROV_9BF05092_probate_Anne_Hamilton-Byrne.md','source_note_md','derivative note'),
 ('S017','sources/extracted_text/PROV_9BF05092_Complete_Archive_Text.txt','extracted_text_ocr_transcription','derivative'),
 ('S017','sources/extracted_text/PROV_9BF05092_Research_Notes.txt','extracted_text_notes','derivative'),
 ('S017','sources/extracted_text/PROV_9BF05092_RAW_OCR.txt','extracted_text_raw_ocr','derivative'),
 ('S009','sources/S009_extradition_1993.md','source_note_md','derivative note'),
 ('S009','sources/originals/Extradition_HamiltonByrne_831FSupp287_leagle.html','secondary_capture_html','derivative capture'),
 ('S002','sources/S002_cusack_2025.md','source_note_md','derivative note'),
 ('S002','sources/originals/S002_cusack_2025.pdf','original_source_pdf','original (as stored)'),
 ('PROJECT','reports/phase11/omnisearch/PROTECTED_BASELINE_INVENTORY.csv','baseline_inventory_csv','derivative/project record'),
 ('PROJECT','reports/phase12/PHASE12_EXECUTIVE_SUMMARY.md','phase12_report','derivative/project record'),
]
for sid,rel,stype,od in key:
    fp=os.path.join(base,rel.replace('/',os.sep))
    if not os.path.exists(fp): continue
    pc='n/a'
    if rel.lower().endswith('.pdf'):
        try: pc=str(len(PdfReader(fp).pages))
        except: pc='unknown'
    ocr='n/a'
    vis='N/A'
    if sid=='S017' and 'PROV_9BF05092' in rel and rel.lower().endswith('.pdf'):
        ocr='Yes (derived text aids exist)'; vis='NOT_VISUALLY_INSPECTED_IN_SESSION (scan PDF)'
    elif 'Complete_Archive' in rel or 'RAW_OCR' in rel or 'Research_Notes' in rel:
        ocr='This is OCR/transcription text'; vis='TEXT_ONLY_NOT_VISUAL_PROOF'
    rows.append({'source_id':sid,'filename':os.path.basename(fp),'relative_path':rel,'source_type':stype,'original_or_derivative':od,'sha256':sha(fp),'bytes':os.path.getsize(fp),'page_count':pc,'existing_ocr_transcription_availability':ocr,'visual_inspection_status':vis,'known_dependencies':'see data/phase12/source_dependencies.csv and phase reports','outstanding_verification_requirements':'Verify against authoritative/original records as applicable; S017 requires visual inspection'})

out=os.path.join(base,r"reports\phase13\PHASE13_INPUT_INTEGRITY.csv")
with open(out,'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print('rows',len(rows))
