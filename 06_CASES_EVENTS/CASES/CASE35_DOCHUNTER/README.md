# Case Study 35 — DocHunter discovery and records recovery

**Collection status:** integrated navigation hub; source-level and claim-level review remains ongoing.

This case workspace brings together the DocHunter discovery capture, government-record recovery work, source extraction, forensic metadata, OCR derivatives, and the EFTA / Hamilton-Byrne research stream. The folders below are the canonical working destinations identified by the existing restructuring manifests.

## Main collections

- **EFTA / Hamilton-Byrne research:** [CASE35_EFTA_HAMILTON_BYRNE](../../../11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_EFTA_HAMILTON_BYRNE/README.md) — candidate EFTA source metadata, transcripts, page comparisons, registers, and author/source-provenance research.
- **Forensic sidecars:** [CASE35_FORENSIC_SIDECARS](../../../07_DOCUMENT_ARCHIVE/05_METADATA/CASE35_FORENSIC_SIDECARS/) — metadata and verification sidecars linked to document hashes.
- **Reference extraction:** [CASE35_REFERENCE_EXTRACTION](../../../07_DOCUMENT_ARCHIVE/05_METADATA/CASE35_REFERENCE_EXTRACTION/) — extracted bibliographies, document identifiers, exhibit references, references, and footnotes. These are discovery aids, not proof that a cited source supports a claim.
- **OCR derivatives:** [CASE35_DOCHUNTER OCR](../../../07_DOCUMENT_ARCHIVE/03_OCR/CASE35_DOCHUNTER/) — machine-readable text that must be checked against the original page.
- **Validation reports:** [CASE35_DOCHUNTER validation](../../../14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_DOCHUNTER/) — batch and readiness validation outputs.
- **Acquisition and restructuring history:** [Batch L inventory and migration manifest](../../../13_ACQUISITION_LOGS/PROVENANCE/) — original source inventory and append-only relocation maps.

## EFTA / DOJ submission research

- [EFTA / Hamilton-Byrne research workspace](../../../11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_EFTA_HAMILTON_BYRNE/README.md) — checkpoint transcriptions, submission comparison, source logs, and C005 author-provenance analysis are consolidated here. The DOJ library is a repository of submitted materials, not DOJ endorsement; duplicates are not independent corroboration, and cross-case hypotheses remain unverified until independently supported.

## Phase 2 targeted recovery

- [Phase 2 targeted recovery](../../../11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_PHASE2_TARGETED_RECOVERY/README.md) — 60-target registry, 19 classification exceptions, 15 relationship conflicts, 25 ranked research actions, and a mock-only classifier validation. No live document fetches or acquisition were performed; the mock `all_pass` result is not live validation.

## Phase 3 and Phase 4 recovery

- [Phase 3 live recovery](../../../11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_PHASE3_LIVE_RECOVERY/README.md) — public-source capture, OCR, metadata, and verification. A content-authentication audit found 19 HTTP 202 / 2,424-byte records incorrectly labelled authenticated; see the linked correction register before relying on those records.
- [Phase 4 unresolved-record recovery](../../../11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_PHASE4_UNRESOLVED_RECORD_RECOVERY/README.md) — catalogue routes, public-interface captures, acquisition ledger, lawful enquiries, and unavailable-record follow-up.

## Phase 3 and Phase 4 recovery

- [Phase 3 live recovery](../../../11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_PHASE3_LIVE_RECOVERY/README.md) — 157 tracked files are now in canonical domains. Its 42 verification records include 19 HTTP 202 / 2,424-byte responses incorrectly labelled authenticated; three sampled bodies are confirmed WAF/JavaScript challenges, and 16 remain suspected pending review. Two successful-response files are LFS pointers whose objects are not hydrated.
- [Phase 4 unresolved-record recovery](../../../11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_PHASE4_UNRESOLVED_RECORD_RECOVERY/README.md) — 33 records are integrated into canonical document, acquisition, evidence, research, and validation domains.

## Related investigation streams

- [Hamilton-Byrne / The Family](../HAMILTON_BYRNE_THE_FAMILY/README.md) is a related research stream, not an assertion that every Case Study 35 source concerns the same event or establishes a connection.
- NXIVM source material is maintained as a distinct subject stream. Shared names or references are leads for source checking, not proof of association or coordination.

## Evidentiary rules

1. Preserve the original source, source ID, hash, acquisition path, and version history.
2. Keep source documents separate from OCR, extracted metadata, summaries, and analysis.
3. Distinguish candidate, verified, contradicted, and unresolved items.
4. DOJ library inclusion is not DOJ endorsement or independent authentication.
5. Duplicate submissions are not independent corroboration.
6. Do not turn an extracted name, reference, or filename into a resolved identity, relationship, or factual claim without source review.

## Migration audit

The five Batch P restructuring manifests cover 7,094 distinct source inventory IDs. The manifests record matching source/destination Git blob IDs, but an independent raw-byte SHA-256 spot-check found four mismatches against the recorded hashes. Full content-hash verification remains open. See [the Batch P audit](../../../14_AUDITS_VALIDATION/RECONCILIATION/CASE35_BATCH_P_RESTRUCTURE_AUDIT_2026-12-16.md) and [raw-blob spot-check](../../../14_AUDITS_VALIDATION/RECONCILIATION/CASE35_BATCH_P_RAW_BLOB_SHA256_SPOTCHECK_2026-12-16.md).
