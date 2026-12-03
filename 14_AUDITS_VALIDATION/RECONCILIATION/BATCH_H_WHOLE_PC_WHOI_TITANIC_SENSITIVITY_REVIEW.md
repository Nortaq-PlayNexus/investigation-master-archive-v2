# Batch H — WHOI Titanic sensitivity and selection review

- **Review date:** `2026-12-03`
- **Source root:** `C:\Users\PlayNexus\WHOI_ARCHIVAL_INVESTIGATION`
- **Source scope:** `whoi_archival_investigation`
- **Inventory:** `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_WHOI_TITANIC_INVENTORY.csv`
- **Operation boundary:** read-only inventory followed by an additive, hash-verified copy of four public catalogue-capture files
- **Source mutation:** none

## Scope result

The scoped workspace contains 23 files totalling 736,033 bytes. All 23 files
were SHA-256 hashed. Four files under `raw/` were selected for the source-only
copy; 19 files remain deferred at their original paths.

The selected files are structured captures of public WHOI Data Library and
Archives catalogue/search responses. The source workspace documentation states
that they are not copies of original tapes, films, discs, photographs, or
technical records. The selected material is therefore preserved as catalogue
capture provenance, not promoted to original-media evidence.

## Privacy and security review

- The workspace documentation records no authentication, access-control bypass,
  FOIA request, email, form submission, or archivist request.
- No credential, authorization header, bearer value, cookie value, or private
  contact material was identified in the four selected captures.
- The only credential-pattern search hit was the ordinary public catalogue title
  `Secrets of The Titanic`; it was not a credential or access value.
- No original media file was present. `DOWNLOAD_REGISTER.csv` is empty and the
  `downloads/` directory contains only its README.
- URLs and catalogue identifiers remain inside the preserved source captures;
  no title, person, event, or archival relationship was substantively
  normalized in this batch.

## Deferred material

The following remain at source and are not copied in Batch H:

- `raw/HTTP_RETRIEVAL_LOG.csv`, `raw/SOURCE_CAPTURE_NOTES.md`, and
  `raw/titanic_inventory_summary.json` — explicitly deferred supporting
  provenance/summary material;
- reports, search results, link registers, media inventories, and archivist
  questions — derived or register material requiring a separate review;
- the project script and its generated `__pycache__` bytecode;
- `SOURCE_CAPTURE_HASHES.csv`, `DOWNLOAD_REGISTER.csv`, and the empty-download
  README.

No deferred file was deleted, moved, renamed, overwritten, or placed in the
central archive. Their hashes remain in the Batch H inventory.

## Duplicate review

Duplicate analysis found three exact-hash duplicate groups, all limited to
deferred duplicate copies of top-level reports/questions. None of the four
selected captures is an exact-hash duplicate of another canonical or Batch H
record. Duplicate paths remain separate provenance records; no file was
collapsed.

## Gate

The four selected captures are eligible only for the controlled additive copy
recorded by `BATCH_H_WHOLE_PC_WHOI_TITANIC_MIGRATION_MANIFEST.csv`. No
substantive person, organisation, location, relationship, event, claim,
evidence-item, or case identifiers are allocated by this batch.
