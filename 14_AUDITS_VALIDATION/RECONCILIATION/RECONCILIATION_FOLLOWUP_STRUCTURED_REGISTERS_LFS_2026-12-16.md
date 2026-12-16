# Reconciliation follow-up — structured registers and LFS candidates — 2026-12-16

## Scope

Read-only follow-up against the live `main` trees of:
- `Nortaq-PlayNexus/investigation-master-archive`
- `Nortaq-PlayNexus/investigation-master-archive-v2`

No source files were modified, deleted, or copied during this pass. The work was performed to resolve false positives caused by selecting the wrong same-named file from v2's many preserved snapshots.

## Live tree count

The current recursive v2 `main` tree contains 14,220 blob entries. This differs from the 15,528 count in the earlier 16 December audit note. Treat the earlier count as a prior snapshot, not the current tree count. The earlier archive currently contains 4,134 blob entries; 37 do not have an exact Git blob SHA match in the current v2 tree.

## Structured register comparisons

The following 14 earlier-archive files have same-content or row-equivalent counterparts in v2 when matched to the canonical/appropriate destination path rather than an arbitrary same-basename snapshot:

- `data/claim_source_crossref.csv` — 34 data rows; no old-only, v2-only, or changed rows.
- `data/master_claim_source_crossref.csv` — 25 data rows; no old-only, v2-only, or changed rows.
- `data/master_evidence_register.csv` — 58 data rows; no old-only, v2-only, or changed rows.
- `reports/phase13/agents/agent_08/CASE_TEXT_RECOVERY_REGISTER.csv` — 5 rows; exact row match.
- `reports/phase15/MISSING_DOCUMENT_REGISTER.csv` — 12 rows; exact row match.
- `reports/phase18/DOCUMENT_RECOVERY_REGISTER.csv` — 10 rows; exact row match.
- `reports/phase18/EXTRADITION_DOCUMENT_TIMELINE.csv` — 18 rows; exact row match.
- `reports/phase18/EXTRADITION_EXHIBIT_RECOVERY_REGISTER.csv` — 7 rows; exact row match.
- `reports/phase18/SOURCE_PROVENANCE_REGISTER.csv` — identical after CRLF/LF newline normalization.
- `reports/phase18/PUBLIC_MATERIALS_RECOVERY_ADDENDUM_20261128.md` — identical after CRLF/LF newline normalization.
- `PHASE1_ARTIFACT_MANIFEST.csv` — 7 rows; exact row match.
- `PHASE1_SCOPE_REGISTER.csv` — 203 rows; exact row match.
- `03_REGISTERS/CLAIM_SOURCE_CROSSREF.csv` — its earlier-archive blob is the same content as the earlier archive's master cross-reference register; v2 retains corresponding register copies.
- `03_REGISTERS/LEGACY_EVIDENCE_REGISTER.csv` — its earlier-archive blob is the same content as the earlier archive's master evidence register; v2 retains corresponding register copies.

### Important correction to the preliminary comparison

An initial same-basename lookup selected an older phase-9 snapshot for `master_evidence_register.csv` (46 rows) and a different legacy register for `claim_source_crossref.csv` (25 rows). Those were not the correct canonical counterparts. The canonical-workspace v2 copies contain 58 and 34 rows respectively and compare row-for-row with the earlier archive. The preliminary 12-row evidence-register gap and cross-reference row differences are therefore false positives, not established losses.

## Git LFS candidates

Nine of the 37 exact-SHA misses are small Git LFS pointer blobs in the earlier archive:
- P40-S036 VicPlan property report;
- HB-PR-001, HB-PR-002, and HB-PR-003 Trove PDF attachments;
- S035 Trove page thumbnail;
- EXT-080 and EXT-081 Fibercraft case-summary PDFs;
- EXT-082 The Family Episode 14 audio;
- EXT-084 uTorrent installer.

The current v2 tree contains a same-named `EXT-082_The_Family__Episode_14.ogg` payload at 40,702,231 bytes (the GitHub tree reports this size; the fetch returned binary content rather than an LFS pointer). This is consistent with a hydrated copy, but the payload SHA-256 has not been independently verified against the old LFS pointer OID.

The other eight pointer candidates did not have same-named entries in the current v2 tree lookup. This is not yet proof that their LFS objects are unavailable: the v2 LFS object store and any renamed/reorganized equivalents have not been exhaustively checked. Do not describe these eight as confirmed lost originals until the LFS object store is checked.

## Index reference check

The preserved master index (`01_MASTER_INDEX/MASTER_INVESTIGATION_INDEX.md`) was checked for literal occurrences of the nine LFS candidate filenames and the Newhaven Gazette source-note filename `S068_victoria_gazette_1985_1989_newhaven_register_review.md`. None of those exact filenames occurs in the index text. This is a narrow literal-name check only; it does not establish that no indirect source IDs, URLs, or differently named references exist.

## Remaining classification

The 37 exact-SHA misses now break down as:
- 14 text/CSV/document blobs with corresponding v2 content that is row-equivalent or newline-normalized equivalent;
- 1 Newhaven dossier, separately preserved as an additive reconciled file on this branch;
- 9 LFS pointer blobs, of which one has a same-named v2 hydrated payload whose checksum remains unverified and eight have no same-named v2 tree entry;
- 13 generated `.pyc` bytecode files, not treated as primary research evidence.

These classifications explain all 37 SHA mismatches at the file-category level. They do not certify the availability of the eight unresolved LFS payloads or the integrity of the EXT-082 hydrated media.

## Recommended next verification

1. Inspect the v2 LFS object store or a complete local LFS cache for the eight unresolved pointer OIDs.
2. Verify EXT-082's payload SHA-256 against its earlier LFS pointer OID and inspect media readability/duration.
3. Confirm whether the Newhaven Gazette source note and underlying page images/OCR/hashes exist in a local evidence workspace or another repository.
4. Run the repository validators on this audit branch before any merge review.

No merge or pull request was created.