# QUARANTINE_RECONCILIATION_20261207 final report

## Scope

- Intake: `D:\INVESTIGATION_MASTER\99_UNSORTED_AND_QUARANTINE\DOWNLOADS_INTAKE_REVIEW\COMPLETION_REVIEW_INTAKE`
- Repository checkout: `D:\INVESTIGATION_MASTER\14_ARCHIVE_HISTORY_AND_AUDITS\investigation-master-archive-v2`
- Branch: `review/quarantine-classification-20261207`
- Base/working HEAD: `73540e5563672d02e28d476dc25eb7b1febb39d0`
- Files: **5,750**; bytes: **40,155,810,860**

## Classification

| Disposition | Count |
|---|---:|
| `ALREADY_REPRESENTED_EXACT_HASH` | 432 |
| `COPIED_HASH_VERIFIED_PUBLIC_CANDIDATE` | 15 |
| `EXCLUDED_SECURITY_OR_SOFTWARE` | 2,226 |
| `EXCLUDED_UNRELATED_CONTAINER` | 170 |
| `EXCLUDED_UNRELATED_CONTAINER_COPIED_HASH_VERIFIED` | 35 |
| `RESTRICTED_LOCAL_ONLY` | 2,076 |
| `REVIEW_REQUIRED_CONTAINER` | 1 |
| `REVIEW_REQUIRED_CONTAINER_COPIED_HASH_VERIFIED` | 1 |
| `REVIEW_REQUIRED_MEDIA` | 6 |
| `REVIEW_REQUIRED_RESEARCH` | 66 |
| `REVIEW_REQUIRED_RESEARCH_COPIED_HASH_VERIFIED` | 54 |
| `UNRESOLVED_LOCAL_REVIEW` | 544 |
| `UNRESOLVED_LOCAL_REVIEW_COPIED_HASH_VERIFIED` | 91 |
| `UNRESOLVED_OFFICIAL_CANDIDATE` | 4 |
| `UNRESOLVED_OFFICIAL_CANDIDATE_COPIED_HASH_VERIFIED` | 29 |

## Official records

- Individually indexed official/official-identifier candidates: **5,191**.
- Official identifiers, titles, agencies, dates, original locations, proposed/canonical locations, hashes and verification status are in `QUARANTINE_OFFICIAL_DOCUMENT_INDEX.csv`.
- Allowlisted endpoint/identifier checks, when run, are recorded separately in `QUARANTINE_OFFICIAL_SOURCE_VERIFICATION.csv`; they do not establish authenticity or legal effect.
- Local identifier/context review is not a substitute for external authenticity verification; unverified material remains explicitly labelled.

## Duplicates and versions

- Duplicate/represented/version-review rows: **3,522**.
- Exact byte duplicates retain separate intake provenance rows. No source was deleted or collapsed.
- Identifier matches with different bytes are flagged for redaction/version/attachment review.

## Migration

- Hash-verified copies: **225**.
- Destination mismatches: **0**.
- Copy destinations are additive under `07_DOCUMENT_ARCHIVE/01_ORIGINALS/` and are recorded in the batch manifest and append-only canonical registers.
- Restricted/private/security-risk rows remain local-only. Container and unresolved rows that were retained from the initial provisional copy are explicitly labeled as hash-verified source captures pending review; no sensitive values are reproduced in committed reports.

## Conservative post-copy correction

- The initial candidate gate was corrected after review because archive-member names and weak project/software metadata could overstate official-record status.
- **225** retained copies were reclassified without changing source bytes, destination hashes, or provenance links. Current labels are: **15** provisional public candidates; **35** excluded container captures; **1** container-review captures; **54** research-review captures; **91** unresolved local-review captures; and **29** unresolved-official captures.
- Details are in `QUARANTINE_CLASSIFICATION_CORRECTION_20261207.md`; these labels do not establish authenticity, legal effect, or substantive truth.

## Limitations and remaining work

- External official-repository verification is recorded conservatively; identifiers and local content context do not by themselves establish authenticity.
- Near-duplicate detection is conservative and flags identifier/name/version conflicts for human review; it does not merge independent provenance.
- Audio/video transcription was not performed; media rows are metadata-only unless separately reviewed.
- The GitHub pull request URL is added to the handover after the validated branch is pushed.
