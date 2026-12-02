import csv, os
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
a10=os.path.join(base,r"reports\phase13\agents\agent_10")

unsupported=[['id','source_report_or_claim','issue','evidence_status','required_correction','severity'],
['UR-001','Any claim of S017 scan visual content (dates, signatures, stamps, handwriting, exact wording from image)','No in-session human/vision inspection performed; PDFs image-only; Tesseract binary unavailable','NOT_VERIFIED_VISUALLY','Label all such items TRANSCRIPTION_ONLY or NOT_VISUALLY_VERIFIED; do not assert as seen','critical'],
['UR-002','William probate grant 3 Oct 2000 / death 16 May 2001 chronology as fact','Based on G36 transcription only; no authoritative probate/BDM record retrieved','TRANSCRIPTION_ONLY/UNVERIFIED','Present as reported discrepancy with alternative explanations; require primary records','critical'],
['UR-003','PoA terms, execution, use, validity, or custody status','Only listed in transcription (item c); no document recovered/inspected','LEAD_ONLY','State listing only; do not infer content/use/misuse','high'],
['UR-004','2012 UK dispatch implies receipt, analysis, storage, return, or current location','Correspondence states dispatch/intended forwarding for some items; no proof records located','UNVERIFIED','Use separated status matrix (listed/dispatched vs received etc.); no upgrade without evidence','high'],
['UR-005','Inventory TOTAL GROSS VALUE $0.00 proves understatement or concealment','Transcription-only; form label/layout/accounting semantics not visually confirmed','TRANSCRIPTION_ONLY','List OCR/layout/classification/inconsistency explanations; no misconduct allegation','high'],
['UR-006','R v Catanzariti [1995] SASC 5298 proposition resolves/caused 1993-94 AU outcome','Full text not retrieved; case identity and relevance not verified against authoritative text','LEAD_ONLY/UNVERIFIED','Mark as unverified citation-chase lead; do not infer prosecution reasons','high'],
['UR-007','[1995] 1 VR 129 holdings/counts/grounds','Full text not retrieved','UNRETRIEVED','Do not state holdings; record citation and access barrier','high'],
['UR-008','Find a Grave memorial as confirmation of death/probate facts','Crowdsourced tertiary source; matches death date only','LEAD_ONLY','Use only as non-authoritative lead; require BDM/probate records','medium'],
['UR-009','Electronic/public docket absence proves 400-page package never filed or was destroyed','Absence not proof of physical absence/destruction','UNVERIFIED_NEGATIVE','State "not observed/recovered" only','medium']]
with open(os.path.join(a10,'UNSUPPORTED_CLAIM_REGISTER.csv'),'w',newline='',encoding='utf-8') as f: csv.writer(f).writerows(unsupported)

conf=[['claim_or_item','phase12_or_prior_status','phase13_assessment','confidence_category','basis','alternative_explanations','next_verification'],
['S017 G36 lists PoA/will/codicil dispatch and William dates (wording as transcribed)','partially_verified_text_only','Transcription/text-aid only; image not inspected','TRANSCRIPTION_ONLY','Complete Archive/Research notes; no visual check','OCR error, clerical error in source, transcription alignment error','Visual inspection of G36 and authoritative external records'],
['William died 16 May 2001 (as stated)','lead/anomaly','Date stated in transcription; tertiary memorial match only','TRANSCRIPTION_ONLY','S017 text aid + Find a Grave (weak)','Wrong date, wrong person, OCR error','BDM death record/probate file visual and registry verification'],
['Probate granted 3 Oct 2000 (as stated)','lead/anomaly','No corroborating record found','UNVERIFIED','S017 text aid only','Wrong date, different grant/procedural event, OCR error','PROV/Supreme Court probate index/file'],
['Inventory personal estate $259,319.35; liabilities $42,709.34; TOTAL GROSS VALUE $0.00','transcription anomaly','Values and discrepancy unconfirmed on image','TRANSCRIPTION_ONLY','Text aids','OCR/layout/label/accounting classification/inconsistency','Visual inspection of G44-G51'],
['400-page package presented 9 July 1993','reported (S009)','Description remains reported; package unrecovered','SUPPORTED_SECONDARY','S009 secondary capture of opinion','Presentation vs filing/custody differences; description incomplete','SDNY/NARA/AGD/NAA primary recovery'],
['Will/codicil duplicates identical or different','unverified','Not compared visually or by verified text','UNVERIFIED','File grouping only','Identical copies, certification variants, textual/execution differences, scan artifacts','Side-by-side visual/text comparison']]
with open(os.path.join(a10,'EVIDENCE_CONFIDENCE_REASSESSMENT.csv'),'w',newline='',encoding='utf-8') as f: csv.writer(f).writerows(conf)

