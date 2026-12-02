import os, csv
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
# fix exec summary
open(os.path.join(base,r"reports\phase13\PHASE13_EXECUTIVE_SUMMARY.md"),'w',encoding='utf-8').write(r'''# PHASE13_EXECUTIVE_SUMMARY

Date: 2026-11-16
Project: `C:\Users\PlayNexus\investigations\lake-eildon-the-family\`
Phase: 13 - Document Verification & Independent Corroboration

## Completion status: **PARTIALLY_COMPLETED / BLOCKED (not complete)**
Phase 13 cannot be declared complete: requested S017 visual inspection was not performed (no human/vision-capable image inspection in-session; S017 PDFs are image-only and Tesseract OCR binary unavailable), key authoritative records were not retrieved, and no authenticated court/archive/registry/subscription access was available. All work is documented with explicit limitations.

## What was done
- **Workspace audit and integrity:** Reviewed Phase 12/11/10/9 outputs and S017/sources; compared 206-row Phase 11 protected baseline - **206 MATCH, 0 MISMATCH, 0 MISSING** within baseline scope (`data\phase13\PHASE13_INPUT_INTEGRITY.csv`). Inventory and lead registers created (`reports\phase13\PHASE13_INPUT_INTEGRITY.csv`, `data\phase13\PHASE13_UNRESOLVED_LEAD_REGISTER.csv`).
- **S017 handoff aids (copies/derivatives only):** Thumbnails and contact sheets generated for all 57 images and requested groups in `data\phase13\s017_thumbnails\` and `data\phase13\s017_contact_sheets\`; originals unchanged.
- **10 agent streams executed with evidence boundaries:** Agent 01 blocked for visual inspection but produced page/difference/annotation registers and handoff report; Agents 02-04,07-09 partially completed (pathway searches, transcription-based matrices, drafts, recovery/search registers); Agents 05-06 blocked for visual/form/comparison work with transcription arithmetic/registers prepared; Agent 10 completed independent red-team review and corrections.
- **Targeted public searches (2026-11-16):** VR 129 index located but full text unretrieved; Catanzariti [1995] SASC 5298 not authoritatively retrieved/identity-unconfirmed; tertiary Find a Grave lead notes William death 16 May 2001 (matches G36 transcription, not authoritative). No new primary records recovered.
- **External request statuses preserved:** NAA sent; PROV148202 submitted 16 Nov 2026; SDNY draft not posted. No requests duplicated or sent.

## Key evidence status (no upgrade from transcription)
- **S017 G36 chronology anomaly:** "death 16 May 2001 / probate granted 3 Oct 2000" remains **TRANSCRIPTION_ONLY, UNVERIFIED** with alternatives (OCR/clerical/date/person/grant/procedural). No authoritative probate/BDM record retrieved.
- **PoA/UK dispatch trail:** listed/stated only; receipt/analysis/storage/return/location unproven.
- **2019 inventory:** figures/discrepancy **TRANSCRIPTION_ONLY**; $0.00 may reflect OCR, label/layout, classification, or inconsistency - no misconduct inferred.
- **Will/codicil comparison:** all requested comparisons **UNABLE_TO_DETERMINE**.
- **1993 extradition package (~400 pages):** **NOT RECOVERED**; custodian hypotheses/matrix updated.
- **Case law:** [1995] 1 VR 129 and Catanzariti [1995] SASC 5298 full texts **unretrieved**; Creese/Kibby/S009 reviewed at project/secondary level only.

## Critical limitations
No visual scan verification, no signature/handwriting authentication, no primary probate/court/archive retrieval, no authenticated access, no external correspondence sent. A discrepancy is a question, not a verdict.
''')

