# Master architecture bias audit and scoped reorganisation

**Date:** 2026-12-03  
**Baseline:** `90752eaf94a27919e9cdad411d2737dfc71dd105`  
**Change branch:** `reorg/nxivm-collection-registers`

## Executive finding

The repository is an investigation-wide archive, not an NXIVM/EFTA archive.
Its top-level structure and global source/document schemas are investigation-wide.
The specific architectural defect confirmed at the audited baseline was that
seven NXIVM/EFTA collection registers sat directly beside the three global
registers in `01_MASTER_INDEX/REGISTERS/`. This placement made a subject-specific
collection appear to be part of the global register layer.

The collection already had scoped folders for originals, OCR, transcripts,
metadata, research, cross-references, acquisition logs, duplicate analysis,
hash manifests, reconciliation and validation. Those materials were not
flattened into the master index.

## Actual architecture at baseline

- `00_ADMINISTRATION`: governance, controls, policies and tools.
- `01_MASTER_INDEX`: global schemas, indexes and canonical file-level registers.
- `02_PEOPLE` through `06_CASES_EVENTS`: entity and case/event domains.
- `07_DOCUMENT_ARCHIVE`: originals and derived evidence layers.
- `08_LEGAL_RECORDS` and `09_GOVERNMENT_RECORDS`: record domains.
- `10_MEDIA_ARCHIVE`: media.
- `11_RESEARCH_ANALYSIS`: reports, chronologies and unresolved research.
- `12_EVIDENCE_CROSS_REFERENCES`: evidence and document cross-references.
- `13_ACQUISITION_LOGS`: acquisition and provenance.
- `14_AUDITS_VALIDATION`: hashes, duplicate analysis and validation.
- `15_EXPORTS_REPORTS`: reviewed outputs.
- `99_QUARANTINE`: restricted/unclassified holding area.

## Confirmed NXIVM/EFTA overrepresentation

The following seven files were incorrectly located at the root of the global
register directory:

1. `NXIVM_EFTA_ATTACHMENT_REGISTER.csv`
2. `NXIVM_EFTA_DOCUMENT_REGISTER.csv`
3. `NXIVM_EFTA_PAGE_COMPARISON.csv`
4. `NXIVM_EFTA_PAGE_REGISTER.csv`
5. `NXIVM_EFTA_RELATION_REGISTER.csv`
6. `NXIVM_EFTA_SOURCE_REGISTER.csv`
7. `NXIVM_EFTA_TRANSCRIPTION_REGISTER.csv`

The collection was introduced by commit
`6c3ac32400738779a34104a4b3f91accc00ef51a` and expanded by
`b9c97877891d3554a6ef2cf9bda2b25ddd9f77f3`. The latest migration commit
`90752eaf94a27919e9cdad411d2737dfc71dd105` did not introduce these files.

## Schema and identifier contamination

The reviewed global architecture and canonical register policy define generic
source/document provenance, permanent S/D identifiers, and separately gated
entity/claim/relationship/event/evidence/case identifiers. The reviewed
`SOURCES_SCHEMA.md`, `DOCUMENTS_SCHEMA.md`, and canonical policy did not show
NXIVM-specific fields in the global schema. No evidence from this audit
establishes that the global S/D identifier namespace was replaced or made
NXIVM-specific.

The collection-specific registers contain EFTA/page/thread fields and existing
S/D references. Those are appropriate inside a scoped collection register set.

## Damage and omissions

No source PDFs, OCR, transcript, metadata, hash manifest, or global canonical
register contents are changed by this reorganisation. The seven CSV files are
moved as Git blobs without editing their bytes. Existing S/D identifiers,
Bates mappings, provenance, classifications and row contents remain intact.

This is a path/hierarchy correction. It does not validate the underlying
allegations, add entity relationships, or imply that other subject collections
have been fully inventoried.

## Minimal correction

Move the seven collection-specific CSV registers from
`01_MASTER_INDEX/REGISTERS/` to
`01_MASTER_INDEX/REGISTERS/COLLECTIONS/NXIVM_EFTA/`.
Update the collection validator and documented path references. Keep only
`sources.csv`, `documents.csv`, and
`identifier_allocation_register.csv` as root-level global registers.

No S/D IDs are renumbered. No source/document rows are reallocated. No
original evidence is moved.

## Preservation and validation

The seven CSV files retain their original Git blob SHAs in the proposed tree.
The reorganisation updates only path references in the validator, register
README, collection cross-reference README, root README and prior validation
report. The collection originals remain at
`07_DOCUMENT_ARCHIVE/01_ORIGINALS/NXIVM_EFTA/`.

The local Python validator must be run after checkout of this branch. This
GitHub-only edit cannot execute the repository's Python test suite or inspect
ignored local-only derivatives. The PR therefore remains unmerged until local
validation confirms the collection validator passes and the global register
validation remains unchanged.

## Staged remediation

1. Review this path-only change and confirm the seven moved CSV blob SHAs are
   unchanged.
2. Check out this branch locally and run
   `python 00_ADMINISTRATION/TOOLS/validate_nxivm_collection.py`.
3. Run the canonical source/document register validator and compare outputs
   against baseline; no global register changes are expected.
4. Search the full local repository for old path references and update any
   missed references before merge.
5. Review the complete diff, confirm no source PDFs or permanent IDs changed,
   then merge only after validation.

## Intended hierarchy going forward

The archive's global governance, schemas, identifiers and canonical registers
serve every research stream. Hamilton-Byrne, The Family, Newhaven, historical
institutional abuse, Royal Commission, Victorian government/court records,
Epstein DOJ/EFTA and NXIVM remain distinct research streams that can cross-link
through global IDs without taking ownership of global folders or schemas.