open(os.path.join(a10,'CORRECTIONS_REQUIRED.md'),'w',encoding='utf-8').write('# CORRECTIONS_REQUIRED (Phase 13)

1. **All S017 image-content claims:** must be labeled `NOT_VISUALLY_VERIFIED_IN_SESSION` / `TRANSCRIPTION_ONLY` until qualified visual inspection occurs. No statement that a page was "inspected" except file-presence/hash/handoff preparation.
2. **William chronology:** do not present 3 Oct 2000 grant or 16 May 2001 death as confirmed facts; keep unresolved with alternatives.
3. **UK dispatch trail:** never conflate listed/dispatched with received/analyzed/stored/returned/located.
4. **Inventory:** do not treat $0.00 total gross value as proven understatement; preserve form-semantics/OCR alternatives.
5. **Catanzariti/VR 129:** no holdings or causal inferences without authoritative full texts; confirm Catanzariti case identity.
6. **400-page package:** "not recovered/observed" only; no inference of destruction/non-existence.
7. **Crowdsourced sources (e.g. Find a Grave):** lead-only, not primary corroboration.
8. **Phase 13 completion status:** must be marked PARTIALLY_COMPLETED/BLOCKED where visual inspection, primary retrieval, or authenticated access did not occur.

All above corrections reflected in Phase 13 reports/registers.
')

open(os.path.join(a10,'PHASE13_INDEPENDENT_RED_TEAM_REPORT.md'),'w',encoding='utf-8').write('# PHASE13_INDEPENDENT_RED_TEAM_REPORT

Date: 2026-11-16
Agent: 10 — Independent Red-Team Reviewer
Priority: Critical

## Scope
Independent challenge of Phase 12/13 assumptions, transcription reliance, anomaly interpretations, package-recovery work, and evidence labeling.

## Tests and findings

| Test | Assessment |
|---|---|
| Could OCR errors explain anomalies? | **Yes, plausible** for G36 dates/names/items, G37 fire/ID statement, G45–G46 values/labels, and clause/wording comparisons. S017 PDFs are image-only (no embedded text); Tesseract binary unavailable, so no new OCR cross-check produced. |
| Dates misattributed? | **Possible.** William 2000/2001 dates and DOB conflict (30 vs 31 Dec 1921) remain transcription/secondary-based; no visual or primary confirmation. |
| Duplicate pages actually different documents? | **Unknown.** Will/codicil sets not visually compared; hash differences do not prove substantive content differences. |
| Probate chronology alternative explanations? | **Yes.** OCR/transcription/clerical error, wrong date/person, different grant/estate, resealing/procedural event all plausible; no authoritative resolution. |
| Inventory figure a form-layout issue? | **Yes, plausible.** $0.00 gross-value line may reflect label semantics, form layout, classification, or OCR/transcription issue; visual confirmation absent. |
| Dispatch confused with receipt? | **Risk present and corrected.** Agent 04/Phase 13 matrices separate statuses; receipt/analysis/storage/return/location remain unproven. |
| 1993 package search duplicating previous work? | **Partially constrained.** Phase 13 documented custodian hypotheses/identifiers and preserved request statuses without resending; no new authenticated searches completed (access barriers). Not a substantive new recovery. |
| Reports overstating evidence? | **Mitigated in Phase 13 drafts.** All visual findings marked not performed; anomalies labeled unresolved leads. Unsupported-claim register created. |
| Person incorrectly linked to another event? | **Risk flagged.** 1993 AU solicitor affidavit vs 2012 UK solicitor correspondence must not be conflated; Catanzariti (1995 SASC 5298) identity/relevance unverified and must not be mixed with 2021 matter. |
| Drift into speculation? | **Controlled.** No fraud/forgery/abuse/concealment/conspiracy inferred. |

## Required posture
A discrepancy is a question, not a verdict. OCR/transcription is not the original. Dispatch listing is not receipt. Missing/unrecovered is not destruction. Reported court materials are not recovered exhibits.

## Agent status
COMPLETED (independent review and correction register produced within available evidence).
')
print('a10 ok')
