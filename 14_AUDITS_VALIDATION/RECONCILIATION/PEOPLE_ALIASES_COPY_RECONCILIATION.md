# People aliases copy reconciliation

- **Operation:** additive copy only; no source file was moved, deleted, renamed, or overwritten.
- **Date:** 2026-12-05
- **Source branch:** `main`
- **Destination:** `02_PEOPLE/ALIASES/`
- **Copied source records:** 8
- **Canonical profiles created:** 0

## Classification

The copied records are alias/name-variant and identity registers, plus the legacy Phase 31 person register. They are kept outside `PROFILES/` because the source archive has not allocated canonical `P000001`-style person IDs and has not completed entity-resolution review.

## Integrity

Each copied file is byte-for-byte identical to its source content. The manifest records source and destination Git blob SHA-1 values and byte sizes. The two Phase 32 alias copies have the same content hash but different source paths; both are retained as separate provenance copies.

## Validation boundary

The global legacy entity register and broader identity reports were not copied into the people folders because they contain mixed domains or analysis rather than canonical person profiles. They remain preserved at their existing legacy paths. No alias or identity claim was upgraded through this copy.
