# Master index

This is the controlled index layer. It contains schemas and mechanical source/document registers built after migration review. Register rows reference canonical IDs and source/document IDs; they do not duplicate source files.

The current `sources.csv` and `documents.csv` pass is limited to provenance, paths, hashes, and migration status. Entity, claim, relationship, event, evidence-item, and case registers remain gated for substantive review.

## Current register state

The all-batch mechanical pass currently contains 14,482 coverage/source rows, 13,947 hash-reconciled document and crosswalk rows, and 28,429 append-only allocation rows. Batch O contributes 1,062 source-workspace rows, 1,048 complete document/crosswalk rows, and 14 explicitly deferred inventory rows; the Lake Eildon missing-file acquisition contributes 37 additional hash-reconciled rows.

`DOMAIN_NAVIGATION_SUMMARY.csv` and the subdirectory navigation CSVs are provisional routing aids generated from the same reconciled coverage.

- `REGISTERS` — approved CSV/JSONL registers.
- `SCHEMAS` — field definitions and controlled values.
- `INDEXES` — generated navigation indexes and reconciliation summaries.

## Integrated archive upgrade

The active consolidation baseline and batch execution map are maintained at [the integrated archive upgrade plan](../14_AUDITS_VALIDATION/ARCHITECTURE/INTEGRATED_ARCHIVE_UPGRADE_PLAN.md). This plan reconciles existing source captures into the numbered archive domains; it does not establish a parallel archive or treat path-based routing as evidentiary classification.

## Case and investigation navigation

The canonical case navigation layer is [06_CASES_EVENTS](../06_CASES_EVENTS/README.md). Start with:

- [Case Study 35 — DocHunter discovery and records recovery](../06_CASES_EVENTS/CASES/CASE35_DOCHUNTER/README.md)
- [Hamilton-Byrne / The Family — investigation stream](../06_CASES_EVENTS/CASES/HAMILTON_BYRNE_THE_FAMILY/README.md)

## Case Study 35 integration maps

The DocHunter extraction, forensic sidecars, OCR, validation reports, and EFTA/Hamilton-Byrne research collection are integrated into the canonical archive domains. File-level path/hash maps are recorded as the five `BATCH_P_CASE35_*_RESTRUCTURE.csv` manifests in `13_ACQUISITION_LOGS/PROVENANCE/`.

The five Batch P manifests contain 7,094 distinct source inventory IDs and equal source/destination Git blob IDs. However, a raw-byte SHA-256 spot-check found four mismatches between current Git blobs and recorded hashes; full content-hash verification remains open. See the [Batch P restructuring audit](../14_AUDITS_VALIDATION/RECONCILIATION/CASE35_BATCH_P_RESTRUCTURE_AUDIT_2026-12-16.md) and [raw-blob spot-check](../14_AUDITS_VALIDATION/RECONCILIATION/CASE35_BATCH_P_RAW_BLOB_SHA256_SPOTCHECK_2026-12-16.md).

The integrated EFTA research collection is reachable from [CASE35_EFTA_HAMILTON_BYRNE](../11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_EFTA_HAMILTON_BYRNE/README.md). The audit does not validate OCR accuracy, claims, identity resolution, or the authenticity/endorsement of candidate DOJ submissions.
