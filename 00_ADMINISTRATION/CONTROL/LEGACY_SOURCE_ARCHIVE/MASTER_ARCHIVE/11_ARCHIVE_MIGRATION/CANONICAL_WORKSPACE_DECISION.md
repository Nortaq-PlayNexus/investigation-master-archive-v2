# Canonical Workspace Decision

**Decision date:** 2026-11-18

## Selected source

`C:\Users\PlayNexus\investigations\lake-eildon-the-family`

This is the canonical working tree for the master archive migration because it:

- is the newest working tree, with Phase 40 and the latest journalist package updates;
- contains the current registers, source bundles, reports, validation outputs and project tools;
- has the most recent modification times among the investigation workspaces; and
- remains separate from the new migration repository, so the source can be preserved unchanged.

## Preservation rule

This decision does not make the older workspaces disposable. All seven named snapshots remain provenance sources. Their files will be compared by SHA-256 and either copied into the master archive or recorded as exact duplicates/conflicts with their original paths. The original workspaces remain in place.

## Current canonical coverage

The selected tree contains these phase-related locations:

- `data\phase6`, `data\phase12` through `data\phase15`, `data\phase16a`, and `data\phase17` through `data\phase20`;
- `phase21` through `phase27`;
- `phase30`;
- `PHASE_31` through `PHASE_40`; and
- `phase4_visual_intelligence_app`.

Phases 1-5, 7-11, 28 and 29 are not represented as same-named current top-level phase directories. Earlier snapshots and external candidate files provide additional material for those ranges and must be audited rather than treated as absent.

## Migration boundary

The migration repository will contain a canonical copy and documented snapshot/duplicate mappings. It will not delete, rename or modify any source under `C:\Users\PlayNexus\investigations` or `C:\Users\PlayNexus\Downloads`.
