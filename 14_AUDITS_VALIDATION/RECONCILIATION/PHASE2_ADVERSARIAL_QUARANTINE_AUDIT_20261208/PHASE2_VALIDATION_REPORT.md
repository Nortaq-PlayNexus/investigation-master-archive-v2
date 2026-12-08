# PHASE2_VALIDATION_REPORT

- Status: **PASS**
- Generated UTC: `2026-12-07T23:40:59+00:00`

| Check | Result | Detail |
|---|---|---|
| all Phase 1 files have Phase 2 rows | PASS | `True` |
| restricted rows individually reviewed | PASS | `True` |
| security/software rows individually reviewed | PASS | `True` |
| all migrated copies independently hashed | PASS | `True` |
| migrated destination hashes and sizes pass | PASS | `True` |
| historical missing originals emitted | PASS | `True` |
| regression tests pass | PASS | `True` |
| Phase 2 checkpoint database exists | PASS | `True` |
| source root was not a write target | PASS | `True` |

## Historical discrepancy categories

| Category | Count |
|---|---:|
| `CHECKOUT_FILTER_SIZE_DELTA` | 2,020 |
| `MISSING_DESTINATION` | 14 |
| `OK` | 12,123 |
| `REGISTER_OR_CONTENT_SIZE_MISMATCH` | 15 |

The Phase 2 validation is scope-specific. It does not erase the known
historical canonical-validator report and does not certify authenticity,
legal effect, malware safety, privacy clearance, or archive completeness.
