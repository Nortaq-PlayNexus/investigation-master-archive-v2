# NXIVM/EFTA transcript derivatives

The API `text_content` and `text_doj` layers are preserved under
`99_QUARANTINE/SENSITIVE_LOCAL_ONLY/NXIVM_EFTA/ocr/`, with API-text transcript
derivatives under `transcripts/`. A separate
`handwriting_transcriptions.transcriptions` database was also queried.

Seven reader-contributed human-transcription records were found: six covering
EFTA00129247 pages and one covering EFTA01660880 page 1. Their raw text and
query responses remain local-only. The tracked
`01_MASTER_INDEX/REGISTERS/COLLECTIONS/NXIVM_EFTA/NXIVM_EFTA_TRANSCRIPTION_REGISTER.csv` preserves
record-level provenance without publishing the text.

The v6 release of
`rhowardstone/Epstein-research-data` was queried as an external derivative
cross-check. Its six `EFTA00129247` rows exactly match the preserved local
query response; no separate `EFTA00129253` handwriting or media-transcript
rows were returned. The release and comparison record is
`13_ACQUISITION_LOGS/PROVENANCE/RHOWARDSTONE_EPSTEIN_RESEARCH_DATA_V6_EFTA_CROSSCHECK.md`.

These transcriptions are derivatives of acquired page images, not original
source testimony and not independent corroboration. Machine OCR, API search
results, and reader-contributed transcription are kept as separate layers.
