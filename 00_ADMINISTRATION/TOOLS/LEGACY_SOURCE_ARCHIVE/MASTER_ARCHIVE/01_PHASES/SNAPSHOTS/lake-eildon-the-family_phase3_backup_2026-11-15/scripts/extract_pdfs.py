import argparse, csv, hashlib, json, os, sys, traceback
from datetime import datetime, timezone
from pathlib import Path


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--manifest', required=True)
    ap.add_argument('--outdir', required=True)
    ap.add_argument('--report', required=True)
    args = ap.parse_args()
    try:
        from pypdf import PdfReader
    except Exception as e:
        print('pypdf import failed:', e, file=sys.stderr)
        sys.exit(2)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    report_rows = []
    with open(args.manifest, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            src = Path(row['source_path'])
            sid = row['source_id']
            rec = {
                'source_id': sid,
                'source_path': str(src),
                'exists': src.exists(),
                'sha256': sha256_file(src) if src.exists() else '',
                'size_bytes': src.stat().st_size if src.exists() else '',
                'pages': '',
                'metadata': '',
                'extracted_chars': 0,
                'status': '',
                'output_text': '',
                'output_json': '',
                'error': '',
                'notes': '',
            }
            txt_path = outdir / f"{sid}_extracted.txt"
            json_path = outdir / f"{sid}_extracted.json"
            try:
                if not src.exists():
                    raise FileNotFoundError(str(src))
                r = PdfReader(str(src))
                meta = {}
                try:
                    if r.metadata:
                        for k, v in r.metadata.items():
                            meta[str(k)] = None if v is None else str(v)
                except Exception as me:
                    meta['_error'] = str(me)
                pages_out = []
                total_chars = 0
                for i, p in enumerate(r.pages, start=1):
                    try:
                        t = p.extract_text() or ''
                    except Exception as te:
                        t = ''
                        rec['notes'] += f'page {i} extract error: {te}; '
                    pages_out.append({'page': i, 'text': t, 'char_count': len(t)})
                    total_chars += len(t)
                data = {
                    'source_id': sid,
                    'source_path': str(src),
                    'sha256': rec['sha256'],
                    'extracted_at_utc': datetime.now(timezone.utc).isoformat(),
                    'tool': 'pypdf',
                    'pypdf_version': getattr(__import__('pypdf'), '__version__', 'unknown'),
                    'page_count': len(r.pages),
                    'metadata': meta,
                    'pages': pages_out,
                }
                rec['pages'] = len(r.pages)
                rec['metadata'] = json.dumps(meta, ensure_ascii=False)
                rec['extracted_chars'] = total_chars
                rec['output_text'] = str(txt_path)
                rec['output_json'] = str(json_path)
                with open(txt_path, 'w', encoding='utf-8') as tf:
                    tf.write(f"SOURCE_ID: {sid}\nSOURCE_PATH: {src}\nSHA256: {rec['sha256']}\nEXTRACTED_AT_UTC: {data['extracted_at_utc']}\n\n")
                    for pg in pages_out:
                        tf.write(f"\n===== PAGE {pg['page']} (chars={pg['char_count']}) =====\n")
                        tf.write(pg['text'])
                        if not pg['text'].endswith('\n'):
                            tf.write('\n')
                with open(json_path, 'w', encoding='utf-8') as jf:
                    json.dump(data, jf, ensure_ascii=False, indent=2)
                if total_chars < 200 and len(r.pages) > 0:
                    rec['status'] = 'extracted_low_text_possible_scanned_or_image'
                else:
                    rec['status'] = 'extracted_text'
            except Exception as e:
                rec['status'] = 'failed'
                rec['error'] = f"{type(e).__name__}: {e}"
                rec['notes'] += traceback.format_exc().replace('\n', ' | ')
            report_rows.append(rec)
    fieldnames = ['source_id', 'source_path', 'exists', 'sha256', 'size_bytes', 'pages', 'extracted_chars', 'status', 'output_text', 'output_json', 'metadata', 'error', 'notes']
    with open(args.report, 'w', newline='', encoding='utf-8') as rf:
        w = csv.DictWriter(rf, fieldnames=fieldnames)
        w.writeheader()
        for r in report_rows:
            w.writerow(r)
    print(json.dumps({'processed': len(report_rows), 'report': args.report}, indent=2))


if __name__ == '__main__':
    main()
