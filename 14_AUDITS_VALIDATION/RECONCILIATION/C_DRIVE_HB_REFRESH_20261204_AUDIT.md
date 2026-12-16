# C-drive Hamilton-Byrne refresh — reconciliation audit

**Source capture:** `CULTED_HAMILTON_BYRNE_REFRESH_20261204`  
**Audit date:** 16 December 2026  
**Working branch:** `upgrade/integrated-archive-2026-12-16`

## Result

All six files in the C-drive refresh capture were individually inspected and assigned a destination in the existing numbered archive. Their existing Git blob objects were reused unchanged; each destination therefore retains the exact source Git blob ID and byte content. The source files were removed from the unclassified capture path as part of this tree relocation. The append-only manifest records both paths and the unchanged blob IDs.

| File | Disposition | Destination |
|---|---|---|
| `EFTA00129247.json` | Third-party six-page transcription derivative | `11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_EFTA_HAMILTON_BYRNE/04_TRANSCRIPTS/REFRESH_20261204/` |
| `EFTA00129253.json` | Third-party six-page transcription derivative | Same refresh-transcript folder |
| `hw_129247.json` | Cloudflare challenge capture, not returned JSON | `13_ACQUISITION_LOGS/WEB_CAPTURE_FAILURES/CASE35_HAMILTON_BYRNE_REFRESH_20261204/` |
| `tr_129247.json` | Cloudflare challenge capture, not returned JSON | Same acquisition-failure folder |
| `wp2.html` | Cloudflare challenge capture, not requested page content | Same acquisition-failure folder |
| `29809-cult-of-the-child-stealers.html` | HTTP 404 response, not requested article | Same acquisition-failure folder |

## Interpretation and handling

- The two EFTA JSON files are transcription derivatives from a third-party site. They are not original DOJ PDFs and are not interchangeable with the existing PDF text-extraction JSON files.
- Their transcription text contains allegations and identifying details from a submitted communication. Those statements remain unverified submission content, not established facts or independent corroboration.
- The three Cloudflare pages document failed retrieval attempts. They must not be indexed or cited as the underlying transcripts or profile pages.
- The 404 HTML is a failed retrieval result, not the article named in its filename.
- No content was silently overwritten. The source/destination blob IDs are recorded in the migration manifest.

## Verification limitation

This audit verifies preservation by identical Git blob IDs and byte counts. It does not validate the transcription accuracy, authenticate the underlying submission, or establish the truth of any allegation. The external source URLs and access dates should be retained in acquisition metadata if available; the captured HTML challenge pages alone do not prove the content of the blocked pages.
