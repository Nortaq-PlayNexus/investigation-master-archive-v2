import os
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family\tools\visual_evidence\visual_evidence"

def w(path,content):
    with open(path,'w',encoding='utf-8') as f: f.write(content)

w(os.path.join(base,'tool_bridge.py'), r'''
from __future__ import annotations
import os, json, traceback
from typing import Any, Dict, List, Optional
from . import pipeline
from .provenance import sha256_file, utc_now, env_info

# Tool interface for text-only agents. Returns structured dicts (JSON-serializable).
# Does NOT provide native vision; provides external processing results with provenance/uncertainty.

def _wrap(tool:str, fn, **kwargs):
    try:
        res = fn(**kwargs)
        if isinstance(res, dict):
            res.setdefault('tool', tool)
            res.setdefault('processing_timestamp', utc_now())
        return {'ok': True, 'tool': tool, 'result': res, 'warnings': (res.get('warnings') if isinstance(res,dict) else None)}
    except Exception as e:
        return {'ok': False, 'tool': tool, 'error': str(e), 'traceback': traceback.format_exc(limit=5), 'processing_timestamp': utc_now()}

def inspect_pdf(pdf_path:str): return _wrap('inspect_pdf', pipeline.inspect_pdf, pdf_path=pdf_path)

def render_pdf_page(pdf_path:str, page_number:int, out_dir:str, dpi:int=200):
    return _wrap('render_pdf_page', pipeline.render_pdf_page, pdf_path=pdf_path, page_number=page_number, out_dir=out_dir, dpi=dpi)

def extract_page_text(pdf_path:str, page_number:int):
    return _wrap('extract_page_text', pipeline.extract_page_text, pdf_path=pdf_path, page_number=page_number)

def run_ocr(image_path:str, engine_name:Optional[str]=None, lang:str='eng'):
    return _wrap('run_ocr', pipeline.run_ocr, image_path=image_path, engine_name=engine_name, lang=lang)

def compare_ocr_engines(image_path:str, lang:str='eng'):
    return _wrap('compare_ocr_engines', pipeline.compare_ocr_engines, image_path=image_path, lang=lang)

def enhance_document_image(in_path:str, out_dir:str, operations:List[str], params:Optional[Dict[str,Any]]=None):
    from .preprocess import enhance_image as _enh
    return _wrap('enhance_document_image', _enh, in_path=in_path, out_dir=out_dir, operations=operations, params=params)

def detect_document_regions(image_path:str):
    return _wrap('detect_document_regions', pipeline.detect_document_regions, image_path=image_path)

def extract_tables(image_path:str):
    # Heuristic wrapper: returns table_like regions; no guaranteed table extraction.
    def _f(image_path):
        det = pipeline.detect_document_regions(image_path)
        tables=[r for r in det.get('regions',[]) if r.get('region_type')=='table_like_region']
        return {'source_image': os.path.abspath(image_path),'operation':'extract_tables','tables_detected':tables,'count':len(tables),'warnings':['Heuristic detection only; table structure/content not reliably extracted. Human review required.'],'created_at':utc_now()}
    return _wrap('extract_tables', _f, image_path=image_path)

def inspect_handwriting(image_path:str):
    # No handwriting recognition engine installed/verified in default env; provide uncertainty-bounded observation scaffold.
    def _f(image_path):
        det = pipeline.detect_document_regions(image_path)
        candidates=[r for r in det.get('regions',[]) if 'handwritten' in r.get('region_type','') or 'signature' in r.get('region_type','')]
        return {
            'source_image': os.path.abspath(image_path),
            'operation':'inspect_handwriting',
            'printed_vs_handwritten': 'UNKNOWN_HEURISTIC_ONLY',
            'tentative_transcription': None,
            'uncertain_characters': [],
            'alternative_readings': [],
            'illegible_sections': [],
            'regions_of_interest': candidates,
            'warnings':['No verified handwriting recognition engine available. Output is not a transcription and not author identification. Original image must be reviewed by human.'],
            'created_at': utc_now(),
        }
    return _wrap('inspect_handwriting', _f, image_path=image_path)

def compare_document_images(left_path:str, right_path:str):
    return _wrap('compare_document_images', pipeline.compare_document_images, left_path=left_path, right_path=right_path)

def generate_contact_sheet(image_paths:List[str], out_path:str, cols:int=5, thumb_w:int=400):
    return _wrap('generate_contact_sheet', pipeline.generate_contact_sheet, image_paths=image_paths, out_path=out_path, cols=cols, thumb_w=thumb_w)

def get_page_metadata(pdf_path:str, page_number:int):
    def _f(pdf_path,page_number):
        info=pipeline.inspect_pdf(pdf_path)
        for p in info.get('pages',[]):
            if p['page_number']==page_number:
                return {'source_identifier':info['source_identifier'],'page_number':page_number,'page_metadata':p,'document_hash':info['original_file_hash']}
        raise IndexError('page not found')
    return _wrap('get_page_metadata', _f, pdf_path=pdf_path, page_number=page_number)

def get_evidence_provenance(path:str):
    def _f(path):
        if not os.path.exists(path): raise FileNotFoundError(path)
        return {'path':os.path.abspath(path),'sha256':sha256_file(path),'size':os.path.getsize(path),'exists':True,'timestamp':utc_now()}
    return _wrap('get_evidence_provenance', _f, path=path)

def export_visual_analysis_report(report:Dict[str,Any], out_path:str):
    def _f(report,out_path):
        os.makedirs(os.path.dirname(out_path) or '.', exist_ok=True)
        with open(out_path,'w',encoding='utf-8') as f:
            json.dump(report,f,indent=2,ensure_ascii=False)
        return {'out_path':os.path.abspath(out_path),'sha256':sha256_file(out_path)}
    return _wrap('export_visual_analysis_report', _f, report=report, out_path=out_path)

TOOLS = {
 'inspect_pdf': inspect_pdf,
 'render_pdf_page': render_pdf_page,
 'extract_page_text': extract_page_text,
 'run_ocr': run_ocr,
 'compare_ocr_engines': compare_ocr_engines,
 'enhance_document_image': enhance_document_image,
 'detect_document_regions': detect_document_regions,
 'extract_tables': extract_tables,
 'inspect_handwriting': inspect_handwriting,
 'compare_document_images': compare_document_images,
 'generate_contact_sheet': generate_contact_sheet,
 'get_page_metadata': get_page_metadata,
 'get_evidence_provenance': get_evidence_provenance,
 'export_visual_analysis_report': export_visual_analysis_report,
}

def dispatch(tool_name:str, args:Dict[str,Any])->Dict[str,Any]:
    fn=TOOLS.get(tool_name)
    if not fn:
        return {'ok':False,'error':f'unknown tool {tool_name}','available_tools':sorted(TOOLS.keys())}
    return fn(**(args or {}))
''')

w(os.path.join(base,'s017_runner.py'), r'''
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
''')
print('tool bridge and s017 runner written')
