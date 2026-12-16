# Checkpoint-006 validation report

## Checks

- [PASS] Required output registers 01–21 exist.
- [PASS] Saffin field analysis and exact page-comparison metrics exist.
- [PASS] Attachment register identifies `EFTA00264395` as NEIS page 1 only and `EFTA00264396` as separate Angel Investment Network material.
- [PASS] Duplicate register no longer treats `EFTA00264396` as a NEIS continuation.
- [PASS] Existing person IDs `P001–P010` remain unchanged; checkpoint-006 additions use new IDs.
- [PASS] Eight Australian working PDFs are represented in the master CSV and SQLite document table.
- [PASS] SQLite rows were inserted without replacing prior rows.
- [PASS] Prior checkpoint files and pre-QC backups remain present.
- [PASS] DOJ 403/age-verification limitation and no-bypass rule remain documented.

## Residual warnings

- Authentication of DOJ originals remains blocked.
- Email attachments, MIME metadata and several underlying government/project records remain missing.
- Negative Hamilton-Byrne/Newhaven/Kew finding is limited to the reviewed corpus and search method.

**Overall:** PASS WITH DOCUMENTED LIMITATIONS
