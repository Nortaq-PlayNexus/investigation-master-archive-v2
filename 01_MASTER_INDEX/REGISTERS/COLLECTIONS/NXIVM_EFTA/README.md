# NXIVM/EFTA collection registers

This directory contains subject-specific registers for the NXIVM/EFTA evidence
collection. These are collection indexes, not global master registers.

- `NXIVM_EFTA_SOURCE_REGISTER.csv` — collection source/provenance rows.
- `NXIVM_EFTA_DOCUMENT_REGISTER.csv` — collection document records.
- `NXIVM_EFTA_PAGE_REGISTER.csv` — page and Bates mapping.
- `NXIVM_EFTA_RELATION_REGISTER.csv` — thread and related-record references.
- `NXIVM_EFTA_ATTACHMENT_REGISTER.csv` — attachment-line references and limits.
- `NXIVM_EFTA_TRANSCRIPTION_REGISTER.csv` — derivative transcription provenance.
- `NXIVM_EFTA_PAGE_COMPARISON.csv` — controlled page-comparison results.

Global source/document identity remains governed by
`../../sources.csv`, `../../documents.csv`, and
`../../identifier_allocation_register.csv` in the parent register directory.
No collection-specific schema, ID namespace, or priority supersedes global
archive policy. Existing S/D identifiers and row contents are preserved.
