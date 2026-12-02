# Digital Recovery Toolkit (Omnisearch Expansion)

**Date:** 2026-11-16  
**Policy:** **Process copies only; preserve originals.** No uploads of sensitive/restricted materials to external services without explicit human approval. No bypass of protections, no unauthorized access. Local environment checked in-session.

## 1. Local environment assessment (actual)
| Tool / capability | Status | Evidence (this session) | Notes |
|---|---|---|---|
| Python | **Available** | `python --version` -> Python 3.12.10 | Can run local scripts/utilities |
| pip | **Available** | `pip.exe` found in Python312 Scripts | Package management possible if approved |
| pypdf | **Available** | `pip show pypdf` -> 7.1.0 | Python PDF read/split/metadata/text extraction (text-layer dependent) |
| Pillow | **Available** | `pip show pillow` -> 11.3.0 | Image handling/preprocessing for OCR pipelines |
| Tesseract OCR | **Not installed** | `Get-Command tesseract` -> not found | CLI OCR unavailable until installed |
| OCRmyPDF | **Not installed** | `Get-Command ocrmypdf`; pip package not found | PDF OCR wrapper unavailable |
| ExifTool | **Not installed** | `Get-Command exiftool` -> not found | Metadata inspection CLI unavailable |
| Poppler (`pdfinfo`,`pdftotext`,`pdftoppm`) | **Not installed** | Commands not found | PDF text extraction/rendering CLI unavailable |
| qpdf | **Not installed** | `Get-Command qpdf` -> not found | Structural PDF inspection/repair unavailable |
| pdfplumber / pytesseract | **Not installed** | pip show not found | Optional Python helpers absent |
| Transkribus | **Not locally installed / external service option** | Not accessed | Handwriting recognition; external upload requires approval/privacy review |

## 2. Toolkit evaluation by task
| Task | Recommended tool(s) | Use case | Safety/constraints | Local readiness |
|---|---|---|---|---|
| **OCR (printed scans)** | Tesseract, OCRmyPDF (on copies) | Make scanned PDFs searchable; recover typed text from recovered documents | Copy-only; verify output against image; language/config tuning | Install needed |
| **Handwriting recognition** | Transkribus (primary for HTR), Tesseract (limited) | Handwritten notes/signatures/annotations if present in recovered materials | **Do not upload sensitive docs externally without approval**; copy-only; expect errors | Not ready / policy-gated |
| **PDF text extraction** | `pdftotext` (Poppler), `pypdf`, (pdfplumber if installed) | Extract existing text layer from born-digital or OCR'd PDFs | Preserve layout/context where possible; compare with rendered pages | Partial (pypdf ready) |
| **PDF page rendering** | `pdftoppm`/Poppler, Pillow workflows | Render pages to images for OCR/review/visual comparison | Copy-only; record DPI/settings | Install needed |
| **Metadata inspection** | ExifTool, `qpdf --json`, `pypdf` metadata | Capture creation/modification metadata, producer, embedded info for provenance | Metadata can be absent/altered; treat as clue not proof | Partial (pypdf); ExifTool/qpdf install needed |
| **File hashing** | PowerShell `Get-FileHash` (SHA-256), Python `hashlib` | Baseline integrity, duplicate identification, chain-of-custody for copies | Hash copies and originals inventory records; never alter originals | **Ready** |
| **Duplicate detection** | Hash comparison (exact), filename/size heuristics, pypdf/page-count checks | Find identical recovered copies or repeated exports | Exact hash = same bytes; near-duplicates need manual/visual review | **Ready for exact** |
| **Document similarity** | Python text comparison (difflib/minhash approaches if added), manual review | Compare extracted texts/versions, detect partial overlaps | Not installed as specialized stack; use careful local scripts on authorized texts | Partial/custom |
| **Archive URL discovery** | Wayback CDX/API, Archive-It search, Common Crawl index, browser searches | Find vanished web pages/articles/court pages | Public sources only; log URLs/timestamps | **Ready (web/manual)** |
| **Citation extraction** | Python regex/scripts over extracted text, manual legal review; Zotero/DB tools if available | Extract case citations, file numbers, dates, statutes from recovered texts | Validate extracted citations; OCR errors possible | **Ready for custom local scripts** |
| **Search indexing** | Local text index (e.g. SQLite FTS / whoosh if installed), structured CSV registers, grep/ripgrep | Make recovered corpus searchable | Keep index local; include provenance fields | Partial (basic search/CSV ready) |

## 3. Safe processing workflow (if/when documents recovered)
1. **Inventory & hash originals-in-place:** record path, size, timestamps, SHA-256 in a recovery log (no modification).
2. **Create working copies** in a designated `recovered_documents/working_copies/` area; hash copies.
3. **Assess PDF type:** text-layer present? scanned? mixed? (pypdf/pdftotext/render test).
4. **Extract/render/OCR copies** as needed; store outputs with tool/version/settings noted.
5. **Compare and QA:** spot-check OCR against images; flag low-confidence regions.
6. **Index and cross-reference:** filenames, hashes, extracted text, citations, dates, entities.
7. **Preserve provenance:** never overwrite source; keep immutable originals and documented transforms.

## 4. Installation/prioritization (if approved)
- **High value:** Tesseract + OCRmyPDF, Poppler, ExifTool, qpdf.
- **Medium:** pdfplumber/pytesseract (Python convenience), local full-text index library.
- **Conditional:** Transkribus only with approved data-handling and copy-only workflow.

## 5. Limitations
- Toolkit can assist only after lawful recovery/access to documents; it cannot create missing primary records.
- OCR/HTR accuracy on historical, poor-quality, or handwritten material may be limited and must be reviewed.
