# Case Study 35 — Phase 3 live recovery

**Status:** 157 tracked Phase 3 files integrated into canonical archive domains; content-authentication correction remains open.

This workstream contains the Phase 3 public-source discovery/recovery run, downloaded responses, extracted text, OCR, candidate metadata, verification JSON, discovery queues, and completion reports.

## Canonical destinations

- **HTTP 200 source-response candidates:** `07_DOCUMENT_ARCHIVE/01_ORIGINALS/WEB_CAPTURES/CASE35_PHASE3_LIVE_RECOVERY/`
- **HTTP 202 challenge-pattern captures:** `13_ACQUISITION_LOGS/WEB_CAPTURE_FAILURES/CASE35_PHASE3_LIVE_RECOVERY/`
- **Extracted text:** `07_DOCUMENT_ARCHIVE/04_TRANSCRIPTS/CASE35_PHASE3_LIVE_RECOVERY/`
- **OCR:** `07_DOCUMENT_ARCHIVE/03_OCR/CASE35_PHASE3_LIVE_RECOVERY/`
- **Candidate metadata:** `07_DOCUMENT_ARCHIVE/05_METADATA/CASE35_PHASE3_LIVE_RECOVERY/`
- **Verification JSON and completion reports:** `14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_PHASE3_LIVE_RECOVERY/`
- **Discovery queues and event log:** `13_ACQUISITION_LOGS/`
- **Unavailable-record addenda:** `14_AUDITS_VALIDATION/RECONCILIATION/CASE35_PHASE3_LIVE_RECOVERY/`

The 11 control files and seven provenance/register files were already in the administration/master-index layers. Four Phase 3 Markdown completion summaries and the Phase 3 research plan are now consolidated in this hub's `REPORTS/` and `PLANS/` subfolders. Eight log files in the inventory were not tracked in Git and were not recreated.

## Reports and research plan

Historical completion summaries are retained under `REPORTS/`; the 2 December research plan is under `PLANS/`. Read them with the 16 December correction below, not as a current authenticated-source count.

## Critical verification correction

A 16 December 2026 review of all 42 candidate-level verification JSONs found 19 records labelled `AUTHENTICATED_OFFICIAL` despite reporting HTTP 202 and 2,424-byte HTML responses. Three corresponding bodies were inspected and proved to be AWS WAF / JavaScript challenge pages, not the requested catalogue records. The other 16 matching responses remain suspected challenge pages until individually inspected.

The other 19 candidates returned HTTP 200 but still require content-specific authentication and relevance review. Three candidates returned HTTP 403; one returned HTTP 400. The original completion audit's 30 verified captures and two HTTP failures do not reconcile with these candidate-level response groups.

See [the Phase 3 content-authentication audit](../../../14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_PHASE3_LIVE_RECOVERY/PHASE3_CONTENT_AUTHENTICATION_AUDIT_2026-12-16.md) and [42-record review register](../../../14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_PHASE3_LIVE_RECOVERY/PHASE3_AUTHENTICATION_REVIEW_2026-12-16.csv).

## LFS objects not hydrated

The PDF response (3,220,237 bytes) and JPEG response (31,685 bytes) are represented in the Git tree by 132-byte and 130-byte LFS pointer files. Their OIDs are recorded in Batch R. The underlying objects have not been hydrated or visually inspected; do not treat the pointer files or OCR derivatives as the original PDF/image.

## Audit and provenance

The 157-file relocation is recorded in `13_ACQUISITION_LOGS/PROVENANCE/BATCH_R_CASE35_PHASE3_RESTRUCTURE.csv`. See [the Phase 3 restructuring audit](../../../14_AUDITS_VALIDATION/RECONCILIATION/CASE35_PHASE3_RESTRUCTURE_AUDIT_2026-12-16.md).
