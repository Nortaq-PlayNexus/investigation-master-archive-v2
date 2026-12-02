# PHASE 5 Financial and Property Reconstruction
**Date:** 2026-11-15

## Scope and limits
Reconstruction limited to verifiable workspace records (S014, S016, S017 materials) and clearly labelled reported/unverified leads. No hidden ownership, bribery, payments, or control inferred from association or similarity.

## Property records
| ID | Type | Subject | Date | Verification | Notes |
|---|---|---|---|---|---|
| PR001 | Property/civil vesting dispute (Ferny Creek land) | E009;E014;E002 (context) | 1998-11-25 (judgment) | Verified primary court judgment (scope limited) | Civil property/vesting findings only; not proof of broader control/wrongdoing. |
| PR002 | Property transfers referenced in probate/civil context | E002;E026 | 2010 transfers referenced; 2005-2019 testamentary/probate context (S017 pending visual verification) | S014 terms verified in retrieved primary docs (settlement context); S017 pending visual verification | Testamentary/affidavit assertions not independent proof of control or wrongdoing; obtain title/corporate records (PDR013). |
| PR003 | Property/location lead (unverified) | E001;E009;L001 | 1968 onward (reported) | Unverified/partially evidenced (S016 provides limited Ferny Creek history within case scope) | Requires land title, council, and archival records. |

## Estate/probate (S017) — special attention
Source: PROV 9BF05092 / court file notation 18130/2019 (S017). Scans retrieved; **OCR and key fields NOT visually verified against images** (see `reports/S017_visual_verification_report.md`, `data/S017_*`).

| Item | Description | Amount/value (transcribed) | Page refs (guide) | Status |
|---|---|---|---|---|
| ES001 | S017 probate status: Application for probate of copies of 2005 will and 2008 codicil; originals reported missing (sent to England 2012 for handwriting comparison | N/A | G01,G32-G34,G36-G37,G55,G56 (guide-based; NOT visually verified) | NOT VERIFIED against scans |
| ES002 | Deceased identity/date (as recorded): Anne Hamilton-Byrne (also known as Fiona McDonald), death recorded 13 Jun 2019 Wantirna South VIC (per supplied probate materials). | N/A | G01,G44 (guide-based; NOT visually verified) | NOT VERIFIED against scans (CL016 pending) |
| ES003 | Executors/trustees (as recorded): Codicil (21 Jan 2008) substitutes Roger Leonard Butcher and Geoffrey John Benjamin Dawes as executors/trustees (replacing earlier appointees | N/A | G08,G26,G53,G55,G56 (guide-based; NOT visually verified) | NOT VERIFIED against scans (CL017 pending) |
| ES004 | Inventory (transcribed, unverified): Personal estate in Victoria listed (bank, jewellery, items, RAD) total $259,319.35; liabilities incl. Seutika Pharmacy $142.42 and Life For  | Components as transcribed: $259,319.35 personal / $42,709.34 liabilities; arithmetic difference $216,610.01 (calculated, not certified) | G45,G46 (guide-based; NOT visually verified) | PARTIALLY VERIFIED (arithmetic on transcribed figures only); values/lines NOT VERIFIED against scans |
| ES005 | Beneficiaries/dispositions (as summarized, unverified): Will/codicil copies reference dispositions involving properties and Life for all Creatures entities/trusts and named individuals (per suppli | Various (see S017 notes) | G08-G12,G17-G21,G26,G47-G51,G53 (guide-based; NOT visually verified) | NOT VERIFIED |

### S017 verification requirements (status)
- OCR vs scanned pages: **not completed** (no image-capable tooling); page images extracted for review.
- Material dates, monetary figures, names/aliases/signatures, grant limitation wording: **NOT VERIFIED** pending visual inspection (G01,G44-G46,G55-G56 etc.).
- Estate liabilities vs personal wealth: distinguished conceptually; values unverified.
- Beneficiaries vs asset controllers: not conflated; testamentary text not proof of control.
- Affidavit allegations vs judicial findings: treated as sworn assertions/record content only.
- Inconsistencies/missing pages: duplicates and inventory discrepancy documented as **NOT VERIFIED** (D001–D008); no inference of misconduct.
- Archival catalogue: record-level PROV metadata **unverified** (VPRS 17379 inferred). Missing originals/copy-probate **not** treated as forgery/tampering/criminal conduct.

## Financial relationships (documented/reported only)
| ID | From | To | Type | Period | Verification |
|---|---|---|---|---|---|
| FR001 | E002 / estate context | E026 Life For All Creatures Ltd | Recorded liability and testamentary beneficiary/reference context (S017, as transcribed/pending visu | 2005-2022 | Partially verified (S014 primary docs) / pending visual verification (S017) |
| FR002 | Reported welfare/social security benefits | E016;E017;E018;E019 | Reported welfare-fraud convictions (amounts/periods reported; primary court records not obtained) | 1978-1988 (reported offending periods) | Reported/unverified by primary AU records (PDR004) |
| FR003 | Settlement payment | Creese group proceeding parties/group members (as ordered) | Civil settlement sum AUD $600,000 inclusive of legal costs (no admission of liability) | 2021 agreement / 2022 approval | Verified by retrieved primary court documents |

## Outputs
- `reports/PHASE5_FINANCIAL_AND_PROPERTY_RECONSTRUCTION.md`
- `data/phase5_property_records.csv`, `data/phase5_financial_relationships.csv`, `data/phase5_estate_analysis.csv`
