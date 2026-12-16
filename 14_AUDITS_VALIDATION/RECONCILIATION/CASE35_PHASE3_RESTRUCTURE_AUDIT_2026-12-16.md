# Case Study 35 Phase 3 — canonical restructuring audit

**Audit date:** 16 December 2026  
**Scope:** Phase 3 live-recovery files, including the PDF LFS pointer already stored in a nested document-archive path.

## Result

157 existing Git blob objects were relocated without changing their blob IDs: 156 files from the unclassified Phase 3 capture path and one PDF LFS pointer from a nested whole-PC path. The source inventory's 00_CONTROL and 07_PROVENANCE records were already in the administration/master-index layers and were not copied again. Four Phase 3 Markdown summary reports were already in research analysis and remain there.

## Canonical routing

| Collection | Records | Destination |
|---|---:|---|
| HTTP 202 / 2,424-byte HTML challenge-pattern captures | 19 | `13_ACQUISITION_LOGS/WEB_CAPTURE_FAILURES/CASE35_PHASE3_LIVE_RECOVERY/` |
| HTTP 200 response captures and LFS pointers | 19 | `07_DOCUMENT_ARCHIVE/01_ORIGINALS/WEB_CAPTURES/CASE35_PHASE3_LIVE_RECOVERY/` |
| Extracted text | 17 | `07_DOCUMENT_ARCHIVE/04_TRANSCRIPTS/CASE35_PHASE3_LIVE_RECOVERY/` |
| OCR outputs | 3 | `07_DOCUMENT_ARCHIVE/03_OCR/CASE35_PHASE3_LIVE_RECOVERY/` |
| Candidate metadata | 42 | `07_DOCUMENT_ARCHIVE/05_METADATA/CASE35_PHASE3_LIVE_RECOVERY/` |
| Candidate verification JSON | 42 | `14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_PHASE3_LIVE_RECOVERY/VERIFICATION/` |
| Discovery queues | 6 | `13_ACQUISITION_LOGS/DISCOVERY_QUEUES/CASE35_PHASE3_LIVE_RECOVERY/` |
| Completion/progress reports | 6 | `14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_PHASE3_LIVE_RECOVERY/REPORTS/` |
| Event log | 1 | `13_ACQUISITION_LOGS/RECOVERY_LOGS/CASE35_PHASE3_LIVE_RECOVERY/` |
| Unavailable-record addenda | 2 | `14_AUDITS_VALIDATION/RECONCILIATION/CASE35_PHASE3_LIVE_RECOVERY/` |
| **Total** | **157** | |

The 19 challenge-pattern HTML files are routed as acquisition failures. Three corresponding bodies have been inspected and confirmed as AWS WAF/JavaScript challenges; the other 16 remain suspected based on the identical HTTP 202 / 2,424-byte response pattern and require individual body review.

## LFS objects not hydrated

Two successful HTTP 200 responses are represented in the Git tree only by LFS pointer files:

- PDF: pointer file 132 bytes; LFS OID `7ccc73055be59a5a18cbe871759f2ed552a78cc61b3cd92bd3ce7b7b6dae8fd6`; declared object size 3,220,237 bytes.
- JPEG: pointer file 130 bytes; LFS OID `3e8e38f38f45745fe45f7f254cf3cbffe6269504909f04e7fb6bd11260de8e84`; declared object size 31,685 bytes.

The pointers are preserved, but the underlying LFS objects were not hydrated or independently inspected in this audit. Do not treat the pointer files as the PDF or image content.

## Phase 3 verification correction

The 42 candidate-level verification records comprise 19 HTTP 202 / 2,424-byte HTML responses, 19 HTTP 200 responses, three HTTP 403 responses, and one HTTP 400 provider error. The existing verification JSONs label the 19 HTTP 202 responses `AUTHENTICATED_OFFICIAL`, but three sampled response bodies are WAF/JavaScript challenge pages. The other 16 are suspected challenge pages pending individual inspection.

The existing completion audit reports 30 verified captures and two HTTP failures. Those totals do not reconcile with the candidate-level response groups above and must be recalculated. HTTP 200 is also not, by itself, proof of source authenticity or relevance.

See [the Phase 3 content-authentication audit](../VALIDATION_REPORTS/CASE35_PHASE3_LIVE_RECOVERY/PHASE3_CONTENT_AUTHENTICATION_AUDIT_2026-12-16.md) and [42-record review register](../VALIDATION_REPORTS/CASE35_PHASE3_LIVE_RECOVERY/PHASE3_AUTHENTICATION_REVIEW_2026-12-16.csv).

## Existing records retained elsewhere

- 11 control files remain in `00_ADMINISTRATION/CONTROL/WHOLE_PC/D_DRIVE/CASE35_DOCHUNTER_DISCOVERY/10_PHASE3_LIVE_RECOVERY/00_CONTROL/`.
- Seven provenance/register files remain in the existing administration/master-index register destinations.
- Four Phase 3 Markdown summary reports remain in `11_RESEARCH_ANALYSIS/REPORTS/WHOLE_PC/D_DRIVE/CASE35_DOCHUNTER_DISCOVERY/10_PHASE3_LIVE_RECOVERY/08_REPORTS/`.
- Eight `.log` files in the source inventory are not present as tracked Git files and were not recreated.

## Hash limitation

Batch R preserves the current Git blob IDs at their new destinations. The recorded inventory SHA-256 values have not been independently rehashed against every raw blob. The broader Batch P raw-blob spot-check found discrepancies; see [the raw-blob SHA-256 audit](CASE35_BATCH_P_RAW_BLOB_SHA256_SPOTCHECK_2026-12-16.md). Original source-byte identity remains open pending comparison with the original D-drive files.
