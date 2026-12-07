# QRI-20261207 classification correction

- Generated UTC: `2026-12-07T12:43:14+00:00`
- Source-capture rows corrected: **225**
- Reason: the initial provisional gate treated archive member names and weak project/software metadata as official-record signals.
- Correction: archive containers and weak official candidates now carry explicit review, unresolved, or exclusion labels as retained source captures; no source file, copied destination, or provenance row was deleted.

## Prior state before this correction pass

| Disposition | Count |
|---|---:|
| `COPIED_HASH_VERIFIED_PUBLIC_CANDIDATE` | 15 |
| `EXCLUDED_UNRELATED_CONTAINER_COPIED_HASH_VERIFIED` | 35 |
| `REVIEW_REQUIRED_CONTAINER_COPIED_HASH_VERIFIED` | 1 |
| `REVIEW_REQUIRED_RESEARCH_COPIED_HASH_VERIFIED` | 54 |
| `UNRESOLVED_LOCAL_REVIEW_COPIED_HASH_VERIFIED` | 91 |
| `UNRESOLVED_OFFICIAL_CANDIDATE_COPIED_HASH_VERIFIED` | 29 |

## Corrected state after this pass

| Disposition | Count |
|---|---:|
| `COPIED_HASH_VERIFIED_PUBLIC_CANDIDATE` | 15 |
| `EXCLUDED_UNRELATED_CONTAINER_COPIED_HASH_VERIFIED` | 35 |
| `REVIEW_REQUIRED_CONTAINER_COPIED_HASH_VERIFIED` | 1 |
| `REVIEW_REQUIRED_RESEARCH_COPIED_HASH_VERIFIED` | 54 |
| `UNRESOLVED_LOCAL_REVIEW_COPIED_HASH_VERIFIED` | 91 |
| `UNRESOLVED_OFFICIAL_CANDIDATE_COPIED_HASH_VERIFIED` | 29 |

All copied rows remain independently hash-verified in the migration manifest and canonical batch validation. The correction changes only provisional routing/classification fields; it does not assert authenticity, legal effect, or substantive truth.
