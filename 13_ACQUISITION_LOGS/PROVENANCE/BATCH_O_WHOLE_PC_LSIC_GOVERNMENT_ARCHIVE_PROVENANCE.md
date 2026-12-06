# BATCH_O_WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE provenance

- **Source workspace:** `C:/Users/PlayNexus/lsic`
- **Source scope ID:** `lsic_government_archive`
- **Inventory:** `C:/Users/PlayNexus/investigation-master-archive-v2/13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE_INVENTORY.csv`
- **Migration manifest:** `C:/Users/PlayNexus/investigation-master-archive-v2/13_ACQUISITION_LOGS/PROVENANCE/BATCH_O_WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE_MIGRATION_MANIFEST.csv`
- **Acquisition declaration:** The requester states that the files in the
  source workspace are legitimate originals obtained directly from
  government archives. This batch preserves that declaration, the source
  relative paths, source bytes, and SHA-256 values without inferring
  identities, claims, or evidence classifications.
- **Operation:** additive copy; the source workspace remains unchanged.
- **Operation Forest boundary:** the missing Operation Forest 40,000-record
  archive was not present in this source workspace. A zero-byte `prov-of.html`
  placeholder, where present, is recorded as incomplete and is not treated
  as that archive.
- **Volatile crawler files:** `inq-rank.txt` and `tmp.html` were observed
  changing during acquisition. They remain source-only/deferred rather than
  being copied as completed government-document originals.

## Inventory accounting

| Archive layer | Files | Bytes |
|---|---:|---:|
| `ocr-or-transcript` | 458 | 10,531,954 |
| `quarantine-or-unclassified` | 12 | 0 |
| `register-or-index` | 26 | 2,219,354 |
| `source-or-evidence` | 566 | 670,954,000 |

PDFs and HTML/page captures are routed to the originals layer. Text
sidecars are routed to `07_DOCUMENT_ARCHIVE/03_OCR` as derivatives.
Root-level indexes, manifests, API/XML responses, and acquisition
support files are routed under `13_ACQUISITION_LOGS/PROVENANCE`.
Incomplete zero-byte entries and volatile crawler work files remain
source-only/deferred.
