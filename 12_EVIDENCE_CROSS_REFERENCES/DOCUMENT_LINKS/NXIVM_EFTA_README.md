# NXIVM/EFTA cross-references

- `NXIVM_EFTA_PAGE_BATES_MAP.csv` maps each PDF page to the Bates/page identifier visible in the acquired record.
- `01_MASTER_INDEX/REGISTERS/COLLECTIONS/NXIVM_EFTA/NXIVM_EFTA_RELATION_REGISTER.csv` preserves API thread and near-duplicate references.
- `01_MASTER_INDEX/REGISTERS/COLLECTIONS/NXIVM_EFTA/NXIVM_EFTA_ATTACHMENT_REGISTER.csv` records the four explicit `NXIVM_documents.pdf` filename occurrences. Because DS-series parent-to-attachment metadata is unavailable, the attachment is not assigned a separate document ID and is not represented as independently verified bytes.
- `01_MASTER_INDEX/REGISTERS/COLLECTIONS/NXIVM_EFTA/NXIVM_EFTA_PAGE_COMPARISON.csv` and `NXIVM_EFTA_PAGE_COMPARISON_DETAIL.csv` preserve the controlled page-level comparison of the mailed-letter image group and the two retrieved API-related records.
- `01_MASTER_INDEX/REGISTERS/COLLECTIONS/NXIVM_EFTA/NXIVM_EFTA_TRANSCRIPTION_REGISTER.csv` records reader-contributed human-transcription provenance without publishing raw transcription text.
- `14_AUDITS_VALIDATION/RECONCILIATION/NXIVM_EFTA_FOLLOWUP_SEARCH_COVERAGE.json` and `.md` preserve the targeted independent-source search counts and retained result locations.
- Raw page text and API bodies are restricted to `99_QUARANTINE/SENSITIVE_LOCAL_ONLY/NXIVM_EFTA/`.
