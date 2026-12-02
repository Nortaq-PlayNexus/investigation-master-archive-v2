# Controlled migration policy

Migration is additive and staged. The existing archive remains the source of
truth until each batch is reconciled.

## Batch order

1. Phase 1 inventory and structure report.
2. Review and approve the architecture, privacy boundary, storage decision,
   and migration map.
3. Copy administrative controls, tools, registers, and reports into their
   destination layers.
4. Copy original documents once into `07_DOCUMENT_ARCHIVE/01_ORIGINALS/`,
   preserving the original relative path in the migration manifest.
5. Add verified copies, OCR, transcripts, and metadata only when their
   relationship to an original is recorded.
6. Populate canonical IDs, entity profiles, relationships, claims, and cases
   from verified existing information.
7. Run hash, provenance, reference, duplicate, and orphan validation.

## Invariants

- The operation is `copy`, never `move`, until an explicit later decision.
- Existing files, reports, manifests, URLs, dates, classifications, and Git
  history remain untouched.
- Every copied file receives a migration record with source path, destination
  path, source hash, destination hash, status, and timestamp.
- Duplicate source files are copied or retained as separate provenance records;
  they are never silently collapsed.
- LFS pointer files are never copied as if they were original documents.
  Originals must be hydrated or remain explicitly source-only with their LFS
  object ID and declared size.
- Entity profiles contain references to document IDs, not duplicate PDFs.
- Sensitive or unclassified material goes to controlled review/quarantine and
  is not published by default.

No migration batch is considered complete until its reconciliation report is
written under `14_AUDITS_VALIDATION/RECONCILIATION/`.
