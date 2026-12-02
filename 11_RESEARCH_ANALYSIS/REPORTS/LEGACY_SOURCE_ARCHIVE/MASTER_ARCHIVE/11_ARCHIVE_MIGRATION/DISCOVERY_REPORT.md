# Archive Discovery Report

**Investigation:** Lake Eildon / The Family / Anne Hamilton-Byrne
**Discovery date:** 2026-11-18
**Mode:** Read-only discovery and audit
**Status:** Discovery inventory complete; migration not yet complete

## Executive result

The canonical migration source is `C:\Users\PlayNexus\investigations\lake-eildon-the-family`. It is the newest and most complete working tree, but it is not the whole archive. Earlier snapshot directories contain phases 2-20 and additional historical material. The source workspaces remain untouched.

The inventory contains 4,274 file rows and 4,680,807,240 bytes across the selected workspace, seven investigation snapshots, root-level external candidate files, and five investigation archive containers. SHA-256 hashing succeeded for 4,273 rows. One unrelated locked file could not be hashed and is recorded below.

## Discovery method

- Enumerated the selected workspace recursively.
- Enumerated all seven named investigation snapshots recursively.
- Enumerated root-level files in `Downloads`, `Desktop` and `Documents` for candidate review.
- Added the five root investigation archive containers explicitly.
- Recorded source path, relative path, source kind, phase/area label, size, modification time, SHA-256, classification, copy policy and discovery status.
- Did not copy, move, rename, delete or modify any source file.

The generated inventory is `discovery_inventory.csv`. The repeatable discovery script is `..\..\tools\archive_audit\discover.ps1` relative to this report.

## Candidate locations

| Candidate | Files | Bytes | Treatment |
| --- | ---: | ---: | --- |
| `investigations\lake-eildon-the-family` | 1,830 | 466,091,564 | Canonical source copy |
| Seven investigation snapshots | 2,065 | 306,288,380 | Preserve, hash-compare and map |
| Root-level `Downloads` candidates | 345 | 1,523,882,851 | Review; includes relevant property, TCC, LFAC, PROV and legal files plus unrelated downloads |
| Root-level `Desktop` candidates | 16 | 23,270 | Review; no automatic migration |
| `Documents` candidates | 13 | 239,309 | Review; one locked ShareX database is not investigation material |
| Five root archive containers | 5 | 2,384,281,866 | Preserve locally; avoid redundant Git copy unless justified |

The Downloads total includes unrelated files because root-level discovery was intentionally broad. Only files established as relevant will enter the evidence tree; all excluded candidates will be recorded with a reason.

## Investigation snapshots

| Snapshot | Files | Bytes |
| --- | ---: | ---: |
| `lake-eildon-the-family_full_backup_2026-11-15_pre_master` | 144 | 8,135,580 |
| `lake-eildon-the-family_phase3_backup_2026-11-15` | 59 | 5,046,997 |
| `lake-eildon-the-family_phase5_backup_2026-11-15` | 282 | 57,854,023 |
| `lake-eildon-the-family_phase6_backup_20261116_124330` | 355 | 58,490,818 |
| `lake-eildon-the-family_phase7_backup_20261116_125923` | 376 | 58,625,408 |
| `lake-eildon-the-family_phase8_backup_20261116_131414` | 391 | 58,785,114 |
| `lake-eildon-the-family_phase9_backup_20261116_141431` | 458 | 59,350,440 |

## Current workspace phase coverage

The selected workspace contains:

- `data\phase6`, `data\phase12` through `data\phase15`, `data\phase16a`, and `data\phase17` through `data\phase20`;
- `phase21` through `phase27`;
- `phase30`;
- `PHASE_31` through `PHASE_40`; and
- `phase4_visual_intelligence_app`.

The current tree also contains `dossiers`, `evidence`, `journalist_package`, `logs`, `notes`, `reports`, `scripts`, `sources` and `tools` directories. The phase naming is not uniform, so the phase master register must preserve both the normalized phase number and the original path.

## Archive containers

| Container | Size | Read-only result |
| --- | ---: | --- |
| `C:\Users\PlayNexus\investigations.zip` | 325,725,955 | ZIP listing: 2,901 entries |
| `C:\Users\PlayNexus\investigations (2).zip` | 575,188,208 | ZIP listing: 3,344 entries |
| `C:\Users\PlayNexus\investigations (3).zip` | 593,286,536 | ZIP listing: 3,735 entries |
| `C:\Users\PlayNexus\investigations (2).7z` | 569,741,088 | Container lists `investigations (2).zip`; `7z` extractor unavailable |
| `C:\Users\PlayNexus\investigations (3).zip.zst` | 320,340,079 | TAR listing: 3,735 entries |

The canonical workspace also contains small phase/package ZIPs: `PHASE_35.zip` (65 entries), `PHASE_36.zip` (64), `PHASE_37.zip` (76), `PHASE_38.zip` (53) and `journalist_package.zip` (9). These will be retained as source artifacts and checked against extracted files.

## Hash and duplicate results

- Inventory rows: 4,274.
- SHA-256 rows successfully hashed: 4,273.
- Unique SHA-256 values: 2,105.
- Duplicate hash groups: 431.
- Files represented in duplicate groups: 2,599.
- Largest duplicate group: 20 paths.
- Hash error: `C:\Users\PlayNexus\Documents\ShareX\History.db`, locked by another process; it is not classified as investigation evidence.

Duplicates are not deletion candidates. The migration will retain one canonical content copy where appropriate and record every original path in the duplicate/provenance register.

## Relevant external candidates observed

Root-level Downloads includes candidate source material such as:

- TCC financial statements and annual reports from 2014-15 through 2025-26;
- LFAC financial statements and constitutional material;
- the Ferny Creek / Belgrave property report and Lot 2 property report;
- PROV OCR, research notes and scanned manifest PDFs;
- court judgments, pleadings and legal records;
- `Organised_Financial_Legal_Records.pdf`;
- `OpenCode_Anne_Hamilton_Byrne_Complete_Archive_Text.txt` and related research notes;
- `TheFamily_201801_archive.torrent` and Family-related media/archive files; and
- existing `Lake_Eildon_Case_Dashboard.html` copies.

These are candidates only. They require content-level classification and provenance mapping before being promoted into the master evidence tree.

## Tooling limitations

- `7z` is not installed; the `.7z` container has not been extracted.
- Python modules `py7zr` and `zstandard` were not available during discovery.
- Windows `tar` could list the `.zip.zst` container and the single wrapper entry in the `.7z` file, but this is not treated as full extraction.
- `repos.json` in the user profile was detected as binary and was not used as an authoritative source.

These limitations are recorded rather than silently omitting the affected containers.

## Migration decision and next controls

1. Use the current workspace as the canonical source, as documented in `CANONICAL_WORKSPACE_DECISION.md`.
2. Copy the canonical tree into the master archive without changing source paths or source contents.
3. Compare snapshots by SHA-256; copy unique files and record exact duplicates/conflicts with all original paths.
4. Classify external candidates before copying them into raw evidence, derived material or exclusions.
5. Keep the large redundant investigation containers local unless Git LFS capacity and evidentiary value justify inclusion; record all such decisions.
6. Generate phase, source, entity, claim, chronology, provenance, duplicate and exclusion registers before creating the dashboard or GitHub remote.
