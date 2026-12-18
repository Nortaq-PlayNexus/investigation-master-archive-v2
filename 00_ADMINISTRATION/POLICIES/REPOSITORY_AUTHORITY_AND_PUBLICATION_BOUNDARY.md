# Repository Authority and Publication Boundary

**Status: control clarification; no canonical-source transfer is authorised by this file.**

## Current authority

The legacy `investigation-master-archive` repository remains the authoritative
source baseline until the owner explicitly approves a documented authority
transfer. This repository is the reorganised, additive archive and must not
silently supersede the legacy baseline.

The existence of a newer structure, larger repository, later commit, or more
recent inventory does not by itself establish canonical authority.

## Required controls

1. Preserve the legacy repository and its Git history.
2. Preserve source hashes, acquisition records, duplicate relationships,
   exclusions, deferred items, and provenance.
3. Treat this repository as an additive/reorganised copy unless a specific
   migration record establishes otherwise.
4. Do not delete, overwrite, collapse, or silently rename source records.
5. Do not infer whole-PC archival completion from repository size, row counts,
   or completion of selected batches.
6. Keep local-only, quarantined, credential-bearing, and otherwise restricted
   material out of public repositories and public release artifacts.
7. Verify Git LFS pointers and hydrated objects from a fresh clone before
   declaring an LFS migration complete.
8. Keep absolute machine paths and private local filenames out of public
   documentation and external reports unless specifically reviewed and
   approved for disclosure.

## Authority-transfer checklist

A future transfer requires a separate, explicit approval and a recorded
reconciliation covering:

- legacy and reorganised repository commit IDs;
- complete file inventories and SHA-256 manifests;
- LFS pointer and object availability;
- duplicate, excluded, deferred, and local-only dispositions;
- unresolved migration discrepancies;
- privacy and publication review;
- rollback path to the legacy baseline.

Until every item is resolved and the owner approves the transfer, the
legacy repository remains the authority baseline.

## Limitations

This document records repository governance. It does not verify the current
contents of local disks, Git LFS object availability, secret-scanning status,
or completeness of any source archive. Those require separate, reproducible
checks.
