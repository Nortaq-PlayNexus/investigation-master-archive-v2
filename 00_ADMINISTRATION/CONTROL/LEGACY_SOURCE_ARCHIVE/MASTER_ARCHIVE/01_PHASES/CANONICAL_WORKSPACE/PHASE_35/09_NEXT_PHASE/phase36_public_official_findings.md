# Phase 36 Public Official Findings

Read-only public-source pass completed 2026-11-17. Earlier phase files were not changed.

## Scope and controls

- Sources were limited to the local archive and public official pages or attachments.
- No FOI request, private contact, payment, login, restricted-system bypass, or broad private-person search was used.
- Catalogue metadata, official testimony, reported material, and underlying records remain separate evidence classes.
- A zero-result or failed route is recorded as a route outcome, not proof that a record does not exist.

## Official Parliament material

- Inquiry page: https://www.parliament.vic.gov.au/cofg
- Reports page: https://www.parliament.vic.gov.au/cofg-reports
- Hearings page: https://www.parliament.vic.gov.au/get-involved/inquiries/cofg/hearings/
- Submissions page: https://www.parliament.vic.gov.au/get-involved/inquiries/cofg/submissions/
- Volume 1, *Crossing the line*: https://www.parliament.vic.gov.au/4a215d/contentassets/37d619bc50134998af1f6a9e25a22afa/lalsic-60-03-volume-1-crossing-the-line---coercion-and-harm-in-high-control-groups.pdf
- Volume 2, *In their words*: https://www.parliament.vic.gov.au/4a215d/contentassets/8458b0ad53864c209a79b6536f9c3ee0/lalsic-60-03-volume-2-in-their-words---coercion-and-harm-in-high-control-groups.pdf
- Lex de Man and Ben Shenton transcript: https://www.parliament.vic.gov.au/4a4602/contentassets/68de10c40b454f14b7ed14544af65524/2025_10_20_final-transcript_l-de-man_b-shenton.pdf
- Victoria Police written response: https://www.parliament.vic.gov.au/48e31d/contentassets/713a003387f2423381c55e6b791ccdf1/25.11.20_victoria-police-response--written-questions.pdf

The old guessed paths `/cofg/hearings` and `/cofg/submissions` returned 404. The published `/get-involved/inquiries/cofg/.../` paths work.

The final report text was searched for the exact terms `Operation Forest`, `Hamilton-Byrne`, `Lake Eildon`, `Kai Lama`, `Santiniketan`, and `Peter Kibby`. No exact matches were found in either report volume. This is a text-search route result only.

Volume 1 does cite the official hearing and Victoria Police response:

- Printed p. 124: criminal-justice capacity discussion; cites de Man public hearing p. 40 and Victoria Police response pp. 2-3.
- Printed pp. 131-132: under-recognition and training discussion; quotes Ben Shenton p. 48, Lex de Man p. 48, and cites Victoria Police response p. 5.
- Printed p. 190: quotes de Man's testimony about a child and the group.
- Printed p. 358: lists the 20 October 2025 de Man/Shenton public hearing.

The submissions page states that published submissions may be redacted for minors, third parties, adverse reflections, or information that could compromise investigations. Confidential submissions may not be published.

## Official testimony, page anchors

The official transcript is testimony, not the underlying police or court file.

- Printed p. 40: de Man said he wrote a report in mid-1989 recommending a taskforce; Victoria Police established it in December 1989; it was initially given 12 weeks; he remained on it for about four and a half years; Anne and William were brought back from America; they faced one perjury charge and each received a $5,000 fine.
- Printed p. 43: de Man said the investigation was not fully thorough, described pressure to close it, and said the taskforce ended after the County Court guilty pleas. He described Peter Kibby as arrested and charged with perjury and said he cooperated. He also said there were over 40,000 pages of documents and tapes, that original briefs were filed at the state archives, and that other material was discarded before Victoria Police later collected and filed the material.
- Printed p. 48: de Man said Victoria Police had no cult-specific training and discussed the Eildon/Taylor Bay Road property and historical child-service response.
- Printed p. 49: de Man said there was no mandatory reporting when the group was active and discussed the legal difficulty of defining coercion.

