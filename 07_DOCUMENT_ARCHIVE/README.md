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

