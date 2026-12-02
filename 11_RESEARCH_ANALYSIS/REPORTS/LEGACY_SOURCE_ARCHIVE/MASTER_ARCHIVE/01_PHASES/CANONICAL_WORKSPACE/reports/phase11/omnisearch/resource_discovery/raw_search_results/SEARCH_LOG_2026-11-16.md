# Resource Discovery Search Log
**Stream:** RESOURCE DISCOVERY AND ALTERNATIVE EVIDENCE RECOVERY  
**Date:** 2026-11-16  
**Environment:** Public web search/fetch tools only; no subscription DB, no PACER/NARA/onsite access. Local tool check performed.

## Local tool checks (actual)
| Check | Command/method | Result |
|---|---|---|
| CLI tools | `Get-Command tesseract, ocrmypdf, exiftool, pdfinfo, pdftotext, qpdf, python, pip` | Found: python, pip. Not found: tesseract, ocrmypdf, exiftool, pdfinfo, pdftotext, qpdf |
| Python/packages | `python --version`; `pip show pypdf pdfplumber ocrmypdf pytesseract pillow` | Python 3.12.10; pypdf 7.1.0; pillow 11.3.0; others not found |

## Web searches conducted (actual)
| # | Query (exact) | Purpose | Outcome summary | Classification |
|---|---|---|---|---|
| 1 | `State Library of Victoria historical newspapers database 1993-1999 access Trove microfilm eResources` | Stream 1,3 | Identified SLV newspaper guides, microfilm/eResources pathways, access policy | SEARCH RESULT (verified resources) |
| 2 | `National Library of Australia Trove newspapers research collections date coverage full-text search page images` | Stream 2 | Confirmed Trove digitised newspapers mostly 1803-1955; NLA eResources pathways | SEARCH RESULT |
| 3 | `Victorian Parliamentary Hansard 1993-1995 search Parliament of Victoria Papers` | Stream 4 | Confirmed Hansard browse/search and coverage statements | SEARCH RESULT |
| 4 | `Victoria Government Gazette historical archive search 1993-1999 access` | Stream 5 | Confirmed SLV Gazette archive 1836-1997 with browsable 1993 issues/indexes | SEARCH RESULT |
| 5 | `US National Archives RG 21 RG 60 RG 118 RG 59 RG 84 extradition records case files description` | Stream 6 | Confirmed relevant RG scopes/descriptions; no case-specific record | SEARCH RESULT |
| 6 | `US Marshals Service historical records extradition prisoner transport archives NARA` | Stream 7 | Confirmed USMS/NARA research guidance; limited public record discovery | SEARCH RESULT |
| 7 | `ABC Archives Research Centre access collections broadcasts 1993 Hamilton-Byrne` | Stream 8 | Confirmed ABC archives/access pathways; no specific item found | SEARCH RESULT |
| 8 | `National Film and Sound Archive Australia collection search The Family Hamilton-Byrne broadcast access` | Stream 9,10 | Confirmed NFSA catalogue/access model | SEARCH RESULT |
| 9 | `Westlaw AU FirstPoint Australia case law citator access subscription features` | Stream 11 | Confirmed subscription products/capabilities; **not searched** | RESOURCE VERIFIED (no access) |
| 10 | `AustLII Jade WorldLII legal databases coverage search citation features free access` | Stream 12 | Confirmed free/legal platforms and search features | SEARCH RESULT |
| 11 | `Internet Archive Wayback Machine Archive-It Common Crawl search archived web pages tools API` | Stream 14,15,16 | Confirmed web archive tools/APIs and CDX/index pathways | SEARCH RESULT |
| 12 | `NewsBank Gale ProQuest historical newspapers Australia access State Library Victoria National Library` | Stream 3 | Confirmed subscription database families and library access routes; **not searched** | RESOURCE VERIFIED (no access) |

## Not conducted (access/constraint)
- Direct searches inside NewsBank/Gale/ProQuest/Westlaw/FirstPoint, SLV/NLA licensed eResources, PACER, NARA catalogue advanced record pulls, court registries, onsite microfilm/archives, ABC/NFSA internal archives.
- No external uploads/HTR service use; no correspondence sent.

## Artifacts produced
- `EXPANDED_RESOURCE_REGISTER.csv`, `NEW_SOURCE_FAMILIES.md`, `NEW_ARCHIVAL_PATHWAYS.md`, `1993_1995_NEWSPAPER_SEARCH_PLAN.md`, `BROADCAST_ARCHIVE_SEARCH.md`, `US_RECORD_GROUP_INVESTIGATION.md`, `AUSTRALIAN_PARLIAMENTARY_SEARCH.md`, `LEGAL_LIBRARY_AND_CASE_CITATION_PLAN.md`, `DIGITAL_RECOVERY_TOOLKIT.md`, `ALTERNATIVE_EVIDENCE_RECOVERY_REGISTER.csv`