These anchors strengthen the existing testimony rows but do not supply a case number, indictment, judgment, archive series/item, evidence inventory, or contemporaneous raid record.

## PROV results

- API endpoint: https://api.prov.vic.gov.au/search/query
- Query builder: https://prov.vic.gov.au/prov-collection-api
- Exact item located: `VPRS 18582/C5/178`, PID `ACA29A0F-1127-11F1-8856-01FFF508396A`, `S CI 1994 04660`, dated 1994-08-16. It is an open physical Supreme Court of Victoria civil case file in the Commercial and Common Civil Law Case Records series, North Melbourne, with no access restriction in metadata.
- Direct item page: https://prov.vic.gov.au/archive/ACA29A0F-1127-11F1-8856-01FFF508396A
- `text:"Operation Forest"` returned three unrelated forestry records: `VPRS 11563/P0001/33869`, `VPRS 11563/P0001/25602`, and `VPRS 11563/P0001/9385`.
- `text:"Operation Forest" AND text:"Hamilton"`, `text:"Kai Lama"`, and `text:"Santiniketan Park Association"` returned zero results.
- Targeted `VPRS 30` searches for 1993-1994 plus `perjury` or `conspiracy` returned zero results.
- The exact civil catalogue item is not a recovered file and is not evidence of a criminal disposition or relation to `[1995] 1 VR 129`.

## Victoria Police and NAA routes

- Public Victoria Police FOI page: https://www.police.vic.gov.au/freedom-information
- Victorian Government FOI portal linked by Victoria Police: https://www.justice.vic.gov.au/freedom-of-information-online-portal
- The public Victoria Police response says cult activity is not a discrete category, is not centrally identifiable in Victoria Police data, and is investigated by specific criminal conduct rather than group status. The PDF is marked `OFFICIAL: Sensitive` but is publicly published by Parliament; it is not an Operation Forest file.
- NAA RecordSearch: https://recordsearch.naa.gov.au/ returned HTTP 403 for the public root and search routes. No NAA control symbol was located and no bypass was attempted.
- NAA access guidance: https://www.naa.gov.au/access-records-under-archives-act. It states that most Commonwealth records enter open access after 20 years, subject to court-record and exemption rules; personal and security information may be withheld. Access itself is not charged, but copying charges can apply.

## Bounded chronology

- 1987-08-14: reported combined police raid and child removal at Kai Lama/Lake Eildon in the documentary press kit; first-person and official-hearing material support a broader 1987 intervention context, but no primary raid record, warrant, removal order, custody list, child count, or legal basis was located.
- Mid-1989: official testimony says de Man wrote a taskforce recommendation after earlier child-related concerns.
- December 1989: official testimony says Victoria Police established the taskforce. The exact Operation Forest commencement date of 1989-12-11 remains a press-kit date, not a recovered taskforce order.
- 1993-1994: official testimony reports arrest/return, one perjury charge, guilty pleas, and $5,000 fines; the underlying charge sheet, case number, judgment, and sentence record remain missing.
- End of investigation: official testimony reports over 40,000 pages and tapes and a state-archives filing account. This conflicts with the 35,000-page secondary claim and remains an unverified archive-custody lead.
- 2025-10-20: official public hearing.
- 2026-07-29: final Parliament report tabled.

## Remaining gaps

- No Operation Forest series/item number, archive box, evidence inventory, closure report, or verified 35,000/40,000-page inventory.
- No contemporaneous 1987 police, child-services, custody, warrant, or removal record.
- No certified Australian criminal court record or NAA identifier.
- No request or contact route was initiated because the Phase 36 rules prohibit those actions.

## ACNC public charity register and AIS data

ACNC extension completed 2026-11-18. Earlier-phase files were not changed.

The ACNC public dynamics API supplied complete current charity profiles and individual Annual Information Statement (AIS) records. The entity endpoints are:

