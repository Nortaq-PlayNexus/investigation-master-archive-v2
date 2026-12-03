# 01_PRIMARY_SUBMISSION_FORENSIC_ANALYSIS

**Date:** 2026-12-03  
**Classification:** Forensic handling note - Tier 3 submission  
**Status:** Page-level visual review complete; substantive duplicate confirmed, with redaction/render differences

## Files preserved

| File | Local copy | Bytes | SHA-256 | Pages | EFTA range (reported) |
|---|---|---:|---|---:|---|
| EFTA00129247.pdf | `01_PRIMARY_SOURCES/EFTA00129247.pdf` | 1,324,097 | `1D640FFD81A401FFAD0A8425D6785C181E2EA1A77C47B9989A894EA7B2349335` | 6 | EFTA00129247-00129252 |
| EFTA00129253 (1).pdf | `01_PRIMARY_SOURCES/EFTA00129253_1.pdf` | 1,319,089 | `37051C2E9C7CF22EC32E33F7FAC21437A4D2DFD99FACD7B8F03B58CB6` | 6 | EFTA00129253-00129258 |

Original source paths (user environment): `C:\Users\PlayNexus\Downloads\EFTA00129247.pdf`, `C:\Users\PlayNexus\Downloads\EFTA00129253 (1).pdf`. Originals not modified.

## Comparison

- **Byte-identical:** NO (different SHA-256, different sizes).
- **Page count:** Both 6 pages (pypdf).
- **Substantive duplication:** CONFIRMED PAGE-LEVEL - same six-page envelope/handwritten letter; not byte/render identical because footer IDs, scan/rendering, and redaction coverage differ. See `EFTA_00253_PAGE_COMPARISON_REPORT.md`.
- **OCR/text extraction:** pypdf embedded text present but heavily garbled; tesseract OCR also garbled on handwritten pages (pages 3/5 low yield). Raw outputs preserved in `01_PRIMARY_SOURCES/*.extracted.json` and `04_TRANSCRIPTS/*.ocr.json`.
- **Metadata:** Preserved PDF metadata is blank/absent for author, creator, producer, and dates; no definitive author/creation-tool conclusion.

## Handling

- Preserve both originals. Do not count as independent witnesses/corroborating submissions.
- Register each EFTA identifier separately (`05_REGISTERS/02_EFTA_DOCUMENT_REGISTER.csv`).
- Duplicate relationship recorded in `05_REGISTERS/15_DUPLICATE_AND_DOCUMENT_RELATIONSHIP_REGISTER.csv`.
- Manual transcription required; all uncertain handwriting must be `[UNCLEAR]`.

## Authentication tier

- **Tier 3 (Investigative lead):** unverified submission. Primary source for what the author reported; NOT independent proof that reported events occurred. Individual claims may move tiers only with independent corroboration. DOJ inclusion is not DOJ endorsement.