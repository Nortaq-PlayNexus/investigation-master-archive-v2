# Master Archive Phase 1 — Structure and Scope Report

- **Generated UTC:** `2026-12-02T19:53:26.388175+00:00`
- **Phase:** `1 — complete inventory and scope review`
- **Migration status:** `NOT STARTED`
- **Source mutation:** `NONE`
- **Content hashing:** `DEFERRED; no file bytes were read for hashing`
- **Remote/publish status:** `NO GITHUB REMOTE CONFIGURED; NOTHING PUSHED`

## Executive finding

The named source roots yielded **366,328 file records** totalling **275,899,159,006 bytes** at inventory time. The inventory is a scope and provenance baseline, not an approval to migrate every file. The broad home directory and Downloads contain substantial unrelated software, cache, installer, media, and personal material; those records are retained as `review-required` or `exclude-default` rather than silently treated as evidence.

The original Royal Commission repository is included as a source root. Its tracked application and documentation files are distinguished from `node_modules`, `dist`, browser-profile data, and other generated/runtime material. Existing investigation workspaces remain in their original locations and have not been merged.

## Source inventory

| Source | Exists | Files | Bytes | Directories | Scan mode | Scan errors | Git-tracked |
|---|---:|---:|---:|---:|---|---:|---:|
| `existing_repository` | True | 3,570 | 222,140,673 | 778 | `recursive` | 0 | 12 |
| `downloads` | True | 153,075 | 99,256,770,249 | 12,129 | `recursive` | 0 | 0 |
| `master_workspace` | True | 203,997 | 175,963,101,043 | 7,734 | `recursive` | 0 | 0 |
| `assange_hamilton_byrne_session` | True | 38 | 3,197,016 | 2 | `recursive` | 0 | 0 |
| `newhaven_cross_archive` | True | 405 | 208,247,709 | 33 | `recursive` | 0 | 0 |
| `government_document_harvester` | True | 35 | 51,351,522 | 3 | `recursive` | 0 | 0 |
| `investigations_directory` | True | 0 | 0 | 0 | `recursive` | 0 | 0 |
| `investigation_hq` | True | 5,118 | 144,194,033 | 596 | `recursive` | 0 | 0 |
| `home_root_direct_files` | True | 90 | 50,156,761 | 0 | `direct-files-only` | 0 | 0 |

## Provisional disposition counts

| Disposition | Files | Meaning |
|---|---:|---|
| `candidate` | 187,330 | Named investigation/evidence material or original repository material requiring document-level review. |
| `review-required` | 15,357 | Broad Downloads/home scope where filename/path alone is insufficient to establish relevance. |
| `exclude-default` | 163,641 | Runtime/cache/credential candidates or generated material not to migrate by default. |

These are **provisional inventory labels**, not evidence classifications. They must not be converted into FACT, REPORTED, or any other investigative conclusion.

## File-type profile

| File type | Files |
|---|---:|
| `unknown` | 174,167 |
| `document-or-text` | 130,565 |
| `structured-data` | 52,312 |
| `image` | 7,271 |
| `archive` | 656 |
| `audio-video` | 654 |
| `executable-or-binary` | 539 |
| `database` | 164 |

Top extensions:

`.js` (78,984), `.html` (64,590), `.json` (36,096), `.txt` (31,647), `.md` (27,978), `.map` (18,722), `.py` (16,281), `.csv` (15,739), `[no-extension]` (15,158), `.pyc` (13,749), `.ts` (10,393), `.mjs` (7,470), `.pdf` (5,918), `.jpg` (4,793), `.c` (3,515), `.png` (2,378), `.ashx` (1,446), `.cjs` (975), `.cts` (817), `.zip` (612)

## Safety and review flags

| Flag | Files |
|---|---:|
| `content-hash-deferred` | 366,328 |
| `generated-runtime-or-cache` | 163,632 |
| `investigation-named-path` | 114,608 |
| `sensitive-topic-candidate` | 30,389 |
| `binary-or-media` | 9,120 |
| `archive-container-not-inspected` | 656 |
| `large-over-50MiB` | 427 |
| `existing-hash-or-manifest-candidate` | 405 |
| `secret-or-credential-candidate` | 17 |

Credential candidates, browser profiles, virtual environments, dependency trees, caches, generated distributions, and operating-system files are not eligible for automatic migration. Large files and archive containers require a storage/LFS decision before any copy operation.

## Home-directory scope boundary

The `C:\Users\PlayNexus` source is intentionally represented by direct files plus a top-level scope register. The named investigation directories are scanned separately. Other top-level directories are not recursively included because the home directory contains unrelated projects, applications, caches, installers, media, and system state.

Named/direct top-level entries recorded: 6. See `PHASE1_SCOPE_REGISTER.csv` and the JSON inventory for the exact paths.

## Proposed destination architecture

The following architecture is recorded for review and is **not yet populated**:

```text
00_ADMINISTRATION/
01_MASTER_INDEX/
02_PEOPLE/
03_ORGANISATIONS/
04_LOCATIONS_PROPERTIES/
05_RELATIONSHIPS_NETWORKS/
06_CASES_EVENTS/
07_DOCUMENT_ARCHIVE/
08_LEGAL_RECORDS/
09_GOVERNMENT_RECORDS/
10_MEDIA_ARCHIVE/
11_RESEARCH_ANALYSIS/
12_EVIDENCE_CROSS_REFERENCES/
13_ACQUISITION_LOGS/
14_AUDITS_VALIDATION/
15_EXPORTS_REPORTS/
99_QUARANTINE/
```

The canonical document archive should hold one copy of each acquired source file. Entity and case records should reference permanent document IDs rather than duplicating PDFs. Existing source folders, checkpoints, classifications, and append-only histories must remain preserved as provenance during later migration.

## Phase 1 limitations

- 0 best-effort access/scan errors were observed; these require a follow-up access log.
- No content hashes were calculated. Existing SHA-256 manifests were only identified by filename/path and were not rewritten.
- Archive containers were not opened or restructured.
- No entity resolution, claim assessment, relationship merging, or investigative research was performed.
- File relevance is provisional and may require manual review of metadata or authorised content.
- The inventory can change as source workspaces continue to change; rerun the script before Phase 2 approval.

## Required Phase 2 review decisions

1. Approve the destination architecture and permanent-ID policy.
2. Define which `review-required` Downloads/home records are in scope.
3. Decide whether original documents are stored locally, through Git LFS, or in another controlled evidence store.
4. Approve treatment of duplicates: preserve all originals, record same-hash relationships, and never delete silently.
5. Define redaction and access rules for living-person, victim, medical, address, correspondence, and other sensitive material.
6. Approve a migration map before any copy, rename, or directory restructuring.