- LFAC: https://www.acnc.gov.au/api/dynamics/entity/453a88a1-38af-e811-a960-000d3ad24282
- Tibet Cultural Centre: https://www.acnc.gov.au/api/dynamics/entity/3c99ca9b-38af-e811-a961-000d3ad24182

The public responsible-person payload currently lists the following people. This is an ACNC public-register list, not a complete ASIC director history:

- LFAC: Geoffrey Dawes (Secretary, duplicated in the payload), David Munroe (Treasurer), and Timothy Mackay (President).
- Tibet Cultural Centre: Karma Singey (Director), Jigmey Passang (Public Officer), Sonam Norbu Dagpo (Board Member), Robin Rosalind (Board Member), Sonam Choedon (Board Member), and Sandy Duncan (Board Member).

The current LFAC profile reports `LastReported` 2025-12-29, `CharitySize` Small, and a latest submitted 2025 AIS. That AIS covers 2024-07-01 to 2025-06-30 and reports revenue AUD 4,059, expenses AUD 72,473, assets AUD 1,144,001, liabilities AUD 0, and net assets AUD 1,144,001. It records 0 employees, 2 volunteers, accrual accounting, and no related-party transactions. The 2025 financial report is marked `Not required - small`.

The direct public AIS CSV records verify the earlier LFAC figures without changing the earlier-phase file: 2022 reports revenue AUD 593,707, expenses AUD 43,392, assets AUD 1,299,525 and liabilities AUD 0; 2023 reports revenue AUD 602,251, expenses AUD 68,160, assets AUD 1,239,909 and liabilities AUD 0; and 2024 reports revenue AUD 0, expenses AUD 27,494, assets AUD 1,212,415 and liabilities AUD 0. The visible API totals are therefore not a contradiction with AIS 2024; they are the later 2025 AIS period.

The current Tibet Cultural Centre profile reports `LastReported` 2026-08-06, `CharitySize` Medium, and a latest submitted 2025 AIS. That AIS covers 2025-04-01 to 2026-03-31 and reports revenue AUD 844,048, expenses AUD 11,381, assets AUD 2,099,604, liabilities AUD 95,000, and net assets AUD 2,004,604. It records 0 employees, 3 volunteers, no related-party transactions, and a general-purpose financial statement with simplified disclosure. The profile marks the report as consolidated with more than one entity.

The Tibet AIS 2024 record covers 2024-04-01 to 2025-03-31 and reports revenue AUD 7,591, expenses AUD 12,890, assets AUD 1,266,937 and liabilities AUD 0. Its free-text assets description says the charity had savings of AUD 66,937 and owned a block of land worth AUD 1,100,000. The description is a self-reported AIS statement, not title evidence. The preceding AIS 2023 record reports assets AUD 1,272,236, liabilities AUD 95,000 and a similar self-reported land value of AUD 1,100,000.

The older Tibet AIS 2022 and 2023 CSV rows report total assets but contain zeroes in their component-asset fields. Those source-internal inconsistencies are preserved in `phase36_acnc_financial_reconciliation.csv`; no component value was reconstructed from the total.

The direct AIS CSV resources used were:

- 2022: https://data.gov.au/data/dataset/311c24f3-fc09-42e7-8362-f15a76334a75/resource/cfbcf6f1-7ce5-472f-bfd3-a478e67e0366/download/datadotgov_ais22.csv
- 2023: https://data.gov.au/data/dataset/ff6905d6-9d5d-4ef1-8478-72b833864fb7/resource/2b0fb746-57c5-4523-bb4c-74b7b78279d9/download/datadotgov_ais23.csv
- 2024: https://data.gov.au/data/dataset/276ec1bc-4971-461c-88bc-be9f3c99a0f8/resource/710630ea-1202-4bbb-95f7-3973a972ddf8/download/datadotgov_ais24.csv

No separate 2025 AIS CSV package was located. The latest 2025 values above were obtained from the ACNC public API record `47e3e95a-6991-f111-8076-70a8a5547962`. The LFAC 2023-24 and Tibet 2024-25 linked financial reports remain available as scanned or image-heavy PDFs and have not yet been OCR-extracted:

