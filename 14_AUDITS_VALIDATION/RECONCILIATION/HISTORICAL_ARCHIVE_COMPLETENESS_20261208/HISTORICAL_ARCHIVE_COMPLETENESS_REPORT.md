# Historical archive completeness audit

- Generated UTC: `2026-12-08T02:07:14+00:00`
- Script: `historical-completeness-20261208-v2`
- Repository branch: `review/quarantine-classification-20261207`
- Scan roots: **26**
- Requested scan roots: **26**; unavailable at scan time: **0**
- Accessible fixed drives at report time: **2**
- Directories skipped because they were inaccessible: **3**
- Repository HEAD snapshot compared: `8f13b84f72512764217160d991e00aceb82d4969`
- Repository remote: `https://github.com/Nortaq-PlayNexus/investigation-master-archive-v2.git`
- Remote branch HEAD observed: `8f13b84f72512764217160d991e00aceb82d4969`
- Local/remote snapshot agreement: **YES**

## Exact totals

| Measure | Count |
|---|---:|
| Eligible historical/local candidates discovered | 238,745 |
| Candidate bytes discovered | 281,441,388,421 |
| SHA-256 hashes completed | 238,738 |
| SHA-256-hashed bytes | 281,168,664,045 |
| Hash errors, changed, or pending files | 7 |
| Hash-error/pending bytes | 272,724,376 |
| Candidates matching a repository SHA-256/LFS OID | 39,548 |
| Verified byte-identity matches (not authenticity/original adjudications) | 39,548 |
| Files proven to be originals by this audit | 0 |
| Candidates with no repository hash match | 199,190 |
| No-match recovery-lead bytes | 239,829,950,034 |
| Unclassified candidates | 152,904 |
| Outstanding classification work (unclassified + hash errors/pending) | 152,911 |
| Duplicate rows | 226,390 |
| Duplicate hash groups | 66,356 |
| Potential misclassification review rows | 200,793 |
| Sensitivity-flagged candidates | 89,244 |
| Current-branch Git LFS pointers | 2,520 |
| Current-branch LFS objects present in local cache | 2,520 |
| Current-branch LFS objects absent from local cache | 0 |
| Current-branch LFS OIDs accepted by fresh-cache remote dry-run | 2,520 |
| Current-branch LFS objects fetched and SHA-256/OID verified | 2,520 |
| Current-branch LFS OIDs not individually remotely established | 0 |
| Failed LFS remote batch checks | 0 |
| Failed LFS uploads observed | 0 |
| Sensitive rows checked for raw-path leakage | 89,251 |
| Raw sensitive paths found in source reports | 0 |

## Interpretation

A repository hash match establishes byte identity with a raw HEAD Git-blob
SHA-256 or a committed Git LFS OID. It does not establish
authenticity, public-release status, privacy clearance, or that a file is
an original rather than a derivative. A no-match row is a recovery lead,
not proof that the material is absent from every remote or historical source.
Institution, location, date, document type, and identifier fields are
provisional bounded classifications. PDF/image visual review and full OCR
were not performed; those rows remain eligible for human review.
NXIVM/EFTA keywords alone are not routing authority; direct provenance and
dated review are required before assigning that bounded supplemental stream.

Current-branch LFS remote/local verification aggregate: **PASS**.
The LFS report separately records current-branch dry-run fetch, all-ref
dry-run fetch, actual audit-cache fetch/hash, and local pointer fsck results.
A dry-run proves remote batch endpoint acceptance; an actual fetch/hash match
establishes byte availability for that OID. Neither proves legal authenticity
or historical custody.

## Privacy boundary

Sensitive rows are represented by redacted paths/names in committed reports.
Original files remain in place. No source was deleted, overwritten, executed,
or made externally accessible by this audit.

## Deliverables

- `HISTORICAL_COLLECTIONS_INDEX.csv.gz` — institution/location/date/type/provenance index.
- `HISTORICAL_MISSING_ORIGINALS.csv.gz` — no current repository hash match.
- `HISTORICAL_HASH_ERRORS.csv` — files not safely hashed or changed during hashing.
- `HISTORICAL_UNCLASSIFIED_MATERIAL.csv.gz` — classification gaps.
- `HISTORICAL_DUPLICATE_FILES.csv.gz` — exact SHA-256 duplicate groups.
- `HISTORICAL_MISCLASSIFICATION_REVIEW.csv.gz` — ambiguous or potentially incorrect provisional classifications.
- `HISTORICAL_LFS_REMOTE_VERIFICATION.csv` — LFS remote/local checks.
- `HISTORICAL_LFS_POINTER_INVENTORY.csv` — every current-branch pointer, OID, declared size and local-cache result.
- `HISTORICAL_ARCHIVE_COMPLETENESS_METRICS.json` — exact totals.
- `HISTORICAL_COLLECTIONS_SUMMARY.json` — aggregate institution/location/date/type/provenance counts.
- `HISTORICAL_PRIVACY_VALIDATION.json` — source-report leakage check and publication boundary.
- `HISTORICAL_SCAN_SCOPE.json` — requested/available roots and bounded exclusions.
- `HISTORICAL_DRIVE_INVENTORY.csv` — accessible fixed-drive inventory at report time.

No archive-completeness claim is made until missing/hash-error, unclassified,
and potential-misclassification queues are resolved or explicitly accepted
by a separate review gate.
