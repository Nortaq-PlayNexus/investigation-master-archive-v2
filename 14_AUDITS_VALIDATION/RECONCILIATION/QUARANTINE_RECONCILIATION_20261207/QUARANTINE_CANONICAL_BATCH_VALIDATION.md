# QRI-20261207 batch validation

- Generated UTC: `2026-12-07T12:45:40.049640+00:00`
- Repository: `D:\INVESTIGATION_MASTER\14_ARCHIVE_HISTORY_AND_AUDITS\investigation-master-archive-v2`
- Batch prefix: `QRI-20261207-`
- Scope: QRI rows only; historical repository LFS/checkout defects are reported separately by the canonical validator.

| Coverage state | Count |
|---|---:|
| `source-only` | 1,223 |
| `verified-copy` | 225 |

| Check | Result | Detail |
|---|---|---|
| `batch coverage rows` | **PASS** | 1448 |
| `batch source rows` | **PASS** | 1448 |
| `verified-copy rows` | **PASS** | 225 |
| `source-only rows` | **PASS** | 1223 |
| `QRI document IDs unique and non-colliding` | **PASS** | 225 document IDs |
| `QRI allocation IDs unique and non-colliding` | **PASS** | 1673 allocation IDs |
| `QRI source/document allocation links` | **PASS** | all QRI source/document allocations linked |
| `QRI crosswalk count and links` | **PASS** | 225 crosswalk rows |
| `QRI destination existence/size/hash` | **PASS** | 0 failures |
| `QRI source-only rows have no document IDs` | **PASS** | source-only rows remain source-only |
| `QRI evidence classifications remain UNKNOWN` | **PASS** | no substantive classification allocated |

The full canonical validator currently retains a historical FAIL for pre-existing destination mismatches outside this QRI batch. This report does not suppress that result; it isolates the reviewed batch's own provenance, destination, and hash checks.