- LFAC 2023-24: https://acncpubfilesprodstorage.blob.core.windows.net/public/453a88a1-38af-e811-a960-000d3ad24282-a70a0283-6307-427f-bc97-13c1e2abd39c-Financial%20Report-426a3933-36c7-ef11-a72f-6045bdc30950-LFAC_Financial_Statement_2023-24.pdf
- Tibet 2024-25: https://acncpubfilesprodstorage.blob.core.windows.net/public/3c99ca9b-38af-e811-a961-000d3ad24182-500816c9-fe76-4ec2-a929-36c2c8337f50-Financial%20Report-3d7cd7b9-7bc6-f011-bbd3-6045bde67d52-TCC_Financial_Statement_2024-25.pdf

The LFAC `lfac_23.pdf` report is text-extractable and its 30 June 2022 balance-sheet and profit-and-loss pages reproduce the AIS 2022 totals, including total assets AUD 1,299,525 and total expenses AUD 43,392. It supplies no title instrument or proceeds trail.

These ACNC records establish public reporting data and a current public responsible-person snapshot. They do not establish ASIC historical officeholder continuity, beneficial ownership, title ownership of the reported Tibet land, or the source and destination of the reported 2025 revenue.

## Tibet 2025-26 financial report and Ferny Creek disposal

The public ACNC attachment `AFS 2025-26.pdf` contains extractable text and is a direct financial-report source:

- https://acncpubfilesprodstorage.blob.core.windows.net/public/3c99ca9b-38af-e811-a961-000d3ad24182-500816c9-fe76-4ec2-a929-36c2c8337f50-Financial%20Report-145c8358-6991-f111-8076-7ced8da2a476-AFS_2025-26.pdf

The report is for the year ended 31 March 2026. It records the following direct accounting facts:

- PDF page 3 names the directors during the year as Karma Singey, Jigmey Passang, Robbie R Wood, Paljor Tsering (resigned 31 May 2026), Sonam Choedon and A.W. (Sandy) Duncan.
- PDF page 7 reports total revenue of AUD 844,048, including profit on disposal of non-current assets AUD 581,797 and property revaluation AUD 255,000.
- PDF page 8 reports cash AUD 1,619,604, land and buildings AUD 480,000, total assets AUD 2,099,604, non-current liabilities AUD 95,000 and net assets AUD 2,004,604.
- PDF pages 9 and 14 identify `Sale of 35 Belgrave-Ferny Creek Road` as a cash-flow line of AUD 1,456,797. The report does not give a transfer date, title identifier, purchaser, vendor or gross contract-price description.
- PDF page 13 records the 2025 comparative land-and-buildings balance as AUD 1,100,000 and the 2025 comparative cash balance as AUD 166,937.

The disposal line is stronger than the prior property-aggregator lead because it is in the charity's public financial report, but it remains an accounting record rather than a title instrument. It does not establish that the reported address is Vol 4668 Folio 495 or Lot 1/2 TP827991. The reported financial cash-flow amount also differs from the secondary OnTheHouse figure of AUD 1,490,000; the reason for the AUD 33,203 difference is not established.

The 2024 AIS free-text description said savings were AUD 66,937, while the 2025-26 report's 2025 comparative balance sheet says cash was AUD 166,937. This AUD 100,000 discrepancy is preserved as an accounting reconciliation issue, not resolved by assumption.

The financial report calls itself special-purpose financial statements compiled under APES 315 and expressly says the compilation is not an assurance engagement. The ACNC 2025 AIS field describes the submission as general-purpose financial statements with simplified disclosure. Both labels are preserved; neither is treated as an audit opinion.

## ASIC route status

The public ASIC company-search root `https://service.asic.gov.au/companysearch/` currently returns HTTP 403 to the read-only request, as do the previously tested ASIC Connect search URLs. The public application assets and cached manifest were inspected, but no authenticated session, paid extract, automated restriction bypass or private route was attempted. ASIC historical names, officeholder dates and company documents therefore remain unresolved.
