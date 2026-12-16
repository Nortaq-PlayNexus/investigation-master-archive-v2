# Four-repository reconciliation — 2026-12-16

## Purpose and preservation rule

This audit compares the four supplied repository locations, with `investigation-master-archive-v2` treated as the destination/master repository. It is an additive reconciliation record. No existing file was modified or deleted. No branch was merged into `main`.

## Repositories and roles

- `Nortaq-PlayNexus/Index-1-file-only` — index-only repository; its root `MASTER_INVESTIGATION_INDEX.md` is preserved separately in `01_MASTER_INDEX/MASTER_INVESTIGATION_INDEX.md`.
- `Nortaq-PlayNexus/Index-1-file-only/blob/main/MASTER_INVESTIGATION_INDEX.md` — same index file, not a fifth source.
- `Nortaq-PlayNexus/investigation-master-archive` — earlier source archive.
- `Nortaq-PlayNexus/investigation-master-archive-v2` — destination repository.

## Snapshot observations

At the time of the audit:
- Earlier archive recursive Git tree: 4,134 file/blob entries.
- Destination v2 recursive Git tree: 15,528 file/blob entries.
- Exact Git blob SHA matches: 4,097 of the 4,134 earlier-archive blobs.
- Earlier-archive blobs without an exact SHA match anywhere in the v2 tree: 37.

These are Git blob comparisons, not a semantic guarantee that every item is missing. Reorganization, line-ending changes, regenerated content, Git LFS pointer hydration, and generated artefacts can all change blob identity. Conversely, matching a blob does not prove that its source provenance or context is correctly indexed.

## Reconciliation outcomes

### A. Master index

The index-only repository's root `MASTER_INVESTIGATION_INDEX.md` was not present at the corresponding root/path in v2 at audit time. The index is now copied unchanged to:

`01_MASTER_INDEX/MASTER_INVESTIGATION_INDEX.md`

Source: `Nortaq-PlayNexus/Index-1-file-only/main/MASTER_INVESTIGATION_INDEX.md`.

This is a preservation copy, not a claim that every index reference has been independently verified against every v2 file. The index includes late research sections through §13.91 and §14.87 dated 16 December 2026. Its local-path references remain local-path references; this copy does not imply that those local files were uploaded.

### B. Newhaven institutional dossier

The earlier archive's `newhaven_hospital.md` contains a 5 December 2026 Gazette addendum absent from the shorter v2 legacy copy. The additional content records:
- official Gazette observations for Newhaven Hospital at 86 Normanby Road, Kew, under licence 290012060 (12 April 1985);
- Newhaven Private Hospital at the same printed address under agreement 004340 (12 September 1986);
- bounded non-findings from specified 1987–1989 health-services-permit pages;
- an incomplete 1990–1992 Gazette review that did not produce a primary closure/cancellation record; and
- explicit limits: no proof of ownership, operator, title, parcel identity, licence continuity, treatment, inspection, closure, conversion or successor use.

The complete earlier-archive dossier has been preserved as a separate additive file:

`11_RESEARCH_ANALYSIS/RESEARCH_NOTES/NEWHAVEN/newhaven_hospital_dossier_reconciled_2026-12-16.md`

It is intentionally not written over the legacy copy. The cited source note `S068_victoria_gazette_1985_1989_newhaven_register_review.md` was not found in the earlier archive's recursive tree during this check; it may exist locally or elsewhere, but its underlying page images/OCR/hashes have not been independently copied by this reconciliation.

### C. Other unmatched blobs

The 37 exact-SHA misses require classification rather than blind copying:
- Several same-named CSV/register counterparts exist in v2 with different byte lengths/SHA. A line-oriented comparison of the following sampled pairs found no old-only or new-only lines: `claim_source_crossref.csv`, `master_claim_source_crossref.csv`, `master_evidence_register.csv`, and `EXTRADITION_DOCUMENT_TIMELINE.csv`. This does not replace structured CSV parsing and row-key comparison.
- Several other same-name files differ slightly in byte length and still need content/row-level comparison, including `CASE_TEXT_RECOVERY_REGISTER.csv`, `MISSING_DOCUMENT_REGISTER.csv`, `DOCUMENT_RECOVERY_REGISTER.csv`, `EXTRADITION_EXHIBIT_RECOVERY_REGISTER.csv`, `PUBLIC_MATERIALS_RECOVERY_ADDENDUM_20261128.md`, `SOURCE_PROVENANCE_REGISTER.csv`, `PHASE1_ARTIFACT_MANIFEST.csv`, and `PHASE1_SCOPE_REGISTER.csv`.
- Some unmatched PDF/audio/image entries in the older repository are Git LFS pointer-sized blobs. The pointer itself is not the binary payload; LFS object availability was not established in this audit. Do not treat these as confirmed lost originals.
- The `EXT-082_The_Family__Episode_14.ogg` LFS pointer has a same-named v2 legacy file with a much larger size (40,702,231 bytes), consistent with a hydrated payload; verify its media integrity before treating it as a validated source.
- Thirteen unmatched `.pyc` files appear to be generated Python bytecode, not primary research records. They are not copied as source evidence.

## Safety and integrity constraints

- No existing v2 file was overwritten.
- No files were deleted.
- No original source or LFS binary was claimed to be recovered unless its payload was actually verified.
- No evidence claim was promoted by this administrative reconciliation.
- The Newhaven Gazette statements remain bounded to the official pages described above; the closure/conversion question remains unresolved.
- The branch is an isolated review branch. Nothing has been merged into `main`.

## Remaining work before declaring full parity

1. Parse and compare every unmatched text/CSV file structurally, using stable row keys where available.
2. Resolve every LFS pointer against the actual LFS object store and verify downloaded payload hashes.
3. Reconcile every index entry/reference against destination paths; identify local-only paths and missing referenced source assets.
4. Confirm that source notes and evidence assets behind the Newhaven Gazette addendum are present, with hashes and provenance.
5. Run the repository's own validators and review the branch diff before any merge decision.

## Audit limitation

This is a high-value first reconciliation pass, not a certification that all four repositories are byte-for-byte or semantically identical. The exact-SHA totals are reproducible snapshot observations; unresolved candidates are explicitly left open rather than guessed into the archive.
