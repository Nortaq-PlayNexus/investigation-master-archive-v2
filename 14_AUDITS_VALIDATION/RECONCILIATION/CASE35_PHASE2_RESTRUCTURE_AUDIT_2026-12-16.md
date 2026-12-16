# Case Study 35 Phase 2 — canonical restructuring audit

**Audit date:** 16 December 2026  
**Scope:** the ten remaining tracked Phase 2 Targeted Recovery files in the unclassified D-drive discovery capture.

## Result

<badge color="success">10 records routed to canonical domains</badge>

All ten existing Git blob objects were reused unchanged and moved into the appropriate numbered archive domains. The Batch S manifest records source inventory IDs, former paths, new canonical destinations, Git blob IDs, recorded inventory SHA-256 values, and byte counts. The original source files were not rewritten.

## Canonical routing

| Material | Records | Destination |
|---|---:|---|
| Target registry | 1 (60 target rows) | `01_MASTER_INDEX/REGISTERS/CASE35_PHASE2_TARGET_REGISTRY_20261202.csv` |
| Mocked validation and positive/negative controls | 3 | `14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_PHASE2/CONTROLS/` |
| Integrity report | 1 | `14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_PHASE2/` |
| Phase 2 artifact hash manifest | 1 | `13_ACQUISITION_LOGS/PROVENANCE/CASE35_PHASE2/` |
| Classification exceptions | 1 (19 exceptions) | `14_AUDITS_VALIDATION/RECONCILIATION/CASE35_PHASE2/` |
| Documentary dependency graph and relationship conflicts | 2 (15 conflicts) | `12_EVIDENCE_CROSS_REFERENCES/CASE35_PHASE2/` |
| Top 25 research actions | 1 | `11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_PHASE2_TARGETED_RECOVERY/` |
| **Total** | **10 files** | |

## What Phase 2 actually did

The Phase 2 integrity report states that the work was a mocked validation and planning exercise only:

- zero document fetches;
- no network document acquisition;
- no pilot execution;
- no deletion;
- no mass acquisition;
- no database modification;
- resume, deletion, and mass-acquisition authorizations remain false.

The mocked v7 validation reports all assertions passing, but it also records **zero independently verified institutional positive controls**. The 8-control result is therefore a classifier/control-path test, not proof that the classifier has been validated against a live set of independent institutional records.

## Material audit findings preserved

- The target registry contains 60 targets across FACT, STRONGLY SUPPORTED, REPORTED, INVESTIGATIVE LEAD, UNRESOLVED, DISPROVEN, and HYPOTHESIS classifications.
- The 19-row classification-exception register contains 7 HIGH and 12 MEDIUM issues. It flags a Mayday Hills / Dr Howard Whitaker source misattributed as a Newhaven positive, placeholder `example.edu` and `gov.uk` controls incorrectly represented as independent documentary controls, OCR over-promotion, secondary-source over-promotion, and a schema error where `identity_status` copies `full_text_status`.
- The 15-row relationship-conflict register contains 1 CRITICAL, 12 HIGH, and 2 MEDIUM conflicts. These include 85 versus 86 Normanby Road, Wondong/Wodonga/Newhaven property-chain sequence, Kew versus Phillip Island institution identity, Kai Lama/Uptop event details, Mayday Hills Howard Whitaker versus Newhaven Lance Howard Whitaker, Storey/Story spelling, commencement/Gazette chronology, and exact archival item-path scope.
- The dependency graph is explicitly a planning product. It records no network request, document fetch, archive request, database write, or pilot execution.
- The 25 ranked research actions prioritize original PROV records, title/property evidence, staffing/management records, court records, and unresolved legal/government files.
- The integrity report records 75 missing sidecars as unavailable/quarantined; they were not reconstructed or reacquired.

## Interpretation boundary

The Phase 2 control suite's `all_pass=true` means the expected outputs matched the mocked control cases. It does not override the exception register, create independent institutional positive controls, establish any unacquired archival record's contents, or resolve person/property/institution identities. Keep all 19 exceptions and 15 conflicts open until their stated evidence tests are met.

## Hash limitation

Batch S preserves the current Git blob IDs exactly. The recorded inventory SHA-256 values have not been independently rehashed against all ten raw blobs. See the wider [Batch P raw-blob SHA-256 spot-check](CASE35_BATCH_P_RAW_BLOB_SHA256_SPOTCHECK_2026-12-16.md).
