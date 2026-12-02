
from __future__ import annotations
import os, csv, json, datetime
from typing import Any, Dict, List
from .provenance import sha256_file, utc_now, write_json, env_info
from . import pipeline
from .db import EvidenceDB

S017_FILES=[
 ('PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf','27402E8CCCD34127A7E7EE8455FBB28050754FC9CD48A82763F40CB084C9A830',25),
 ('PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00002.pdf','85193DC71C08377E2EA2042F5E9E615BB7F5518377D599E39657B0CCAF7BE6CB',25),
 ('PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00003.pdf','70288D41AD09B249576F9CE7AA43A331B295B8B469963FBD3965003ADF5EAEC9',7),
]

def run(workspace:str)->Dict[str,Any]:
    originals=os.path.join(workspace,'sources','originals')
    out_data=os.path.join(workspace,'data','phase16a','s017')
    renders=os.path.join(out_data,'renders')
    deriv=os.path.join(out_data,'derivatives')
    contacts=os.path.join(out_data,'contact_sheets')
    ocr_dir=os.path.join(out_data,'ocr')
    reports=os.path.join(workspace,'reports','phase16a')
    dbpath=os.path.join(workspace,'data','phase16a','db','visual_evidence.sqlite')
    for d in [renders,deriv,contacts,ocr_dir,reports,os.path.dirname(dbpath)]:
        os.makedirs(d, exist_ok=True)
    db=EvidenceDB(dbpath)
    page_rows=[]; uncertainty_rows=[]; comparison_rows=[]; hash_rows=[]; inventory=[]
    for fname, expected, expected_pages in S017_FILES:
        path=os.path.join(originals,fname)
        actual=sha256_file(path) if os.path.exists(path) else None
        match=(actual==expected) if actual else False
        info=pipeline.inspect_pdf(path) if os.path.exists(path) else None
        hash_rows.append({'file':fname,'expected_sha256':expected,'actual_sha256':actual,'match':match,'present':os.path.exists(path),'observed_pages': (info['page_count'] if info else None), 'expected_pages': expected_pages})
        if not os.path.exists(path) or not match or info is None:
            uncertainty_rows.append({'source':fname,'page':'ALL','flag':'SOURCE_INTEGRITY_ISSUE','severity':'high','message':'File missing or hash mismatch; not processed.','requires_human_review':'yes'})
            continue
        inventory.append(info)
        source_id=f"S017::{fname}"
        db.execute('INSERT OR REPLACE INTO sources(source_id,original_filename,original_path,original_hash,file_size,page_count,notes,created_at) VALUES (?,?,?,?,?,?,?,?)',
                   (source_id,fname,info['original_path'],actual,info['file_size'],info['page_count'],'S017 validation source',utc_now()))
        db.execute('INSERT OR REPLACE INTO documents(document_id,source_id,filename,path,hash,kind,metadata_json,created_at) VALUES (?,?,?,?,?,?,?,?)',
                   (source_id,source_id,fname,info['original_path'],actual,'pdf',json.dumps(info.get('pdf_metadata',{})),utc_now()))
        rendered_paths=[]
        for p in info['pages']:
            pn=p['page_number']
            page_id=f"{source_id}::p{pn:03d}"
            db.execute('INSERT OR REPLACE INTO pages(page_id,document_id,page_number,width,height,embedded_text_available,embedded_image_available,metadata_json) VALUES (?,?,?,?,?,?,?,?)',
                       (page_id,source_id,pn,p['width'],p['height'],1 if p['embedded_text_available'] else 0,1 if p.get('embedded_image_count',0)>0 else 0,json.dumps(p)))
            rend=pipeline.render_pdf_page(path,pn,renders,dpi=200)
            rendered_paths.append(rend['derivative_path'])
            db.execute('INSERT INTO image_derivatives(derivative_id,page_id,parent_path,parent_hash,derivative_path,derivative_hash,operation,parameters_json,tool,tool_version,created_at) VALUES (?,?,?,?,?,?,?,?,?,?,?)',
                       (f"der_{os.path.basename(rend['derivative_path'])}",page_id,rend['parent_path'],rend['parent_hash'],rend['derivative_path'],rend['derivative_hash'],rend['operation'],json.dumps(rend.get('parameters',{})),'pymupdf/fitz',json.dumps(rend),rend['created_at']))
            emb=pipeline.extract_page_text(path,pn)
            # OCR (may be unavailable)
            ocr=pipeline.compare_ocr_engines(rend['derivative_path'], lang='eng')
            ocr_path=os.path.join(ocr_dir, f"{os.path.splitext(fname)[0]}_p{pn:03d}_ocr.json")
            write_json(ocr_path, ocr)
            # regions/handwriting heuristics
            regions=pipeline.detect_document_regions(rend['derivative_path'])
            # heuristics for handwriting/stamp/signature/table flags
            reg_types=[r['region_type'] for r in regions.get('regions',[])]
            has_hw=('possible_handwritten_or_annotated_marks' in reg_types) or any('signature' in t for t in reg_types)
            has_stamp=any('stamp' in t for t in reg_types)
            has_table=any('table' in t for t in reg_types)
            # DB ocr runs
            for run in ocr.get('runs',[]):
                rid=f"ocr_{page_id}_{run.get('engine')}"
                db.execute('INSERT INTO OCR_runs(ocr_run_id,page_id,engine,engine_version,language,parameters_json,status,warnings_json,created_at) VALUES (?,?,?,?,?,?,?,?,?)',
                           (rid,page_id,run.get('engine'),str(run.get('engine_version','')), 'eng', '{}', run.get('status'), json.dumps(run.get('warnings',[])), utc_now()))
                db.execute('INSERT INTO OCR_results(ocr_result_id,ocr_run_id,raw_text,mean_confidence,word_count,result_json) VALUES (?,?,?,?,?,?)',
                           (rid+"_res",rid,run.get('raw_text'),run.get('mean_confidence'),run.get('word_count'),json.dumps(run)))
            for rg in regions.get('regions',[]):
                db.execute('INSERT INTO visual_regions(region_id,page_id,region_type,bbox_json,confidence,notes,detector,created_at) VALUES (?,?,?,?,?,?,?,?)',
                           (f"rg_{page_id}_{abs(hash(json.dumps(rg,sort_keys=True)))%10**8}",page_id,rg.get('region_type'),json.dumps(rg.get('bbox')),rg.get('confidence'),rg.get('notes'),'heuristic_opencv',utc_now()))
            available_ocr=[r for r in ocr.get('runs',[]) if r.get('available') and r.get('status')=='ok']
            ocr_status='ok' if available_ocr else 'unavailable'
            ocr_text_len=sum(len((r.get('raw_text') or '')) for r in available_ocr)
            warnings=[]
            if not available_ocr: warnings.append('No OCR engine available/executable; OCR not run.')
            if emb.get('embedded_text_available'): warnings.append('Embedded text layer present but S017 described as image-only scans; verify source nature.')
            page_rows.append({
                'source_file': fname,
                'page_number': pn,
                'page_id': page_id,
                'source_hash': actual,
                'render_path': rend['derivative_path'],
                'render_hash': rend['derivative_hash'],
                'embedded_text_available': emb.get('embedded_text_available'),
                'embedded_text_chars': len((emb.get('embedded_text') or '').strip()),
                'ocr_status': ocr_status,
                'ocr_engines_successful': len(available_ocr),
                'ocr_total_text_chars': ocr_text_len,
                'regions_detected_count': len(regions.get('regions',[])),
                'handwriting_or_signature_candidate': has_hw,
                'stamp_like_candidate': has_stamp,
                'table_like_candidate': has_table,
                'human_review_required': True,
                'visually_inspected_by_human': False,
                'notes': 'Rendered and heuristically analyzed; OCR unavailable unless engine executable. Not visually verified by human.',
                'warnings': ' | '.join(warnings + regions.get('warnings',[]))
            })
            uncertainty_rows.append({'source':fname,'page':pn,'flag':'NOT_HUMAN_VISUALLY_VERIFIED','severity':'high','message':'Page processed by pipeline but not visually inspected by a human; do not treat as visually verified.','requires_human_review':'yes'})
            if not available_ocr:
                uncertainty_rows.append({'source':fname,'page':pn,'flag':'OCR_UNAVAILABLE','severity':'medium','message':'No executable OCR engine; text content not machine-extracted.','requires_human_review':'yes'})
            if has_hw:
                uncertainty_rows.append({'source':fname,'page':pn,'flag':'HANDWRITING_OR_SIGNATURE_CANDIDATE','severity':'medium','message':'Heuristic candidate region(s) for handwriting/signature/annotation; tentative only, not transcription or author identification.','requires_human_review':'yes'})
        # contact sheet per file
        cs_path=os.path.join(contacts, f"{os.path.splitext(fname)[0]}_contact_sheet.png")
        cs=pipeline.generate_contact_sheet(rendered_paths, cs_path, cols=5, thumb_w=350)
        comparison_rows.append({'source':fname,'artifact':'contact_sheet','path':cs['contact_sheet_path'],'hash':cs['contact_sheet_hash'],'count':cs['image_count']})
    # exports/registers
    p1=os.path.join(reports,'PAGE_BY_PAGE_INSPECTION_REGISTER.csv')
    with open(p1,'w',newline='',encoding='utf-8') as f:
        if page_rows:
            w=csv.DictWriter(f, fieldnames=list(page_rows[0].keys())); w.writeheader(); w.writerows(page_rows)
        else:
            csv.writer(f).writerow(['empty'])
    p2=os.path.join(reports,'VISUAL_UNCERTAINTY_REGISTER.csv')
    with open(p2,'w',newline='',encoding='utf-8') as f:
        if uncertainty_rows:
            w=csv.DictWriter(f, fieldnames=list(uncertainty_rows[0].keys())); w.writeheader(); w.writerows(uncertainty_rows)
        else:
            csv.writer(f).writerow(['empty'])
    write_json(os.path.join(out_data,'s017_hash_verification.json'), hash_rows)
    write_json(os.path.join(out_data,'s017_inventory.json'), inventory)
    write_json(os.path.join(out_data,'s017_contact_sheets.json'), comparison_rows)
    # DB exports
    for t in ['sources','documents','pages','image_derivatives','OCR_runs','OCR_results','visual_regions','visual_observations','document_comparisons','processing_events','human_verifications','uncertainty_flags','agent_requests','tool_execution_logs','handwriting_transcriptions']:
        try: db.export_table_csv(t, os.path.join(workspace,'data','phase16a','exports',f'{t}.csv'))
        except Exception: pass
    db.close()
    summary={'timestamp':utc_now(),'hash_verification':hash_rows,'total_pages_processed':len(page_rows),'page_register':p1,'uncertainty_register':p2,'db':dbpath,'renders_dir':renders,'contact_sheets_dir':contacts,'ocr_dir':ocr_dir,'environment':env_info()}
    write_json(os.path.join(out_data,'s017_run_summary.json'), summary)
    return summary
