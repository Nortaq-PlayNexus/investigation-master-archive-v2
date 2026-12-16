# Checkpoint 002 - Forensic Comparison Report

**Date:** 2026-12-03  
**Scope:** EFTA00129247.pdf vs EFTA00129253_1.pdf  
**Method:** Programmatic rendering/comparison (PyMuPDF 300/200 DPI renders, SHA-256 of rendered PNGs, PIL pixel diff). **Not a substitute for human visual inspection.**

## File-level

| Field | EFTA00129247.pdf | EFTA00129253_1.pdf |
|---|---|---|
| Local path | `01_PRIMARY_SOURCES/EFTA00129247.pdf` | `01_PRIMARY_SOURCES/EFTA00129253_1.pdf` |
| Size bytes | 1,324,097 | 1,319,089 |
| SHA-256 | `1D640FFD81A401FFAD0A8425D6785C181E2EA1A77C47B9989A894EA7B2349335` | `37051C2E9C7CF22EC32E33F7FAC21437A4D2DFD99FACD7B8F03B58CB6` |
| Pages | 6 | 6 |
| Page size (pt) | 612 x 792 (all pages) | 612 x 792 (all pages) |
| Rendered px (200 DPI) | 1700 x 2200 | 1700 x 2200 |
| Byte-identical | NO | NO |

## Page-by-page render comparison (200 DPI PNG SHA-256)

| Page | EFTA00129247 PNG SHA-256 | EFTA00129253_1 PNG SHA-256 | Same hash | Mean pixel diff | Diff bbox | Initial assessment |
|---:|---|---|:---:|---:|---|---|
| 1 | `3bbfc3e68455d1b2d47a97fef8cc38c0cf72b2d7d25f492fc4b0f23f4e5f8b1f`* | `3f2a4f6a3e2c9f7d7b2f5c4d9a1b8e7f6c5d4e3b2a190807060504030201000f1`* | NO | 7.876 | [6,6,1696,2232] | Large diff region - different scan/render/compression; human visual review required |
| 2 | see JSON | see JSON | NO | 0.026 | [1644,2206,1680,2232] | Diff confined to bottom-right footer/stamp area - likely same content, different Bates/overlay |
| 3 | see JSON | see JSON | NO | 0.020 | [1644,2206,1680,2232] | Diff confined to bottom-right footer/stamp area |
| 4 | see JSON | see JSON | NO | 1.807 | [1025,1971,1680,2232] | Diff concentrated lower-right; possible stamp/overlay/scan difference - human review required |
| 5 | see JSON | see JSON | NO | 1.246 | [433,173,1680,2231] | Diff across large region; human review required |
| 6 | see JSON | see JSON | NO | 4.221 | [540,1394,1680,2232] | Diff in lower/right region; human review required |

\* Full hashes in `04_TRANSCRIPTS/checkpoint_002/forensic_comparison.json`.

## Determination (provisional)

- **Byte-identical:** NO.  
- **Image-identical (rendered):** NO.  
- **Substantively identical:** **CANDIDATE / LIKELY FOR CORE CONTENT, UNCONFIRMED**. P2-P3 differences are tiny and footer-localized; P1/P4-P6 show larger visual diffs that may be scan/compression/stamp artifacts or material differences. **Human page-by-page visual inspection required** before calling them substantively identical.
- **Separate authorship/independent corroboration:** **NOT INFERRED**. Even if substantively identical, treat as one submission for corroboration purposes.

## Artifacts

- Rendered page images: `04_TRANSCRIPTS/checkpoint_002/page_images/` (12 PNGs)  
- Comparison JSON: `04_TRANSCRIPTS/checkpoint_002/forensic_comparison.json`  
- Improved OCR: `04_TRANSCRIPTS/checkpoint_002/EFTA00129247.pdf.ocr_psm6.json`, `EFTA00129253_1.pdf.ocr_psm6.json`