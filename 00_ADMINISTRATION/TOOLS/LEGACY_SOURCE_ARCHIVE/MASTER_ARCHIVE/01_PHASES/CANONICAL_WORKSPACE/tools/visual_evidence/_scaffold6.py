import os
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family\tools\visual_evidence\tests"

def w(path,content):
    with open(path,'w',encoding='utf-8') as f: f.write(content)

w(os.path.join(base,'__init__.py'),'')
w(os.path.join(base,'test_visual_evidence.py'), r'''
import os, json, tempfile, unittest, hashlib, sys
sys.path.insert(0, r"C:\Users\PlayNexus\investigations\lake-eildon-the-family\tools\visual_evidence")
from visual_evidence import tool_bridge, pipeline
from visual_evidence.provenance import sha256_file
from visual_evidence.db import EvidenceDB

WS=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
S017=os.path.join(WS,'sources','originals','PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf')

def file_hash(p):
    h=hashlib.sha256();
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1024*1024),b''): h.update(c)
    return h.hexdigest().upper()

class TestVisualEvidence(unittest.TestCase):
    def test_inspect_pdf(self):
        res=tool_bridge.inspect_pdf(S017)
        self.assertTrue(res['ok'])
        self.assertEqual(res['result']['page_count'],25)
        self.assertEqual(res['result']['original_file_hash'],'27402E8CCCD34127A7E7EE8455FBB28050754FC9CD48A82763F40CB084C9A830')

    def test_missing_file(self):
        res=tool_bridge.inspect_pdf('C:/nope/missing.pdf')
        self.assertFalse(res['ok'])

    def test_invalid_page_render(self):
        with tempfile.TemporaryDirectory() as td:
            res=tool_bridge.render_pdf_page(S017, 999, td)
            self.assertFalse(res['ok'])

    def test_render_and_provenance(self):
        with tempfile.TemporaryDirectory() as td:
            before=file_hash(S017)
            res=tool_bridge.render_pdf_page(S017, 1, td, dpi=72)
            self.assertTrue(res['ok'])
            out=res['result']['derivative_path']
            self.assertTrue(os.path.exists(out))
            self.assertEqual(res['result']['parent_hash'], before)
            self.assertEqual(file_hash(S017), before) # original unchanged
            prov=tool_bridge.get_evidence_provenance(out)
            self.assertTrue(prov['ok'])
            self.assertEqual(prov['result']['sha256'], res['result']['derivative_hash'])

    def test_extract_page_text(self):
        res=tool_bridge.extract_page_text(S017,1)
        self.assertTrue(res['ok'])
        self.assertIn('embedded_text_available', res['result'])

    def test_ocr_unavailable_structured(self):
        with tempfile.TemporaryDirectory() as td:
            rend=tool_bridge.render_pdf_page(S017,1,td,dpi=72)['result']['derivative_path']
            res=tool_bridge.run_ocr(rend)
            self.assertTrue(res['ok'])
            runs=res['result']['runs']
            self.assertTrue(len(runs)>=1)
            # in audited env tesseract binary missing, others missing -> no ok run expected
            ok_runs=[r for r in runs if r.get('available') and r.get('status')=='ok']
            self.assertEqual(len(ok_runs),0)
            for r in runs:
                self.assertIn('status', r)
                self.assertIsNotNone(r.get('warnings'))

    def test_compare_ocr_engines(self):
        with tempfile.TemporaryDirectory() as td:
            rend=tool_bridge.render_pdf_page(S017,1,td,dpi=72)['result']['derivative_path']
            res=tool_bridge.compare_ocr_engines(rend)
            self.assertTrue(res['ok'])
            self.assertIn('comparison', res['result'])
            self.assertIsNone(res['result']['comparison']['distinct_nonempty_outputs'])

    def test_enhance_derivative_original_unchanged(self):
        with tempfile.TemporaryDirectory() as td:
            rend=tool_bridge.render_pdf_page(S017,1,td,dpi=72)['result']['derivative_path']
            before=file_hash(rend)
            orig_before=file_hash(S017)
            res=tool_bridge.enhance_document_image(rend, td, ['grayscale','contrast'], {'alpha':1.2})
            self.assertTrue(res['ok'])
            self.assertTrue(os.path.exists(res['result']['derivative_path']))
            self.assertEqual(file_hash(rend), before)
            self.assertEqual(file_hash(S017), orig_before)

    def test_detect_regions_and_handwriting_scaffold(self):
        with tempfile.TemporaryDirectory() as td:
            rend=tool_bridge.render_pdf_page(S017,1,td,dpi=72)['result']['derivative_path']
            reg=tool_bridge.detect_document_regions(rend)
            self.assertTrue(reg['ok'])
            self.assertIn('regions', reg['result'])
            hw=tool_bridge.inspect_handwriting(rend)
            self.assertTrue(hw['ok'])
            self.assertIsNone(hw['result']['tentative_transcription'])
            self.assertIn('warnings', hw['result'])

    def test_compare_images_and_contact_sheet(self):
        with tempfile.TemporaryDirectory() as td:
            r1=tool_bridge.render_pdf_page(S017,1,td,dpi=72)['result']['derivative_path']
            r2=tool_bridge.render_pdf_page(S017,2,td,dpi=72)['result']['derivative_path']
            cmp=tool_bridge.compare_document_images(r1,r2)
            self.assertTrue(cmp['ok'])
            self.assertIn('ahash_hamming_distance', cmp['result'])
            cs_path=os.path.join(td,'cs.png')
            cs=tool_bridge.generate_contact_sheet([r1,r2], cs_path, cols=2, thumb_w=100)
            self.assertTrue(cs['ok'])
            self.assertTrue(os.path.exists(cs_path))

    def test_dispatch_unknown(self):
        res=tool_bridge.dispatch('no_such_tool',{})
        self.assertFalse(res['ok'])

    def test_db_and_export(self):
        with tempfile.TemporaryDirectory() as td:
            dbp=os.path.join(td,'t.sqlite'); csvp=os.path.join(td,'sources.csv')
            db=EvidenceDB(dbp)
            db.execute('INSERT INTO sources(source_id,original_filename,original_path,original_hash,file_size,page_count,notes,created_at) VALUES (?,?,?,?,?,?,?,?)', ('s1','a.pdf','p','h',1,1,'n','t'))
            db.export_table_csv('sources', csvp)
            db.close()
            self.assertTrue(os.path.exists(dbp))
            self.assertTrue(os.path.exists(csvp))

    def test_page_metadata_invalid(self):
        res=tool_bridge.get_page_metadata(S017, 0)
        self.assertFalse(res['ok'])

    def test_original_hash_unchanged_after_operations(self):
        before=file_hash(S017)
        tool_bridge.inspect_pdf(S017)
        tool_bridge.extract_page_text(S017,1)
        self.assertEqual(file_hash(S017), before)

if __name__=='__main__':
    unittest.main(verbosity=2)
''')

