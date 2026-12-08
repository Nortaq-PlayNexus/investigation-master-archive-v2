# PHASE 2 — adversarial quarantine audit and evidence recovery

- Generated UTC: `2026-12-07T23:40:59+00:00`
- Script: `phase2-20261208-v2`
- Phase 1 state database: `D:\INVESTIGATION_MASTER\14_ARCHIVE_HISTORY_AND_AUDITS\QUARANTINE_RECONCILIATION_20261207_WORK\state.sqlite3` (read-only)
- Phase 2 checkpoint database: `D:\INVESTIGATION_MASTER\14_ARCHIVE_HISTORY_AND_AUDITS\PHASE2_ADVERSARIAL_QUARANTINE_AUDIT_20261208_WORK\phase2.sqlite3`
- Intake: `D:\INVESTIGATION_MASTER\99_UNSORTED_AND_QUARANTINE\DOWNLOADS_INTAKE_REVIEW\COMPLETION_REVIEW_INTAKE` (read-only)
- Repository branch: `review/quarantine-classification-20261207`

## Mission and independence

Phase 2 did not call or replay the Phase 1 classifier. It used a separate
SQLite checkpoint, structured-ID extraction, bounded file signatures,
independent sensitivity/security signals, raw Git-blob comparison, and
independent destination hashing. Unknown files were never executed.

## Before/after scope

| Measure | Phase 1 rows | Phase 2 audit result |
|---|---:|---:|
| Files audited | 5,750 | 5,750 |
| Restricted previous rows | 2,076 | 2,076 individual reviews |
| Security/software previous rows | 2,226 | 2,226 individual reviews |
| Previous official/identifier candidates | 5,191 reported | 4,122 rows represented in corrected index scope |
| Strict primary-document candidates | not separated | 3 |
| Previous unresolved local-review rows | 635 | 635 |
| Previous unresolved official rows | 33 | 33 |
| Previous duplicate/version rows | 3,522 reported | 3,373 audited |
| Phase 2 correction/review proposals | not produced | 3,742 |
| Exact canonical-hash representation recovery candidates | not separated | 187 |
| Official recovery leads requiring source-level review | not separated | 12 |

## Confirmed or high-confidence defects

- Identifier extraction produced structured-ID noise in **3,605** rows. Common words, package URLs and ordinary source-code terms were not independently established as official identifiers.
- Generic sensitivity terms produced **1,719** privacy-review candidates. A word such as `token`, `secret`, `credential` or `password` is not treated as a secret without a value/key/context signal.
- **228** previous security/software exclusions require research-tool or provenance-code review rather than automatic security exclusion.
- **73** rows require document or official-record recovery review under the independent content/signature rules.
- **187** previously unknown/research document rows are exact byte matches to an existing canonical register manifestation. They are classification-review candidates, not automatic proof of official authenticity.
- **12** named identifier/endpoint recovery leads are preserved in `OFFICIAL_RECOVERY_LEADS.csv`; they require source-level and original-versus-derivative review.
- The corrected official index separates primary-document candidates, identifier mentions/derivatives, official context without a structured ID, LFS pointers and no-ID rows. It does not call all 5,191 Phase 1 candidates original documents.

## Integrity findings

- Migrated files independently reviewed: **225**.
- The migrated-file audit must show destination hash and declared-size matches before any retained copy is treated as verified.
- Historical discrepancy rows written: **2,049**; missing/unsafe register rows: **14**.
- Raw Git blob sizes were compared before attributing a working-tree size delta to LFS. Checkout line-ending deltas are not reported as LFS failures.
- No original was overwritten, restored from an unverified source, deleted, or rewritten.

## Privacy and publication boundary

Restricted/security reports use QRI identifiers and redacted path/name fields.
They do not reproduce excerpts, credentials, personal values, message bodies,
or restricted source paths. Any recovery recommendation remains a review gate,
not automatic publication.

## Regression tests

- Result: **PASS**.
- Full test detail is in `CLASSIFICATION_REGRESSION_TEST_RESULTS.json`.

## Limitations

- Bounded static inspection is not OCR, transcription, malware analysis or authenticity verification.
- A strict identifier is evidence of an identifier string, not proof that the file is an original official record.
- Public availability does not remove privacy obligations; uncertain rows remain review-required or local-only.
- No claim of archive completeness is made.
