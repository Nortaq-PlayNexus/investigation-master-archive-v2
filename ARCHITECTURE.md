# Proposed master archive architecture

## Purpose

The archive separates **canonical records**, **source documents**, **derived
analysis**, and **audit history**. A record may reference another record by
permanent identifier, but a document is stored once in the central document
archive unless a verified copy is explicitly required.

## Record layers

1. **Administration:** scope, controls, policies, identifier allocation, and
   change logs.
2. **Master index:** stable schemas, registers, controlled vocabularies, and
   cross-indexes.
3. **Entities:** one canonical profile per resolved person, organisation,
   location/property, case, event, or network node.
4. **Evidence:** immutable originals, verified copies, OCR, transcripts,
   metadata, and working copies with distinct status.
5. **Analysis:** reports, chronologies, claims, hypotheses, contradictions, and
   unresolved questions.
6. **Audit:** acquisition provenance, hashes, duplicate groups, validation,
   migration logs, and reconciliation reports.
7. **Exports:** reviewed outputs only; no export is authoritative over the
   underlying source and registers.

## Canonical storage rules

- `07_DOCUMENT_ARCHIVE/01_ORIGINALS/` is the canonical location for acquired
  originals after a reviewed migration.
- `07_DOCUMENT_ARCHIVE/02_VERIFIED_COPIES/` holds byte-verified copies only.
- OCR, transcripts, metadata, and working files never replace originals.
- Entity profiles reference `D` document IDs and `S` source IDs; they do not
  duplicate PDFs.
- `99_QUARANTINE/` is a controlled holding area, not a deletion queue.

## Proposed register set

The Phase 3 registers will be created only after the Phase 1 inventory and
architecture are reviewed:

`people.csv`, `organisations.csv`, `locations.csv`, `documents.csv`,
`relationships.csv`, `events.csv`, `claims.csv`, `evidence.csv`, `cases.csv`,
and `sources.csv`.

Existing registers from the source archive will be preserved as source
records. They will not be silently replaced by normalized rows.

## Phase gates

| Gate | Permitted work |
|---|---|
| Phase 1 | Read-only inventory, structure report, duplicate/hash assessment, and scope findings. |
| Review | Approve architecture, scope, privacy controls, storage, and ID policy. |
| Phase 3 | Add schemas and populate registers from verified existing information. |
| Controlled migration | Copy files only through a reviewed migration map and append-only manifest. |
| Validation | Reconcile hashes, references, provenance, classifications, and orphan records. |

The structure scaffold commit opened no migration gate. Batch A is limited to
metadata, derived material, administrative files, and ordinary hydrated files;
the original-evidence hydration gate and canonical-ID/register gate remain
closed until review and reconciliation.