# agent 01 missing report
a1=os.path.join(base,r"reports\phase13\agents\agent_01")
open(os.path.join(a1,'S017_VISUAL_INSPECTION_REPORT.md'),'w',encoding='utf-8').write(r'''# S017_VISUAL_INSPECTION_REPORT

Date: 2026-11-16
Agent: 01 - S017 Visual Document Examiner
Priority: Critical

## Scope
Requested page groups (S017 scan-derived images): G01; G08-12; G17-21; G26; G32-37; G44-51; G53 (27 images total).

## Method and constraints
- File presence, paths, and prior/project hashes reviewed; derivative viewing aids created on copies only: `data\phase13\s017_thumbnails\` and `data\phase13\s017_contact_sheets\contact_*.jpg`.
- Source PDFs checked (PyMuPDF): **0 pages with embedded text** in all three S017 PDFs (image-only scans).
- Available: Python/Pillow/OpenCV/numpy/PyMuPDF/pdfplumber/pypdf/pytesseract (package). **Unavailable:** Tesseract OCR binary, OCRmyPDF, ExifTool, Poppler/qpdf, Transkribus, and in-session human/vision-capable image inspection.
- **No direct visual/semantic inspection of image content performed.** OCR/text aids exist but are derivatives and cannot substitute for visual verification.

## Per-page inspection status
All requested pages present as files but **not visually inspected**. See `S017_PAGE_VERIFICATION_REGISTER.csv`.

| Group | Pages | Status |
|---|---|---|
| G01 | G01_P1_p01.jpg | NOT_VISUALLY_INSPECTED_IN_SESSION (REQUIRES_HUMAN_EXAMINATION) |
| G08-12 | G08_P1_p08.jpg-G12_P1_p12.jpg | NOT_VISUALLY_INSPECTED_IN_SESSION (REQUIRES_HUMAN_EXAMINATION) |
| G17-21 | G17_P1_p17.jpg-G21_P1_p21.jpg | NOT_VISUALLY_INSPECTED_IN_SESSION (REQUIRES_HUMAN_EXAMINATION) |
| G26 | G26_P2_p01.jpg | NOT_VISUALLY_INSPECTED_IN_SESSION (REQUIRES_HUMAN_EXAMINATION) |
| G32-37 | G32_P2_p07.jpg-G37_P2_p12.jpg | NOT_VISUALLY_INSPECTED_IN_SESSION (REQUIRES_HUMAN_EXAMINATION) |
| G44-51 | G44_P2_p19.jpg-G51_P3_p01.jpg | NOT_VISUALLY_INSPECTED_IN_SESSION (REQUIRES_HUMAN_EXAMINATION) |
| G53 | G53_P3_p03.jpg | NOT_VISUALLY_INSPECTED_IN_SESSION (REQUIRES_HUMAN_EXAMINATION) |

## Examination elements (required but not completed)
Dates, names/spellings, handwritten amendments, signatures/initials, strike-throughs, stamps/seals, page numbering, annexure references, certification wording, document boundaries, apparent duplicate pages, and image-vs-OCR discrepancies: **NOT ASSESSED**. No signatures authenticated; no forgery inferred.

## OCR vs image
`S017_OCR_VS_IMAGE_DIFFERENCES.csv`: all requested pages BLOCKED/NOT_ASSESSED.

## Handoff package
- Contact sheets: `data\phase13\s017_contact_sheets\contact_G01.jpg`, `contact_G08_12.jpg`, `contact_G17_21.jpg`, `contact_G26.jpg`, `contact_G32_37.jpg`, `contact_G44_51.jpg`, `contact_G53.jpg`
- Thumbnails: `data\phase13\s017_thumbnails\*.jpg`
- Checklist: verify required elements per page; compare against Complete_Archive/RAW_OCR text; mark transcription errors vs image content; flag items requiring specialist human examination.

## Agent status
**BLOCKED (visual inspection)** / PARTIALLY_COMPLETED (inventory and handoff aids prepared). No visual findings claimed.
''')

