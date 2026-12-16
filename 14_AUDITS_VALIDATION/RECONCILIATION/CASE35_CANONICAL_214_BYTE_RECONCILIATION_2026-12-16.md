# Case Study 35 — existing canonical 214-row byte reconciliation

**Audit date:** 16 December 2026  
**Scope:** 214 source-inventory rows previously classified as preserve-control (144), preserve-register (45), or preserve-source (25).

## Result

The Batch L migration manifest records all 214 rows as `already-present-same-hash`, with matching source/destination SHA-256 fields and byte counts. Comparing the current GitHub tree against the recorded destination byte counts produces:

| Current Git tree result | Rows |
|---|---:|
| Same byte count (not independently SHA-256 verified) | 31 |
| Different byte count | 178 |
| Four log files not tracked at the recorded destination | 4 |
| One PDF LFS pointer relocated by Batch R | 1 |
| **Total** | **214** |

The 178 byte-count differences break down as: 108 rows by 1 byte; 27 by 2–20 bytes; 20 by 21–200 bytes; 4 by 201–1,000 bytes; and 19 by more than 1,000 bytes.

Sixteen of the 178 current-path mismatches are PDF files represented by 131–133-byte Git LFS pointer files rather than the original multi-hundred-kilobyte or multi-megabyte PDF bytes. A seventeenth PDF pointer, for the Phase 3 capture, is the one relocated row. The original Batch L manifest marks all 214 rows `source_lfs_tracked=False` and `source_lfs_pointer=False`; those flags do not describe the current Git tree's pointer state.

The four untracked log files are `relevance_stderr.log`, `relevance_stdout.log`, `runner_stderr.log`, and `runner_stdout.log`. They remain inventory-only; this audit did not recreate them.

## Interpretation

- The 31 same-size rows are not proven identical; equal length is not a hash comparison.
- The 178 different-size rows are not all necessarily corrupted. The 108 one-byte differences and many small differences are consistent with line-ending or text normalization, but that cause is not established for every file.
- The LFS pointer rows show that the Git tree currently contains pointer text, not the declared PDF bytes. The corresponding LFS objects must be hydrated and verified before those records are treated as accessible originals.
- The four missing logs are not source documents and were not reconstructed.
- The original Batch L `already-present-same-hash` status cannot be relied on as proof of the bytes currently stored in Git.

## Preservation change

The repository `.gitattributes` now disables Git text/EOL conversion for acquired and derived archive paths. This is a forward-looking control only. It does not restore earlier byte differences or hydrate LFS objects.

## Required next step

Run the read-only PowerShell comparator in `00_ADMINISTRATION/TOOLS/CASE35_DOCHUNTER/compare_source_bytes.ps1` against the original D-drive source and the local clone checked out to the integrated-upgrade branch. It compares source inventory hashes, current destination hashes, byte counts, and LFS pointer state without copying, moving, deleting, or rewriting source files. The resulting CSV should be reviewed before any restoration or hash-register update.

The 214-row comparison data is in [the machine-readable reconciliation register](CASE35_CANONICAL_214_BYTE_RECONCILIATION_2026-12-16.csv).
