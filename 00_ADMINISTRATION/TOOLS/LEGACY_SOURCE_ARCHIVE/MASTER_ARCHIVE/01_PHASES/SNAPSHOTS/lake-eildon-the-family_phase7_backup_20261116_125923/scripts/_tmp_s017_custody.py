# S017_original_document_chain_of_custody.md
base = r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
out = os.path.join(base,'data','S017_original_document_chain_of_custody.md')
content = r"""# S017 Original Document Chain of Custody / Provenance (Probate File 18130/2019)

**Scope:** PROV archive `9BF05092-FB6C-11EC-82E6-BB1C24F89678` (3 scanned PDFs, 57 pages total). This document records custody/provenance as stated in supplied materials and workspace handling; it does **not** independently verify events beyond the scanned record and does **not** infer concealment, fraud, or criminal conduct.

## 1. Document sets in the probate file (as described; verify against scans)
- **2005 Will** dated 22 Feb 2005 (testatrix Anne Hamilton-Byrne, also known as Fiona McDonald per supplied text) — appears as copy/exhibit sets (e.g. G08-G12, G17-G21, G47-G51 per supplied guide). **NOT VISUALLY VERIFIED.**
- **2008 Codicil** dated 21 Jan 2008 (substituting executors/trustees per supplied text) — appears at G26 and repeated copy G53 (per guide). **NOT VISUALLY VERIFIED.**
- **2019 affidavits/supporting papers:** witness/due-execution affidavits, publication/search affidavit, John Anthony Howie affidavit, executors' affidavit, death certificate, advertisement, inventory, requisition/forms (per supplied guide G01-G46). **NOT VISUALLY VERIFIED.**
- **2012 letter (exhibit):** letter dated 2 Nov 2012 from John A. Howie to Mr Keith Macdonald at Corelaw, Crowborough, East Sussex, England (G36-G37 per guide/OCR) — historical context within 2019 file. **NOT VISUALLY VERIFIED.**
- **Court outputs:** Registrar order and sealed grant of probate dated 17 Dec 2019 (G55-G56 per guide), receipt 2 Sep 2020 (G57). **Exact limitation wording NOT VISUALLY VERIFIED.**

## 2. Chain-of-custody statements (as transcribed in supplied OCR/notes; requires scan verification)
| Element | Stated content (basis: supplied OCR/notes/guide) | Page refs (guide/OCR) | Verification status |
|---|---|---|---|
| Execution/retention (pre-2012) | Originals of 2005 will and 2008 codicil existed and were held in connection with deceased's affairs/file (as described) | G32-G33 (Howie affidavit) | NOT VERIFIED against scan |
| Dispatch to England (2012) | Originals sent/enclosed to Mr Keith Macdonald at Corelaw, Crowborough, East Sussex, England by letter dated 2 Nov 2012 for signature/handwriting comparison in English proceeding concerning authenticity of signature on a legal document (as described) | G32-G33, G36-G37 | NOT VERIFIED against scan |
| Copying before dispatch | Photocopies taken before originals sent; copies remained in solicitor's file (as described) | G33 | NOT VERIFIED against scan |
| Non-return / location unknown | Originals not returned; believed not back in deceased's possession; if not with Corelaw/successors possibly with handwriting expert (as stated); later could not be located despite enquiry (as described) | G33-G34, G40? | NOT VERIFIED against scan; statements are affidavit assertions, not independent proof |
| 2019 application | Application made to prove/obtain probate of copies of will and codicil | G01-G02, G55-G56 | NOT VERIFIED against scan |
| Probate grant limitation | Probate granted/of copies with limitation "until the original Will and Codicil..." (precise wording to be read from scan) | G01, G55, G56 | NOT VERIFIED (precise wording must be confirmed on images) |

## 3. Digital custody in this workspace (verified actions)
- **Original scans preserved:** `sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf`, `part00002.pdf`, `part00003.pdf` (unchanged).
- **Prior OCR/notes preserved:** copied to `sources/originals/preserved_S017_pre_verification/` (`PROV_9BF05092_RAW_OCR.txt`, `PROV_9BF05092_Complete_Archive_Text.txt`, `PROV_9BF05092_Research_Notes.txt`) before forensic verification outputs.
- **Derived images for review:** per-page extracted images in `sources/extracted_text/S017_page_images/G01_P1_p01.jpg` … `G57_P3_p07.jpg` (one embedded image per PDF page; extraction logged).
- **No alteration:** original PDFs and preserved OCR copies not modified.

## 4. Limitations
- Record-level PROV catalogue metadata (VPRS/consignment/unit/item, title, access conditions) not independently verified in-session.
- Image-based visual verification of scan content could not be performed by the current model/tooling; all document-content claims above remain pending scan inspection.
- Do not treat missing originals, affidavit statements, or inventory discrepancies as evidence of forgery, concealment, fraud, or criminal conduct without independent corroboration.
"""
with open(out,'w',encoding='utf-8') as f:
    f.write(content)
print('custody_written')