# agent 02 deliverables
a2=os.path.join(base,r"reports\phase13\agents\agent_02")
rows=[['search_id','repository_or_index','query_or_identifier','date_searched','result_summary','authoritative_source_found','access_status','notes'],
['W2-001','State Library Victoria / research guide','Victorian probate/wills access pathways (PROV/Supreme Court/BDM)','2026-11-16','Guide confirms PROV wills/probates 1841-2020+, Supreme Court application index from 1970; BDM separate','Pathway confirmed (guide)','accessible_public','No specific William Eric Hamilton-Byrne probate record retrieved in-session.'],
['W2-002','Public Record Office Victoria (web)','Wills and probates search guidance','2026-11-16','PROV topic page describes search/order/digital access; specific indexed grant record for William not confirmed without interactive catalogue access','Pathway confirmed','accessible_public','Need targeted PROV catalogue search by name/date variants (2000-2002).'],
['W2-003','Supreme Court of Victoria (web)','Probate application index guidance','2026-11-16','Application index covers applications from 1970; search may require RedCrest/form/fees','Pathway confirmed','accessible_public_limited','No interactive search performed; cannot confirm grant 3 Oct 2000.'],
['W2-004','Web search (public)','William Eric Hamilton-Byrne probate Victoria death 2001 2000 grant','2026-11-16','Find a Grave memorial states William Eric "Bill" Byrne Hamilton-Byrne died 16 May 2001 (b. 30 Aug 1922), Emerald Cemetery; no probate/grant document cited','No authoritative probate/grant record','tertiary_crowdsourced_only','Death date matches S017 G36 transcription but source is crowdsourced (LEAD_ONLY).'],
['W2-005','BDM Victoria pathways','Death registration/probate linkage','2026-11-16','BDM records/certificates separate access pathway; not searched/retrieved in-session','No','not_accessed','Requires lawful BDM/probate record access (fees/rules may apply).']]
with open(os.path.join(a2,'WILLIAM_RECORD_SEARCH_REGISTER.csv'),'w',newline='',encoding='utf-8') as f: csv.writer(f).writerows(rows)
open(os.path.join(a2,'WILLIAM_PROBATE_CHRONOLOGY_REPORT.md'),'w',encoding='utf-8').write(r'''# WILLIAM_PROBATE_CHRONOLOGY_REPORT

Date: 2026-11-16
Agent: 02 - William Hamilton-Byrne Probate Chronology
Priority: Critical

## Discrepancy under investigation (S017 G36, transcription-based)
- Stated death: 16 May 2001
- Stated probate grant: 3 October 2000 (to Anne Hamilton-Byrne, per transcription)
- Basis: `PROV_9BF05092_Complete_Archive_Text.txt` L1358-1359 referencing G36. **NOT VISUALLY VERIFIED**.

## Possible explanations (all unresolved)
OCR/transcription error; clerical error in correspondence; incorrect death date; incorrect probate grant date; incorrect person identification/namesake; different estate or grant; resealing or other procedural event; unresolved. No explanation selected without authoritative source.

## Searches conducted (lawful/accessible)
- Reviewed PROV/SLV/Supreme Court of Victoria public guidance (web). No interactive catalogue/index retrieval of matching grant record performed.
- Public web search found a Find a Grave memorial stating William Eric "Bill" Byrne Hamilton-Byrne died 16 May 2001 (Memorial 232137094). **Matches transcribed death date** but is **tertiary/crowdsourced (LEAD_ONLY)**, not authoritative probate/BDM/court evidence; no probate grant confirmation.

## Findings
- **No authoritative source retrieved** confirming death date, probate grant date, grantee, file number, or identity.
- Contradiction remains **UNRESOLVED/UNVERIFIED**.

## Next lawful access route
Targeted PROV wills/probates catalogue and/or Supreme Court Probate Office application/index search for William Eric Hamilton-Byrne variants (2000-2002), and BDM death record pathway (approval/fees may apply). Draft: `WILLIAM_PRIMARY_RECORD_REQUEST_DRAFT.md` (do not send).

## Agent status
PARTIALLY_COMPLETED (pathways and limited public lead documented; primary records not accessed).
''')
open(os.path.join(a2,'WILLIAM_DATE_CONTRADICTION_ANALYSIS.md'),'w',encoding='utf-8').write(r'''# WILLIAM_DATE_CONTRADICTION_ANALYSIS

## Claim pair (transcription-only)
- A: William Eric Hamilton-Byrne died 16 May 2001 (S017 G36 transcription).
- B: Probate of his will granted to Anne Hamilton-Byrne 3 October 2000 (S017 G36 transcription).

## Logical issue
If A and B refer to same person/will/grant event, ordinary chronology is inconsistent (grant before death).

## Confidence
- Claim wording basis: `TRANSCRIPTION_ONLY`.
- External corroboration: death date has tertiary crowdsourced match (Find a Grave) - insufficient; probate grant date uncorroborated.
- Overall: **UNVERIFIED / DISPUTED_PENDING_RECORDS**.

## Alternative explanations
| Explanation | Plausibility | Evidence for/against | Status |
|---|---|---|---|
| OCR/transcription year error | plausible | No image check performed | untested |
| Clerical error in letter | plausible | Letter not visually verified | untested |
| Incorrect death date stated | possible | Tertiary memorial matches 16 May 2001 (weak) | unverified |
| Incorrect grant date stated | possible | No corroborating grant record | unverified |
| Different estate/grant/procedural event | possible | No probate file details retrieved | untested |
| Namesake/wrong person | possible | Identity not independently confirmed | untested |

## Required to resolve
Authoritative primary records (probate grant/index/file and death registration or equivalent) plus visual verification of G36.
''')
open(os.path.join(a2,'WILLIAM_PRIMARY_RECORD_REQUEST_DRAFT.md'),'w',encoding='utf-8').write(r'''# WILLIAM_PRIMARY_RECORD_REQUEST_DRAFT (DRAFT ONLY - DO NOT SEND)

Date: 2026-11-16
Status: DRAFT ONLY. Requires human + trusted-adult review and explicit approval before any submission. No correspondence sent.

## Purpose
Request/locate authoritative records to resolve S017 G36 transcription stating William Eric Hamilton-Byrne died 16 May 2001 and probate of his will was granted to Anne Hamilton-Byrne on 3 October 2000.

## Records sought
1. Victorian probate/grant file and index entry for William Eric Hamilton-Byrne (variants: William Eric Hamilton-Byrne, William Hamilton-Byrne, William Eric Byrne/Hamilton Byrne; years 1999-2003, especially 2000-2001).
2. Death registration/corroborating official record (BDM Victoria or equivalent lawful access).
3. Any reseal/amendment/related grant explaining a 3 Oct 2000 grant if death was 2001 (or vice versa).

## Identifying data (verify before use)
- Name as stated in S017: William Eric Hamilton-Byrne
- Dates stated (unverified): death 16 May 2001; probate granted 3 Oct 2000 to Anne Hamilton-Byrne
- Context: 2012 correspondence in PROV VPRS 28/P16 unit 434 (S017, 9BF05092-FB6C-11EC-82E6-BB1C24F89678)

## Custodian pathways
PROV wills/probates catalogue/ordering; Supreme Court of Victoria Probate Office application/index/search; BDM Victoria.

## Constraints
No fraud/misconduct assertion. No contact with private individuals/family. Confirm fees/access; do not submit paid requests without approval.
''')
print('fixed')
