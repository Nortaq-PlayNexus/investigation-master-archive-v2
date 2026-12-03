# Canonical source and document register policy

The canonical register pass is deliberately mechanical. It is built only from
`01_MASTER_INDEX/INDEXES/ARCHIVE_MIGRATION_COVERAGE.csv` and the
hash-reconciled migration manifests. The coverage register may be extended by
an explicitly reviewed supplemental acquisition (for example, an external
public-record batch) without changing the legacy inventory rows.

## Allocated records

- Every migration-coverage row receives one stable `S` acquisition/source ID.
- Every `verified-copy` row with a matching destination hash receives one
  stable `D` document ID.
- Exact-hash duplicates receive separate source and document rows. They are
  linked by the preserved duplicate-group value and are not collapsed.
- Source-only, represented, generated/backup, and security-deferred rows
  receive source IDs but no document ID until their disposition supports a
  document record.

The allocation crosswalk is append-only. IDs are never reused or renumbered;
future reruns must preserve existing allocations. Supplemental rows must use a
distinct, auditable `source_inventory_id` and migration batch.

`00_ADMINISTRATION/TOOLS/validate_canonical_source_document_registers.py`
rechecks register links, destination paths and sizes, duplicate preservation,
and declared hash reconciliation. Its `--rehash` mode recomputes destination
SHA-256 values before a validation report is accepted.

## Deliberate limits

This pass does not allocate person, organisation, location, relationship,
event, claim, evidence-item, or case IDs. It does not infer a document title,
identity, legal effect, source URL, retrieval date, or investigative finding
from a filename or path.

`UNKNOWN` means that the field was not established by this mechanical pass.
`evidence_classification` remains `UNKNOWN`; existing classifications remain
in the preserved legacy records and are not overwritten by these registers.
