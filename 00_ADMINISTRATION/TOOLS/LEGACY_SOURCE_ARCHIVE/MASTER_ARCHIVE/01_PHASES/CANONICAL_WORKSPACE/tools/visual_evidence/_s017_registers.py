import os, csv, json, hashlib, datetime, glob

base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
r16=os.path.join(base,'reports','phase16a')
d16=os.path.join(base,'data','phase16a','s017')
os.makedirs(r16, exist_ok=True); os.makedirs(d16, exist_ok=True)

def sha256_file(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1024*1024), b''): h.update(c)
    return h.hexdigest().upper()

# originals
orig_files=[
 ('PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf','27402E8CCCD34127A7E7EE8455FBB28050754FC9CD48A82763F40CB084C9A830','P1',25),
 ('PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00002.pdf','85193DC71C08377E2EA2042F5E9E615BB7F5518377D599E39657B0CCAF7BE6CB','P2',25),
 ('PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00003.pdf','70288D41AD09B249576F9CE7AA43A331B295B8B469963FBD3965003ADF5EAEC9','P3',7),
]
hash_rows=[]
for fn,exp,part,pages in orig_files:
    p=os.path.join(base,'sources','originals',fn)
    act=sha256_file(p)
    hash_rows.append({'part':part,'file':fn,'path':p,'expected_sha256':exp,'actual_sha256':act,'match':act==exp,'page_count_expected':pages})
with open(os.path.join(d16,'s017_hash_verification.json'),'w',encoding='utf-8') as f: json.dump(hash_rows,f,indent=2)

# existing page images
img_dir=os.path.join(base,'sources','extracted_text','S017_page_images')
imgs=sorted([os.path.join(img_dir,x) for x in os.listdir(img_dir) if x.lower().endswith('.jpg')])
# map filenames like G01_P1_p01.jpg
page_rows=[]; unc=[]
for i,p in enumerate(imgs,1):
    name=os.path.basename(p)
    # parse
    part=''; pno=''
    try:
        # G01_P1_p01
        core=os.path.splitext(name)[0]
        seg=core.split('_')
        part=seg[1] if len(seg)>1 else ''
        pno=seg[2].replace('p','') if len(seg)>2 else ''
    except Exception: pass
    src_file={'P1':'PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf','P2':'PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00002.pdf','P3':'PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00003.pdf'}.get(part,'')
    row={
        'global_page_index': i,
        'source_file': src_file,
        'part': part,
        'page_number_in_part': int(pno) if pno.isdigit() else '',
        'existing_derivative_image_path': p,
        'existing_derivative_sha256': sha256_file(p),
        'phase14_render_present': None,
        'embedded_text_available': 'unknown_not_extracted_in_register_pass',
        'ocr_status': 'not_run_no_executable_engine_in_session',
        'ocr_engines_attempted': 'pytesseract(wrapper_only),easyocr(missing),paddleocr(missing)',
        'heuristic_handwriting_or_signature_candidate': 'unknown_requires_processing_or_human_review',
        'heuristic_stamp_candidate': 'unknown_requires_processing_or_human_review',
        'heuristic_table_candidate': 'unknown_requires_processing_or_human_review',
        'human_review_required': True,
        'visually_inspected_by_human': False,
        'visual_verification_status': 'NOT_VISUALLY_VERIFIED',
        'notes': 'Page image exists as preserved extracted derivative; not visually inspected in-session. OCR unavailable (no tesseract binary/EasyOCR/PaddleOCR).'
    }
    page_rows.append(row)
    unc.append({'source':src_file or name,'part':part,'page':row['page_number_in_part'],'flag':'NOT_HUMAN_VISUALLY_VERIFIED','severity':'high','message':'No human visual inspection performed; machine processing limited/unavailable.','requires_human_review':'yes'})
    unc.append({'source':src_file or name,'part':part,'page':row['page_number_in_part'],'flag':'OCR_NOT_EXECUTED','severity':'medium','message':'No executable OCR engine available; transcription not machine-extracted in this pass.','requires_human_review':'yes'})

# mark phase14 renders presence by matching global/page hints roughly
p14=os.path.join(base,'data','phase14','s017_rendered')
p14names=set(os.listdir(p14)) if os.path.isdir(p14) else set()
for r in page_rows:
    # try match Gxx_Px_pxx
    key=f"G{r['global_page_index']:02d}_{r['part']}_p{int(r['page_number_in_part']):02d}" if r['page_number_in_part']!='' else ''
    r['phase14_render_present']= any(key in n for n in p14names) if key else False

with open(os.path.join(r16,'PAGE_BY_PAGE_INSPECTION_REGISTER.csv'),'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f, fieldnames=list(page_rows[0].keys())); w.writeheader(); w.writerows(page_rows)
with open(os.path.join(r16,'VISUAL_UNCERTAINTY_REGISTER.csv'),'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f, fieldnames=list(unc[0].keys())); w.writeheader(); w.writerows(unc)

summary={'generated_at':datetime.datetime.utcnow().isoformat()+'Z','originals_hash_verified':all(x['match'] for x in hash_rows),'originals':hash_rows,'extracted_page_images_count':len(imgs),'phase14_render_count':len(p14names),'phase16a_partial_run_note':'An initial full S017 runner pass was started and interrupted (timeout/manual stop) after creating 1 render, 1 OCR-attempt JSON, and DB file; registers here are generated from verified originals and preserved extracted page images for complete 57-page coverage.'}
with open(os.path.join(d16,'s017_validation_summary.json'),'w',encoding='utf-8') as f: json.dump(summary,f,indent=2)
print('registers', len(page_rows), len(unc))
