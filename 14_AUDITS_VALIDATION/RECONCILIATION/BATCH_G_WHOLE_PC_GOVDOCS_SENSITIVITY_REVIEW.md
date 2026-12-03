# BATCH_G_WHOLE_PC_GOVDOCS sensitivity and disposition review

- **Review scope:** all files in `govdoc-harvester/govdocs`
- **Source handling:** the source workspace was read and hashed only; no source file was modified, moved, renamed, or deleted
- **Publication result:** 14 reviewed public-document captures selected for additive copy
- **Report handling:** credential-like values and source contents are not reproduced here

## Decision

The `docs/` subset contains public web captures, including robots-policy text and
one public government API description. These 14 files are eligible for source-only
preservation after hash verification. The harvester language JSON is deferred
local-only because the harvest report marks it with `classified,pii` sensitivity
markers; its values are not reproduced. Database backups, runtime state, manifests,
and reports remain deferred and are not treated as source originals.

| Disposition | Files | Bytes | Handling |
|---|---:|---:|---|
| Reviewed public-document captures | 14 | 45,426 | copy after source/destination SHA-256 verification |
| Sensitivity-deferred language JSON | 1 | 330,437 | local-only; values not reproduced |
| Database backups | 11 | 37,770,856 | deferred; backup/runtime material not copied |
| Runtime and database state | 5 | 12,861,289 | deferred; no operational state published |
| Manifests, removed list, and report | 4 | 343,514 | deferred; preserve as provenance only |
| **Total** | **35** | **51,351,522** | **SHA-256 recorded for every row** |

## Privacy gate

- No private-key header, credential assignment, password assignment, authorization, or long token-attribute pattern was found in the 14 selected files.
- One public contact-email pattern occurred in the API description; its value is not reproduced in this report.
- The language JSON remains at the source workspace and is not copied to the tracked archive or local-only quarantine.
- Three exact-hash duplicate groups remain separate provenance records in the duplicate analysis; no source or destination was collapsed.

The complete hashed inventory, migration manifest, hash manifest, and duplicate analysis
remain the audit authority for this batch. Any later promotion of deferred material
requires a fresh privacy/provenance review and must not overwrite a different
destination hash. No substantive entity, organisation, location, relationship, event,
claim, evidence-item, or case IDs were allocated from this batch.
