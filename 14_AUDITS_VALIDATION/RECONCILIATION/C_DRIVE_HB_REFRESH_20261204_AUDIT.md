# C-drive Hamilton-Byrne refresh — residual capture relocation audit

**Audit date:** 16 December 2026  
**Original batch:** `BATCH_N_C_DRIVE_CULTED_HAMILTON_BYRNE_LEADS_REFRESH_20261204`  
**Supplement:** `13_ACQUISITION_LOGS/PROVENANCE/BATCH_N_C_DRIVE_CULTED_HAMILTON_BYRNE_REFRESH_20261204_SUPPLEMENT_RELOCATION.csv`

## Scope and result

The original Batch N inventory contains **18 files**. Its original migration manifest records all 18 as copied and SHA-256 verified. Twelve already had canonical destinations in the document archive or administration layer. Six remained in the unclassified capture path; those six have now been reviewed and relocated into the appropriate existing archive domains.

All six relocations reuse the exact original Git blob objects. The supplement records source inventory IDs, original source paths, former Batch N destinations, new canonical destinations, source/destination SHA-256 values, Git blob IDs, and byte counts.

## Six residual files now integrated

| Source record | Classification | New canonical destination |
|---|---|---|
| `WPC-N-CULTED-CASE35-0009` — EFTA00129247.json | Third-party six-page transcription derivative | `11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_EFTA_HAMILTON_BYRNE/04_TRANSCRIPTS/REFRESH_20261204/` |
| `WPC-N-CULTED-CASE35-0010` — EFTA00129253.json | Third-party six-page transcription derivative | Same refresh-transcript folder |
| `WPC-N-CULTED-CASE35-0005` — 404 HTML | Negative retrieval capture | `13_ACQUISITION_LOGS/WEB_CAPTURE_FAILURES/CASE35_HAMILTON_BYRNE_REFRESH_20261204/` |
| `WPC-N-CULTED-CASE35-0011` — endpoint response | HTTP 403 / Cloudflare challenge capture | Same acquisition-failure folder |
| `WPC-N-CULTED-CASE35-0014` — endpoint response | HTTP 403 / Cloudflare challenge capture | Same acquisition-failure folder |
| `WPC-N-CULTED-CASE35-0015` — Whitepages response | Cloudflare challenge capture | Same acquisition-failure folder |

The other 12 Batch N records remain at their existing canonical destinations: eight substantive web-capture files, three EFTA PDF source copies, and the acquisition SHA-256 manifest.

## Handling notes

- The two EFTA JSONs are third-party transcription derivatives. They are not the original DOJ PDFs and are distinct from the existing PDF text-extraction JSON variants.
- The transcribed communication contains allegations and identifying details. Those statements remain unverified submission content, not established facts or independent corroboration.
- The 404 and 403/challenge pages are negative retrieval records. They do not provide the requested article or API response and must not be indexed as substantive source content.
- The original Batch N inventory and migration manifest remain unchanged as the record of the initial additive copy. This supplement records the subsequent relocation from those prior destinations.

## Verification limits

This relocation is verified by unchanged Git blob IDs and matching source/destination SHA-256 values recorded in the original Batch N inventory/manifest. It does not authenticate the underlying submission, validate transcription accuracy, or establish the truth of any allegation.
