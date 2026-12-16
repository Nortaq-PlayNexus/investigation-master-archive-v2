# Case Study 35 — Phase 4 unresolved-record recovery

**Status:** 33 records integrated into canonical archive domains; content and provenance review remains ongoing.

This workstream follows unresolved record leads through public interfaces, catalogue routes, source-linked record identifiers, acquisition ledgers, cross-reference matrices, lawful enquiry records, Storey-related entity mapping, and unavailable-record addenda.

## Canonical destinations

- **Source-linked legal record:** `11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_PHASE4_UNRESOLVED_RECORD_RECOVERY/SOURCE_LINKED_RECORDS/`
- **Public-interface captures:** `07_DOCUMENT_ARCHIVE/01_ORIGINALS/WEB_CAPTURES/CASE35_PHASE4_PUBLIC_INTERFACES/`
- **Capture metadata:** `07_DOCUMENT_ARCHIVE/05_METADATA/CASE35_PHASE4_PUBLIC_INTERFACES/` and `07_DOCUMENT_ARCHIVE/05_METADATA/CASE35_PHASE4_PROV_VPRS24/`
- **PROV WAF failures:** `13_ACQUISITION_LOGS/WEB_CAPTURE_FAILURES/CASE35_PHASE4_PROV_VPRS24/`
- **Acquisition ledger/preflight:** `13_ACQUISITION_LOGS/RECOVERY_LOGS/CASE35_PHASE4/`
- **Cross-reference records:** `12_EVIDENCE_CROSS_REFERENCES/CASE35_PHASE4/`
- **Validation reports:** `14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_PHASE4/`
- **Lawful enquiry drafts and Storey graph:** this research folder's `LAWFUL_ENQUIRIES/` and `STOREY_INVESTIGATION/` subfolders.
- **Unavailable-record addendum:** `14_AUDITS_VALIDATION/RECONCILIATION/CASE35_PHASE4/`

## Important findings and limits

- The source-linked Victorian Reports record identifies [1995] 1 VR 129, but the publisher response is truncated; complete reasons and final orders remain unresolved.
- Crossref confirms bibliographic identity only, not the judgment's substantive contents.
- The three tested PROV VPRS 24 routes returned HTTP 202 AWS WAF challenge pages; the records route returned a zero-byte body. No WAF bypass was attempted.
- A user-supplied catalogue transcription is retained as user-supplied and not independently fetched.
- The lawful enquiry briefs remain drafts marked `DRAFT_NOT_SENT`.
- The Storey person/entity graph contains explicit reported and hypothetical relationships. It is a lead map, not a resolved identity/relationship register.
- The unavailable-record addendum preserves unresolved targets and lawful next steps.

## Audit and provenance

The 33-file relocation is recorded in `13_ACQUISITION_LOGS/PROVENANCE/BATCH_Q_CASE35_PHASE4_RESTRUCTURE.csv`. See [the Phase 4 restructuring audit](../../../14_AUDITS_VALIDATION/RECONCILIATION/CASE35_PHASE4_RESTRUCTURE_AUDIT_2026-12-16.md).

The raw source SHA-256 values have not been independently rehashed against all 33 Git blobs. The current Git blob IDs were preserved unchanged; original source-byte identity remains subject to the wider archive hash audit.


## Consolidated research outputs

The Phase 4 live-web scan, initial findings, unresolved-route follow-up, and user-supplied catalogue follow-up are under `REPORTS/`. The source-linked judgment note, catalogue route observations, lawful-enquiry drafts, and 11 Storey research outputs are in their corresponding subfolders. The former source README is preserved as `LEGACY_SOURCE_README_20261203.md`.
