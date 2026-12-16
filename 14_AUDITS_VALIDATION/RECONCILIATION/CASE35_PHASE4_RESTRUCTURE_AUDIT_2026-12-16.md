# Case Study 35 Phase 4 — canonical restructuring audit

**Audit date:** 16 December 2026  
**Scope:** all 33 tracked files in the Phase 4 unresolved-record recovery collection.

## Result

<badge color="success">33 records routed to canonical domains</badge>

All 33 existing Git blob objects were reused without changing their contents. Each new destination path points to the same Git blob ID as its former Phase 4 capture path. The source paths were removed from the Phase 4 workspace after the canonical destinations were created. The append-only Batch Q manifest records source inventory IDs, former paths, new paths, blob IDs, recorded source hashes, and byte counts.

The 33 records are distributed as follows:

| Collection | Records | Canonical destination |
|---|---:|---|
| Source-linked legal record | 1 | `11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_PHASE4_UNRESOLVED_RECORD_RECOVERY/SOURCE_LINKED_RECORDS/` |
| Public-interface captures and metadata | 10 | `07_DOCUMENT_ARCHIVE/01_ORIGINALS/WEB_CAPTURES/`, `07_DOCUMENT_ARCHIVE/05_METADATA/`, and `13_ACQUISITION_LOGS/WEB_CAPTURE_ASSETS/` |
| PROV catalogue-route observations, metadata, and WAF responses | 10 | Research notes, metadata, and web-capture failure logs |
| Acquisition ledger and preflight | 2 | `13_ACQUISITION_LOGS/RECOVERY_LOGS/CASE35_PHASE4/` |
| Cross-reference and target disposition | 2 | Evidence cross-references and validation reports |
| Integrity revalidation reports | 2 | `14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_PHASE4/` |
| Lawful enquiry drafts | 4 | `11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_PHASE4_UNRESOLVED_RECORD_RECOVERY/LAWFUL_ENQUIRIES/` |
| Storey person/entity graph | 1 | `11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_PHASE4_UNRESOLVED_RECORD_RECOVERY/STOREY_INVESTIGATION/` |
| Unavailable-record addendum | 1 | `14_AUDITS_VALIDATION/RECONCILIATION/CASE35_PHASE4/` |
| **Total** | **33** | |

## Evidentiary boundaries retained

- The Victorian Reports view HTML is a client-side interface shell, not the complete judgment.
- The POST response contains a judgment payload marked `truncated=true`; it is not a complete copy of the reasons or final orders.
- Crossref provides bibliographic metadata, not substantive judgment text.
- The three PROV VPRS 24 route captures are HTTP 202 / AWS WAF challenge outcomes; one is a zero-byte response. They are retained as acquisition failures, not catalogue content.
- The VPRS 24 user-supplied transcription is explicitly labelled as user-supplied and not independently fetched.
- The three lawful enquiry records remain drafts marked `DRAFT_NOT_SENT`.
- The Storey entity graph contains reported and hypothetical links; those are not established relationships. The graph must not be imported as a resolved person/relationship register.
- The unavailable-record addendum preserves unresolved status and lawful next steps.

## Hash limitation

The Batch Q relocation preserves the existing Git blob IDs exactly, but the recorded inventory SHA-256 values have not been independently rehashed against all 33 raw blobs. This follows the wider Batch P hash-verification gap documented in [the raw-blob spot-check](CASE35_BATCH_P_RAW_BLOB_SHA256_SPOTCHECK_2026-12-16.md). Do not describe the original D-drive byte identity as independently verified until raw source comparison is complete.

## Manifest

The 33-row path/blob mapping is recorded in `13_ACQUISITION_LOGS/PROVENANCE/BATCH_Q_CASE35_PHASE4_RESTRUCTURE.csv`.
