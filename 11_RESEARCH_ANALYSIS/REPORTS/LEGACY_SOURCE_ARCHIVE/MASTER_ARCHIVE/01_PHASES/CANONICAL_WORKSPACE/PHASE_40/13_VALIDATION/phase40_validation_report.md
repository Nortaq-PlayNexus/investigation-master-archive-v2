# PHASE 40 VALIDATION REPORT

Status: complete within the supplied-record and free-public evidence scope.
Paid title and restricted corporate records remain approval-gated.

## Required checks

- All 16 required Phase 40 directories are present.
- The unchanged bundle is present under `14_RAW_DOCUMENTS` and has 828 pages.
- The Phase 40 source register contains `P40-S000` through `P40-S040`.
- Every source-register local path exists and every recorded source hash
  matches its derived file or preserved bundle.
- Every Phase 40 CSV parses with consistent field counts and no duplicate first
  column identifiers.
- Every Phase 40 claim source ID resolves to the Phase 40 source register or is
  explicitly marked as an inherited `P39-` source.
- The preserved bundle SHA-256 is
  `A7420AF8F27BB4568751472BFE617B52D80C1C82A903BB8734D39D77E7327CFC`.
- `SHA256SUMS.txt` covers every Phase 40 file except itself.
- No paid title product, account, application or private record was obtained.
- No conclusion treats a financial disclosure, property report, spatial result
  or secondary listing as title evidence.

## Results

- The validation script reported `13` Phase 40 CSV files, `41` source rows,
  `175` register rows and `0` errors.
- The source register hash check passed for the preserved bundle and all 40
  page-bounded extracts.
- The source bundle page-count check passed at 828 pages.
- `SHA256SUMS.txt` contains 64 non-manifest entries and the manifest check
  passed with zero missing, extra or mismatched entries.

## Residual limitations

- LFAC ACNC pages P40-S007, LFAC 2023-24 pages P40-S008 and LFAC 2018-19
  pages P40-S004 require image review before numerical extraction.
- Current owners, encumbrances, transfer instruments, purchasers, settlement
  records, fund-level allocations and title continuity remain unresolved.
- Phase 39 public captures remain inherited evidence and do not become title
  evidence through this validation.
