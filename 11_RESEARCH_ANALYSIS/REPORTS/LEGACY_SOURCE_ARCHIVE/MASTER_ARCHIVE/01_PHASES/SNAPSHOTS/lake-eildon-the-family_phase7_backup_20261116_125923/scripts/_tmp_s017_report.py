import os
base = r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
out = os.path.join(base,'reports','S017_visual_verification_report.md')
content = r"""# S017 Forensic Document Verification Report — Probate File 18130/2019 (PROV 9BF05092)

**Date:** 2026-11-15  
**Source:** S017 — Public Record Office Victoria archive `9BF05092-FB6C-11EC-82E6-BB1C24F89678`, Supreme Court of Victoria probate file (court file notation `18130/2019` per supplied materials; **VPRS 17379/consignment/unit/item NOT VERIFIED**).  
**Original scans (preserved, unchanged):** `sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf` (25 pp), `part00002.pdf` (25 pp), `part00003.pdf` (7 pp) — **57 pages total**.  
**Prior OCR/notes preserved:** `sources/originals/preserved_S017_pre_verification/` (RAW_OCR, Complete_Archive_Text, Research_Notes).  
**Derived review images:** `sources/extracted_text/S017_page_images/G01_P1_p01.jpg`–`G57_P3_p07.jpg` (one image extracted per PDF page).

## 1. Objective and method
Objective: independently verify OCR transcription and significant extracted claims against original scanned page images; do not assume OCR correct.

**Performed in-session:**
- Inventoried all 57 PDF pages (3 files) and confirmed each page contains 1 embedded image and **no extractable text layer** (pypdf inspection). Page refs: all G01–G57.
- Extracted per-page scan images for review and preserved originals/prior OCR versions.
- Matched each of 57 OCR blocks in `PROV_9BF05092_RAW_OCR.txt` to corresponding global/PDF page (`===== GLOBAL PAGE n | PART x PDF PAGE y =====` present for G01–G57).
- Mapped page numbering schemes and duplicate/repeat candidates using supplied guide and file structure.
- Compared supplied extracted claims/names/figures against OCR text and prior research notes (text-to-text), recording discrepancies, OCR noise, and uncertainties.
- Produced required registers/deliverables with page references and verification classifications.

**Critical limitation (affects all visual tasks):** this environment/model cannot render or visually inspect scan images, and no local OCR/render tool (pdftoppm/ImageMagick/mutool/pdf2image/PyMuPDF) is available. Therefore **no claim has been independently visually verified against the scanned page images**. Tasks requiring visual inspection (stamps, signatures, handwriting, struck-through/obscured text, exact printed wording, folio/court pagination on scans, side-by-side duplicate comparison, character-by-character scan comparison) are classified **NOT VERIFIED** or **PARTIALLY VERIFIED** as noted. Uncertain passages are not guessed.

## 2. Inventory and duplicate identification (all 57 pages)
Full per-page register: `data/S017_page_verification_register.csv` (G01–G57, with PDF part/page, image path, OCR presence, inferred description, duplicate notes, status).

**Structural inventory:** Part 1 = G01–G25; Part 2 = G26–G50; Part 3 = G51–G57. All 57 OCR blocks present.

**Duplicate/repeated copy candidates (identified from supplied guide/structure; NOT visually compared):**
- 2005 Will copy sets: G08–G12, G17–G21, G47–G51 (page refs per guide: will pp.1–5 / cover repeated). 
- 2008 Codicil copies: G26 and G53 (per guide). 
- Exhibit/endorsement/cover pages likely repeated or corresponding: G13, G16, G22, G25, G27, G52, G54 (per guide). 
Differences between repeated copies (stamps, annotations, completeness, legibility) **NOT VERIFIED** — see `data/S017_document_discrepancies.csv` D003.

## 3. OCR-to-scan matching and page numbering
- **OCR blocks:** 57/57 present and mapped to global/PDF page identifiers (G01–G57). Status: `ocr_page_block_present=yes` for all; `ocr_match_status=NOT VERIFIED` (content not compared to scan images). Register: `data/S017_page_verification_register.csv`.
- **PDF pagination:** part00001 pp.1–25, part00002 pp.1–25, part00003 pp.1–7 (file-structural, confirmed by pypdf page counts).
- **Court/document internal pagination:** printed folios, exhibit page numbers, or court stamps indicating page numbering on the documents **NOT VERIFIED** (not observable without visual inspection). Any prior guide references (e.g. “will page 1 of 5”) are treated as descriptive/inferred, pending scan confirmation.

## 4. Visual inspection tasks (status)
| Task | Target pages (guide/inferred) | Status | Notes |
|---|---|---|---|
| 2005 will | G08–G12, G17–G21, G47–G51 | NOT VERIFIED | Images extracted; text/signatures/clauses/strike-throughs require visual review |
| 2008 codicil | G26, G53 (and covers/exhibits G25,G27,G54) | NOT VERIFIED | Executor substitution and signatures require visual review |
| 2019 affidavits | G05–G06, G14–G15, G23–G24, G28–G29, G32–G34, G38–G41 etc. | NOT VERIFIED | Deponents, dates, jurats, exhibits not visually confirmed |
| Statements re missing original documents | G32–G34, G36–G37, G40?, G55–G56 | NOT VERIFIED (content claimed in OCR/notes) | See chain-of-custody doc; exact wording unverified |
| England handwriting-comparison references | G32, G36–G37 | NOT VERIFIED (OCR/notes indicate context) | 2012 Corelaw/Keith Macdonald letter context pending scan verification |
| Estate inventory and financial figures | G45–G46 | NOT VERIFIED | Figures recorded as transcribed; arithmetic checked on transcribed values only |
| Names, aliases, signatures, dates | Across file | NOT VERIFIED | Register compiled from OCR/notes; signatures/handwritten dates not inspectable |
| 2019 probate order/grant | G55, G56 | NOT VERIFIED | Date/parties/limitation wording must be read from scan |

## 5. Names, figures, and discrepancies (character-by-character where possible)
- **Character-by-character vs scan:** not possible (no visual access). Comparisons performed against available OCR/notes only and flagged accordingly.
- **Names/identities:** `data/S017_name_and_identity_register.csv` (N001–N019) with page refs, extracted forms, and verification status (predominantly NOT VERIFIED; limited PARTIALLY VERIFIED only where consistently transcribed in supplied notes, still pending scan).
- **Estate inventory:** `data/S017_estate_inventory_verified.csv` (I001–I013). Transcribed component totals reconcile arithmetically: personal estate components sum to $259,319.35 and liabilities $142.42+$42,566.92=$42,709.34 (**PARTIALLY VERIFIED as arithmetic on transcribed figures; source values NOT VERIFIED**). Reported "TOTAL GROSS VALUE $0.00" inconsistency recorded as D004 (**NOT VERIFIED**, no inference of misconduct).
- **Discrepancies:** `data/S017_document_discrepancies.csv` (D001–D008) covering OCR noise, numbering, duplicates, missing-original statements, clause 10 legibility, name variants, and sensitive-data handling. Illegible/uncertain passages not guessed.

## 6. Probate grant wording and limitation concerning originals
- **Target pages:** G01 (originating motion), G55 (Registrar order), G56 (sealed grant of probate) — per guide/OCR headers. 
- **Status:** **NOT VERIFIED.** OCR on G01/G55/G56 is heavily garbled in places; supplied notes indicate probate of copies granted 17 Dec 2019 "limited until the original Will and Codicil..." / "qualified by the question of producing the originals..." but **precise operative wording, scope, and any conditions cannot be confirmed without visual inspection of the scans**. No wording is promoted to confirmed fact.

## 7. Chain of custody (original documents, as stated)
Documented in `data/S017_original_document_chain_of_custody.md` with page refs and NOT VERIFIED status for document-content claims. Key stated elements (pending scan verification): originals sent to Keith Macdonald/Corelaw, Crowborough, East Sussex, England, 2 Nov 2012 (letter G36–G37) for signature/handwriting comparison in English proceeding; copies retained; originals not returned/located per affidavits (G32–G34); 2019 grant on copies with limitation (G55–G56). These are recorded assertions within the file, not independently proven events.

## 8. Evidence standards applied
Classifications used: **VISUALLY VERIFIED, OCR VERIFIED, PARTIALLY VERIFIED, UNREADABLE, NOT VERIFIED**. Due to imaging limitations, no item reached VISUALLY VERIFIED or OCR VERIFIED-against-scan; entries are NOT VERIFIED or PARTIALLY VERIFIED with explicit basis. Every register/report statement includes page references or states where reference cannot be confirmed.

## 9. Master evidence registers and preservation
- **Preservation:** original scans unchanged; prior OCR/notes preserved in `sources/originals/preserved_S017_pre_verification/`; derived page images saved.
- **Master registers not promoted:** existing S017-derived records (CL016–CL018, EV019–EV020, R026, E002/E026 notes, DOC_PROV_9BF05092/S017 entries) remain at pending/unverified status. No uncertain OCR claims promoted to confirmed facts. **Update after verification** (visual/human review of `S017_page_images/` or rescans with tooling) is required before changing verification status in master registers.
- **Changes logged:** `logs/full_investigation_change_log.md` and `notes/progress.md`.

## 10. Recommended next verification step
Perform human or vision-capable review of `sources/extracted_text/S017_page_images/G01–G57.jpg` against this report/registers to: confirm court foliation/pagination, read exact grant/order limitation wording (G55–G56, G01), transcribe/confirm inventory lines (G45–G46), resolve clause 10 and name spellings, compare duplicate copies, and verify signatures/dates/affidavit statements; then update registers with page-cited VISUALLY VERIFIED/OCR VERIFIED findings and only then promote master evidence entries.
"""
with open(out,'w',encoding='utf-8') as f:
    f.write(content)
print('report_written')
