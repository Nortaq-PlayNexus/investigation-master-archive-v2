# Quarantine reorganisation audit — 16 December 2026

## Completed on the working branch

- Repository: `Nortaq-PlayNexus/investigation-master-archive-v2`
- Working branch: `audit/quarantine-reorg-2026-12-16`
- Base branch: `main` (unchanged; no merge performed)
- Before: 7,625 tracked entries (7,303 files; 322 directories).
- Relocated: **7,300 files**.
- Removed: **3 empty `.gitkeep` placeholders**.
- Remaining under `99_QUARANTINE`: **0 entries**.
- Relocation commit: `44fcc739d620b58e1ac77eba00ae178765f8f0e8`.

## Destination routing

| Collection | Destination |
|---|---|
| 4,660 reference-extraction files | `07_DOCUMENT_ARCHIVE/05_METADATA/...` |
| 1,921 verification/OCR sidecars | `07_DOCUMENT_ARCHIVE/05_METADATA/...` (original internal structure retained) |
| 17 reports | `14_AUDITS_VALIDATION/VALIDATION_REPORTS/...` |
| 10 Phase 2 controls/registers | `14_AUDITS_VALIDATION/RECONCILIATION/...` |
| 156 Phase 3 recovery files | `13_ACQUISITION_LOGS/PROVENANCE/...` |
| 33 Phase 4 recovery files | `11_RESEARCH_ANALYSIS/REPORTS/...` |
| 496 DOJ/EFTA research files | `11_RESEARCH_ANALYSIS/REPORTS/...` |
| 6 C-drive refresh files | `07_DOCUMENT_ARCHIVE/01_ORIGINALS/...` |
| Quarantine instructions | `00_ADMINISTRATION/CONTROL/ARCHIVE_NOTES` |

Existing destination collections were merged where necessary. The pre-existing destination files were retained; no same-path collisions were found in the source subtrees.

## Integrity

- Git subtree moves retained the original blob objects; file contents were not rewritten.
- Existing Batch L SHA-256 values are included for 7293 Case35 files.
- Existing duplicate groups were not collapsed.
- The three empty placeholders were removed; no evidence files were deleted.
- The original quarantine README was retained in the administration archive.

## File-level audit records

- `13_ACQUISITION_LOGS/PROVENANCE/QUARANTINE_REORGANISATION_MAP_2026-12-16.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/QUARANTINE_REORGANISATION_MOVE_MANIFEST_2026-12-16.csv`

The move manifest records source and destination paths, Git blob SHA, size, operation, and existing Batch L SHA-256 where available. Git blob SHA is not a substitute for SHA-256.

## Validation

The full tree was re-fetched after the move. The quarantine subtree now has 0 tracked entries. Main remains untouched. This is a structural reorganisation, not a claim that extracted text, OCR, or investigative leads are independently verified facts.
