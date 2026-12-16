# Central document archive

Documents are stored once, with permanent `D` identifiers and a provenance
record. The state folders are intentionally separate:

1. `01_ORIGINALS` — immutable acquired originals.
2. `02_VERIFIED_COPIES` — byte-verified copies with comparison records.
3. `03_OCR` — OCR derivatives; never substitutes for the original.
4. `04_TRANSCRIPTS` — human or machine transcripts with method metadata.
5. `05_METADATA` — extracted metadata and technical descriptions.
6. `06_WORKING_COPIES` — analysis copies, clearly marked.
7. `99_UNCLASSIFIED` — material awaiting classification.

Entity folders reference document IDs rather than storing duplicate PDFs.

## LSIC government-archive Batch O

The Batch O originals are stored under
`01_ORIGINALS/WHOLE_PC/LSIC_GOVERNMENT_ARCHIVE/`; the 458 text sidecars are
stored separately under `03_OCR/WHOLE_PC/LSIC_GOVERNMENT_ARCHIVE/`. The batch
contains 520 source PDFs and preserves the source-relative paths and hashes;
OCR/text derivatives never substitute for those originals. Acquisition indexes,
manifests, and metadata remain under
`13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC/LSIC_GOVERNMENT_ARCHIVE/`.

## Case Study 35 DocHunter integration

The DocHunter discovery derivatives have been placed into the central archive
layers rather than left as a separate quarantine collection:

- `05_METADATA/CASE35_REFERENCE_EXTRACTION/` — 4,660 structured reference
  extraction JSON files.
- `05_METADATA/CASE35_FORENSIC_SIDECARS/` — 1,881 forensic/verification
  sidecars.
- `03_OCR/CASE35_DOCHUNTER/` — 40 OCR text derivatives.

These are derivative research/technical records, not original source
documents and not independently verified findings. The Batch P path/hash
manifests under `13_ACQUISITION_LOGS/PROVENANCE/` preserve the original
relative paths, Git blob IDs, source SHA-256 values, sizes, and new locations.
