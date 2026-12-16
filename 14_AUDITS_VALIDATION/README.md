# Audits and validation

Validation scripts and reports will check hashes, identifiers, references,
provenance, duplicate groups, classifications, missing files, and orphaned
records. A validation result is never a substitute for source review.

The current mechanical-register gate is implemented by
`00_ADMINISTRATION/TOOLS/validate_canonical_source_document_registers.py`; its
result is recorded in
`RECONCILIATION/CANONICAL_SOURCE_DOCUMENT_REGISTER_VALIDATION.md`.

Batch O audit outputs include the SHA-256 manifest, duplicate analysis,
source-workspace reconciliation, and the canonical register validation report.
The canonical register validation currently passes with full destination
rehashing; the Batch O reconciliation records 1,048 verified copies and
14 deferred/incomplete source entries.

The merged archive also retains the Lake Eildon missing-file reconciliation
and people-alias copy reconciliation from the remote archive updates.

## Case Study 35 DocHunter reports

The 17-file DocHunter validation/report bundle is now under
`VALIDATION_REPORTS/CASE35_DOCHUNTER/`. Its contents retain their original
bytes and are linked to their source paths by the Batch P restructuring
manifest. These reports document prior process outputs; they do not replace
a fresh validation of the integrated archive.
