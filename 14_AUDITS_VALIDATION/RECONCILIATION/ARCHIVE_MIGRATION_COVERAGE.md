# Archive migration coverage and domain navigation

- **Generated UTC:** `2026-12-06T06:28:30.157567+00:00`
- **Inputs:** `MASTER_ARCHIVE_INVENTORY.json`, reviewed supplemental inventories under `13_ACQUISITION_LOGS/PROVENANCE/`, and all migration manifests under that directory
- **Operation:** generated indexes only; no source file was copied, moved, renamed, or overwritten

## Coverage

| Coverage state | Records |
|---|---:|
| `deferred-review` | 483 |
| `excluded-generated-or-backup` | 52 |
| `verified-copy` | 13,910 |
| **Inventory rows** | **14,445** |

Hash-reconciled copied records: **13,910**.
The coverage CSV keeps source paths, declared sizes, hashes, LFS state,
selected migration status, and canonical destination paths. It is a
navigation and audit output, not a canonical document register.

## Domain navigation

Each domain index points to a canonical destination under
`07_DOCUMENT_ARCHIVE/01_ORIGINALS/` or the appropriate derived/index
layer. Originals are not duplicated into legal, government, media, or
research folders.

Routing is based only on provisional path, filename, file-type, and
existing archive-layer signals. `PROVISIONAL_ROUTING_CANDIDATE` does
not establish document type, provenance, legal effect, identity, or
evidence classification. Human review can refine a route without
altering the original migration record.

| Navigation index | Records |
|---|---:|
| `08_LEGAL_RECORDS/COURT_PROCEEDINGS/LEGAL_DOCUMENT_NAVIGATION.csv` | 415 |
| `08_LEGAL_RECORDS/FILINGS/FILING_AND_NOTICE_NAVIGATION.csv` | 42 |
| `08_LEGAL_RECORDS/INQUESTS/INQUEST_NAVIGATION.csv` | 9 |
| `08_LEGAL_RECORDS/JUDGMENTS/JUDGMENT_NAVIGATION.csv` | 14 |
| `09_GOVERNMENT_RECORDS/ARCHIVES/GOVERNMENT_ARCHIVAL_NAVIGATION.csv` | 169 |
| `09_GOVERNMENT_RECORDS/FOI/FOI_NAVIGATION.csv` | 6 |
| `09_GOVERNMENT_RECORDS/REGISTERS/GOVERNMENT_REGISTER_NAVIGATION.csv` | 30 |
| `09_GOVERNMENT_RECORDS/REGULATORY/REGULATORY_NAVIGATION.csv` | 27 |
| `10_MEDIA_ARCHIVE/AUDIO/MEDIA_AUDIO_NAVIGATION.csv` | 1 |
| `10_MEDIA_ARCHIVE/CAPTURES/MEDIA_CAPTURE_NAVIGATION.csv` | 370 |
| `10_MEDIA_ARCHIVE/IMAGES/MEDIA_IMAGE_NAVIGATION.csv` | 527 |
| `10_MEDIA_ARCHIVE/VIDEO/MEDIA_VIDEO_NAVIGATION.csv` | 6 |
| `11_RESEARCH_ANALYSIS/INDEXES/RESEARCH_REPORT_NAVIGATION.csv` | 1,324 |
| `11_RESEARCH_ANALYSIS/INDEXES/RESEARCH_REGISTER_NAVIGATION.csv` | 1,634 |

Source inventory IDs in these indexes remain inventory references.
The separate mechanical source/document pass provides stable `S` and
`D` crosswalks in `01_MASTER_INDEX/REGISTERS/`; allocation of `EV`, person,
organisation, location, relationship, claim, case, or event IDs remains
gated by substantive archive review and reconciliation.
