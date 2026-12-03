# BATCH_L D-drive Case Study 35 DocHunter discovery sensitivity and disposition review

- **Review scope:** all 7,622 files under `D:/INVESTIGATION_MASTER/CASE35_DOCHUNTER_DISCOVERY`
- **Source handling:** the D-drive workspace was read and hashed only; no source file was modified, moved, renamed, or deleted
- **Disposition:** relevant investigation material and leads are preserved, including paused-run records and unverified leads
- **Runtime handling:** databases, caches, backups, bytecode, and project scripts are excluded from the repository copy

## Decision

This is a scoped preservation of an investigation workspace, not a claim
validation or a publication release. The workspace includes Case Study 35
discovery outputs, documentary leads, source captures, registers, audit
records, and derivatives. Paused discovery status does not by itself disqualify
relevant material from archival preservation.

Raw derivatives remain in quarantine/unclassified storage. They may contain
personal information, allegations, identifying details, OCR errors, search
results, or unverified interpretations. They must not be treated as
authenticated evidence merely because they are copied into the repository.

| Disposition | Files | Bytes | Handling |
|---|---:|---:|---|
| Relevant source, lead, report, register, control, audit, and derivative material | 7,591 | 339,330,196 | additive copy with destination SHA-256 verification |
| Runtime databases, caches, backups, and bytecode | 27 | 2,635,950,025 | excluded; source paths retained in inventory |
| Project tools/scripts | 4 | 329,193 | deferred; source paths and hashes retained |
| **Total scoped workspace** | **7,622** | **2,975,609,414** | **source inventory recorded** |

## Handling gates

- Direct source PDFs and public-source captures are preserved separately from
  reports and raw derivatives.
- Reports, registers, and discovery records are retained as leads and
  provenance, not as substantive findings.
- Raw OCR, extracted text, API responses, metadata, page images, and renders
  are local-only quarantine material.
- Runtime state and caches are not copied or used as canonical evidence.
- Exact-hash duplicates remain separate source records to preserve provenance.
