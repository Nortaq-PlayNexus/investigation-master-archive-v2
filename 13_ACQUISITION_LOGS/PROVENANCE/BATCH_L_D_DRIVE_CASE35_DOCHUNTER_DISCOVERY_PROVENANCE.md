# D-drive Case Study 35 DocHunter discovery provenance

- **Batch:** `BATCH_L_D_DRIVE_CASE35_DOCHUNTER_DISCOVERY`
- **Source root reviewed:** `D:/INVESTIGATION_MASTER/CASE35_DOCHUNTER_DISCOVERY`
- **Scoped inventory:** `WHOLE_PC_D_DRIVE_CASE35_DOCHUNTER_DISCOVERY_INVENTORY.csv`
- **Inventory rows:** **7,622**
- **Selected for additive copy:** **7,591** files, totaling **339,330,196** bytes
- **Excluded from copy:** **27** runtime databases, caches, backups, or bytecode files
- **Deferred:** **4** project tool/script files
- **Hashing:** selected and deferred files were SHA-256 hashed before migration; excluded runtime files were recorded without hashing
- **Source handling:** D-drive files were read and hashed only; no source file was modified, moved, renamed, or deleted

## Scope decision

The scoped Case Study 35 discovery workspace contains relevant source
documents, public-source captures, lead records, reports, registers,
acquisition controls, audit outputs, transcripts, OCR/text derivatives, and
page renders. These materials are preserved because they may support the
investigation or identify leads, even when the originating discovery run was
paused or a lead remains unverified.

The selected material is copied into the archive by layer:

- source PDFs and public-source captures remain under the original-source
  archive layer;
- registers, manifests, queues, and structured lead records remain under the
  register/index layer;
- reports, analyses, transcripts, controls, and audits remain in their
  corresponding derived or audit layers;
- raw extraction, API-response, OCR, metadata, render, and image derivatives
  remain in local quarantine/unclassified storage and are not promoted to
  canonical proof.

Runtime databases, SQLite WAL/SHM files, bytecode, backups, and project
scripts are not copied. Their source paths and disposition remain in the
scoped inventory.

## Integrity and evidentiary limits

- Exact-hash duplicates remain separate provenance records; no source records
  are collapsed.
- Discovery status, relevance labels, extracted text, and research reports are
  preserved as observations or leads, not as verified findings.
- No person, claim, relationship, event, or legal conclusion is upgraded by
  this migration.
- The D-drive source remains the authoritative source location for this batch;
  the repository copy is additive and hash-reconciled.
