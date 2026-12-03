# NXIVM/EFTA collection validation

- **Status:** **PRE-MOVE PASS — POST-MOVE RERUN REQUIRED**
- **Generated UTC:** `2026-12-03T03:15:33.795624+00:00`
- **Restricted derivative missing files allowed:** `false`
- **Scope:** additive NXIVM/EFTA provenance, preservation, cross-reference,
  classification-boundary, privacy-path, and legacy-integrity checks.

## Validation timing\n\nThe PASS results below were generated before the register-directory move. Their paths have been updated for the new layout, but the validator has not yet been rerun against this branch. Do not treat this report as post-move validation until the collection validator and canonical register validator pass locally.\n\n## Checks

| Check | Result | Detail |
|---|---|---|
| `file:01_MASTER_INDEX\REGISTERS\NXIVM_EFTA_DOCUMENT_REGISTER.csv` | **PASS** | present |
| `file:01_MASTER_INDEX\REGISTERS\NXIVM_EFTA_SOURCE_REGISTER.csv` | **PASS** | present |
| `file:01_MASTER_INDEX\REGISTERS\NXIVM_EFTA_PAGE_REGISTER.csv` | **PASS** | present |
| `file:01_MASTER_INDEX\REGISTERS\NXIVM_EFTA_RELATION_REGISTER.csv` | **PASS** | present |
| `file:01_MASTER_INDEX\REGISTERS\NXIVM_EFTA_ATTACHMENT_REGISTER.csv` | **PASS** | present |
| `file:01_MASTER_INDEX\REGISTERS\NXIVM_EFTA_TRANSCRIPTION_REGISTER.csv` | **PASS** | present |
| `file:01_MASTER_INDEX\REGISTERS\NXIVM_EFTA_PAGE_COMPARISON.csv` | **PASS** | present |
| `file:14_AUDITS_VALIDATION\DUPLICATE_ANALYSIS\NXIVM_EFTA_DUPLICATE_REPORT.csv` | **PASS** | present |
| `file:14_AUDITS_VALIDATION\HASH_MANIFESTS\NXIVM_EFTA_SHA256_MANIFEST.csv` | **PASS** | present |
| `file:14_AUDITS_VALIDATION\RECONCILIATION\NXIVM_EFTA_SEARCH_COVERAGE.json` | **PASS** | present |
| `file:14_AUDITS_VALIDATION\RECONCILIATION\NXIVM_EFTA_FOLLOWUP_SEARCH_COVERAGE.json` | **PASS** | present |
| `file:14_AUDITS_VALIDATION\RECONCILIATION\NXIVM_LEGACY_BASELINE.json` | **PASS** | present |
| `collection:document-count` | **PASS** | 15 rows / 15 expected |
| `collection:source-count` | **PASS** | 15 rows / 15 expected |
| `collection:document-ids` | **PASS** | unique permanent D IDs in canonical format |
| `collection:source-ids` | **PASS** | unique permanent S IDs in canonical format |
| `collection:classification-vocabulary` | **PASS** | collection classifications use the controlled taxonomy |
| `collection:no-entity-or-claim-ids` | **PASS** | collection registers allocate only existing S/D IDs |
| `originals:hashes-and-paths` | **PASS** | 0 failures |
| `provenance:collection-register-links` | **PASS** | 0 document/source link failures |
| `provenance:urls` | **PASS** | 0 invalid or missing URLs |
| `references:page-bates` | **PASS** | 0 documents have incomplete or invalid page/Bates maps |
| `references:related-records` | **PASS** | 0 dangling relation rows |
| `references:page-comparison` | **PASS** | 10 comparison rows retained |
| `transcriptions:derivative-register` | **PASS** | 7 reader-contributed derivative rows retained |
| `attachments:explicit-occurrences` | **PASS** | 4 explicit attachment filename occurrences |
| `attachments:no-fabricated-document` | **PASS** | attachment bytes and a separate D ID were not inferred |
| `duplicates:exact-hashes` | **PASS** | all acquired collection PDFs have distinct exact hashes |
| `hash-manifest:collection-original-inventory` | **PASS** | 15 canonical original paths inventoried |
| `duplicates:near-duplicate-report` | **PASS** | 7 relation/candidate rows retained without collapse |
| `hash-manifest:tracked-originals` | **PASS** | 0 manifest mismatches |
| `hash-manifest:restricted-derivatives` | **PASS** | all restricted derivatives present in this working archive |
| `search-coverage:attachment-query` | **PASS** | 4 exact-query records retained |
| `search-coverage:followup` | **PASS** | 16 follow-up queries retained |
| `legacy-integrity:baseline` | **PASS** | 4100 files; aggregate 5ff07305c09c7bc53258b8af4ee3330c5591a5282f95b2f2f5af8d5b8a894cfe |
| `privacy:raw-derivatives-not-tracked` | **PASS** | 1 tracked paths under sensitive quarantine |

## Counts

| Measure | Count |
|---|---:|
| Documents | 15 |
| Sources | 15 |
| Pages | 92 |
| Relations | 45 |
| Attachments | 4 |
| Duplicate Rows | 7 |
| Manifest Rows | 233 |
| Restricted Derivatives Missing | 0 |
| Legacy Files | 4,100 |

The validation does not authenticate source-reported allegations, resolve identities,
or allocate claim/entity/event/evidence/case IDs. Raw sensitive derivatives remain
outside ordinary tracked publication paths.
