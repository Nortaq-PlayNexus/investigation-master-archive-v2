# PHASE14_INTEGRITY_REPORT

Date: 2026-11-16
Project: `C:\Users\PlayNexus\investigations\lake-eildon-the-family\`
Phase: 14 (read-only audit + Phase 14 outputs only)

## Read-only workspace audit
- Present: `sources` (117 files), `sources\originals` (18), `sources\extracted_text` (83), Phase 13 outputs (`reports\phase13` 56 files, `data\phase13` 80 files), and report directories for phases 6-12.
- Not found as named directories: `reports\phase1`-`reports\phase4` (no Phase 14 modification performed).
- Phase 14 created: `reports\phase14\`, `data\phase14\`, `reports\phase14\agents\agent_01..10\`.

## Protected baseline integrity (scoped recheck)
- Baseline: `reports\phase11\omnisearch\PROTECTED_BASELINE_INVENTORY.csv` (206 rows).
- Recheck: `data\phase14\PHASE14_BASELINE_RECHECK.csv` (SHA-256, 2026-11-16).
- Result: **206 MATCH, 0 MISMATCH, 0 MISSING**. Scope limited to baseline entries only.

## S017 source hashes (unchanged)
| File | Pages | SHA-256 |
|---|---|---|
| sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf | 25 | 27402E8CCCD34127A7E7EE8455FBB28050754FC9CD48A82763F40CB084C9A830 |
| sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00002.pdf | 25 | 85193DC71C08377E2EA2042F5E9E615BB7F5518377D599E39657B0CCAF7BE6CB |
| sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00003.pdf | 7 | 70288D41AD09B249576F9CE7AA43A331B295B8B469963FBD3965003ADF5EAEC9 |

## Derivative processing (copies only)
- `data\phase14\s017_rendered\`: 27 PNG 2x renders of requested pages; manifest `data\phase14\s017_render_manifest.csv`. No originals or prior phase outputs modified.
- No OCR output produced (Tesseract binary unavailable).

## Preserved request statuses (no duplicates/sends/payments)
- NAA: previously sent. PROV148202: previously submitted (16 Nov 2026). SDNY PDR002: draft only, posting not confirmed. William primary-record request: draft only. UK custodian requests: draft only.

## Conclusion
Scoped checks show no evidence of accidental modification to protected sources or Phase 1-13 outputs. Phase 14 outputs isolated to designated directories.
