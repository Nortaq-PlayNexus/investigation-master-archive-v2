# Provenance Audit (Phase 16A)

**Date:** 2026-11-16

## Original evidence integrity
| Item | Expected SHA-256 | Actual SHA-256 | Status |
|---|---|---:|---|
| S017 part00001.pdf (25p) | `27402E8CCCD34127A7E7EE8455FBB28050754FC9CD48A82763F40CB084C9A830` | same | MATCH |
| S017 part00002.pdf (25p) | `85193DC71C08377E2EA2042F5E9E615BB7F5518377D599E39657B0CCAF7BE6CB` | same | MATCH |
| S017 part00003.pdf (7p) | `70288D41AD09B249576F9CE7AA43A331B295B8B469963FBD3965003ADF5EAEC9` | same | MATCH |

Originals in `sources/originals/` were **not modified**.

## Derivatives and prior artifacts (preserved)
- `sources/extracted_text/S017_page_images/` — 57 preserved JPG page images (hashed in `PAGE_BY_PAGE_INSPECTION_REGISTER.csv`).
- `data/phase14/s017_rendered/` — 27 preserved renders; **not modified**.
- Phase 16A created `data/phase16a/_test_render.png`, `data/phase16a/s017/renders/*p001*dpi200.png`, `data/phase16a/s017/ocr/*p001_ocr.json`, and `data/phase16a/db/visual_evidence.sqlite` during partial/interrupted run. No originals replaced.

## Traceability controls implemented
- `provenance.sha256_file`, UTC timestamps, environment/tool version capture.
- Derivative records include parent path/hash, operation, parameters, tool/version, output hash/path.
- SQLite schema includes sources/documents/pages/image_derivatives/OCR_runs/OCR_results/regions/observations/comparisons/events/verifications/uncertainty/agent/tool logs with CSV export support.
- Tool bridge responses include source/page refs, warnings, provenance fields (where applicable).

## Gaps / limitations
- Full 57-page Phase 16A render+OCR provenance set not completed (initial runner interrupted; only page 1 artifacts created). Complete page coverage in reports is provided via preserved extracted page-image inventory/registers.
- OCR unavailable; no per-page OCR result provenance beyond unavailable/attempt records.
- Human visual verification: **none recorded** (`human_verifications` empty). All S017 pages remain NOT_VISUALLY_VERIFIED.

## Compliance
- No protected prior-phase files modified. No originals overwritten or replaced by enhanced images. No claims of visual inspection or authenticity proof made.
