# Case Study 35 — Phase 3 live recovery

**Status:** integrated navigation hub; response authentication requires correction before the Phase 3 output is relied on.

This workstream contains the Phase 3 public-source discovery/recovery run, downloaded HTML/PDF/image responses, extracted text, OCR, candidate metadata, verification JSON, discovery queues, and completion reports.

## Source capture

The original Phase 3 capture remains at:

`99_QUARANTINE/UNCLASSIFIED/WHOLE_PC/D_DRIVE/CASE35_DOCHUNTER_DISCOVERY/10_PHASE3_LIVE_RECOVERY/`

Its subfolders distinguish downloads, extracted text, OCR, metadata, verification, discovery queues, reports, unavailable records, and logs. The source capture is preserved while canonical routing and integrity review proceed.

## Critical verification correction

A 16 December 2026 review of all 42 candidate-level verification JSONs found 19 records labelled `AUTHENTICATED_OFFICIAL` despite reporting HTTP 202 and 2,424-byte HTML responses. Three corresponding HTML bodies were opened and proved to be AWS WAF / JavaScript challenge pages, not the requested catalogue records. The other 16 matching responses remain suspected challenge pages until individually inspected.

See [the Phase 3 content-authentication audit](../../../14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_PHASE3_LIVE_RECOVERY/PHASE3_CONTENT_AUTHENTICATION_AUDIT_2026-12-16.md) and [42-record review register](../../../14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_PHASE3_LIVE_RECOVERY/PHASE3_AUTHENTICATION_REVIEW_2026-12-16.csv).

The existing Phase 3 completion audit reports 30 verified captures and zero document hash/size mismatches. That summary must be rerun with response-body checks. HTTP 200, HTTP 202, or an official-domain URL alone does not authenticate content.

## Evidence handling

- Downloaded source responses remain separate from metadata, extracted text, OCR, and verification records.
- A WAF/robot challenge, 403, 400, 404, or empty response is an acquisition outcome, not the requested source record.
- A catalogue page or guide does not establish the contents of an unexamined physical archival item.
- An investigative lead is not a factual finding.
- Preserve the original verification JSON and record corrections in separate, versioned audit files.