w(os.path.join(base,'config.example.json'), r'''{
  "workspace": "C:\\Users\\PlayNexus\\investigations\\lake-eildon-the-family",
  "reports_dir": "reports\\phase16a",
  "data_dir": "data\\phase16a",
  "db_path": "data\\phase16a\\db\\visual_evidence.sqlite",
  "default_dpi": 200,
  "ocr": {
    "preferred_engines": ["tesseract", "easyocr", "paddleocr"],
    "language": "eng",
    "compare_engines": true,
    "fail_if_unavailable": false
  },
  "preprocessing": {
    "enabled": false,
    "operations": ["grayscale", "contrast", "denoise"]
  },
  "vision_adapter": {
    "provider": "none",
    "model": null,
    "endpoint": null,
    "api_key_env": null
  },
  "provenance": {
    "hash_algorithm": "sha256",
    "record_tool_versions": true
  }
}
''')

w(os.path.join(base,'AGENT_INTEGRATION.md'), r'''# Visual Evidence Agent Integration (Phase 16A)

## Goal
Allow text-only OpenCode agents to request analysis of scanned/historical documents via tools and receive traceable, evidence-bounded structured results.

## Integration methods
1. **Local Python tool bridge (implemented):** import/dispatch `visual_evidence.tool_bridge` or call CLI (`python -m visual_evidence.cli dispatch <tool> '<json>'`). Returns JSON envelopes.
2. **OpenCode/MCP:** no existing MCP visual-evidence server detected in-session. If OpenCode/MCP tool registration is available, wrap `tool_bridge.dispatch` as MCP tool handlers with identical names/schemas.

## Specialized agents (roles; must not modify source/shared historical registers)
- **Agent 01 Document Ingestion:** `inspect_pdf`, `get_page_metadata`, `get_evidence_provenance`; inventory/hash/metadata.
- **Agent 02 OCR Researcher:** `render_pdf_page`, `run_ocr`, `compare_ocr_engines`, `extract_page_text`; preserve raw outputs/conflicts.
- **Agent 03 Handwriting Researcher:** `inspect_handwriting`, `detect_document_regions`; tentative/uncertain only, flag illegible, require human review.
- **Agent 04 Image Forensics Researcher:** `enhance_document_image`, `compare_document_images`, `generate_contact_sheet`; observations not fraud proof.
- **Agent 05 Historical Document Analyst:** region/layout/stamp/table observations via tool results; interpretations labeled and evidence-bounded.
- **Agent 06 Provenance Auditor:** verify hashes, source-derivative chains, DB/exports consistency.
- **Agent 07 Visual Evidence Red Team:** challenge OCR/region conclusions, highlight uncertainty and engine disagreement.
- **Agent 08 Human Verification Coordinator:** produce queues from `VISUAL_UNCERTAINTY_REGISTER.csv`/DB `uncertainty_flags`; record decisions only in `human_verifications` (separate from machine output).

## Rules for agents
- Treat tool output as machine-generated observation unless human-verified or corroborated by primary records.
- Never claim native vision. Never invent text, dates, names, signatures, or confidence.
- Cite `source_identifier`, `page_number`, region bbox, hashes/paths in findings.
''')

print('tests/config/docs written')
