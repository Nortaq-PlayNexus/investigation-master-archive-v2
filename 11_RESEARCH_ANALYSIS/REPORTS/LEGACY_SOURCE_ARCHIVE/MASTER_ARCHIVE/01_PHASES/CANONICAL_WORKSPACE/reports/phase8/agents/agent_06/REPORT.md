# Agent 06 ? Probate and S017 Specialist (Phase 8, S017-VV)

**Date:** 2026-11-16  
**Scope:** PROV 9BF05092 (Supreme Court of Victoria probate file, Anne Hamilton-Byrne aka Fiona McDonald), 57 pages G01?G57.  
**Outputs (this agent only):** `reports/phase8/agents/agent_06/REPORT.md`, `reports/phase8/agents/agent_06/S017_PAGE_VERIFICATION_REGISTER.csv` (57 rows). No master register edits; no original scans modified.

## Verification capability and limitations (explicit)
- **Local image/OCR inspection attempted:** checked for `tesseract`, `python/py`, `magick` ? `python.exe`/`py.exe` available; **no `tesseract`/OCR engine and no image-vision/semantic scan-inspection capability in-session**. PIL not assumed/used for semantic reading.
- **True visual/semantic inspection of scan images was NOT possible.** I do **not** claim visual verification of scan content (text, handwriting, stamps, signatures, struck-through/obscured text, or exact printed wording).
- **Methods actually used:** structural checks (57 JPGs present in `sources/extracted_text/S017_page_images/`, all mapped G01?G57; all 57 rows marked `image_file_present=YES`), comparison of existing Phase 7 register fields and `PROV_9BF05092_Research_Notes.txt` page guide / `Complete_Archive_Text.txt` keyword signals against known critical pages, and targeted keyword flagging (White Lodge, The Hall, Royal Freemasons/Centennial Lodge, England/Corelaw/Macdonald, originals/limitation/inventory). All findings below are **pending visual confirmation** unless independently corroborated outside this session.
- **Status scheme (honest):** rows marked `PARTIALLY_VERIFIED` indicate OCR text block/guide mapping present in prior materials but **not** semantically/visually confirmed against pixels; none marked `VISUALLY_VERIFIED`.

## Structural results
- Images present/mapped: **57/57** (G01_P1_p01.jpg?G57_P3_p07.jpg).
- Verification status counts: PARTIALLY_VERIFIED=57.
- Priority pages flagged for human/vision review: **G01, G55, G56** (grant/order limitation wording), **G32?G34, G36?G37** (originals/England/Corelaw chain assertions), **G45?G46** (inventory, Royal Freemasons RAD, LFAC liability, TOTAL GROSS discrepancy), **G08?G12, G17?G21, G26, G47?G51, G53** (will/codicil copies/duplicates), **G09** (clause 7 White Lodge/The Hall per guide).

## Findings relevant to missing originals / England (evidence status only)
*Source basis: research notes/complete archive guide and phase 6/7 summaries; not visually verified on scans.*
- **Claimed 2012 dispatch:** originals of 2005 will and 2008 codicil reportedly sent 2 Nov 2012 to **Mr Keith Macdonald at Corelaw, Crowborough, East Sussex, England** for signature/handwriting comparison in connection with separate/English proceeding context (guide: G32?G34, G36?G37). **Status:** affidavit/letter content claimed; **NOT VISUALLY VERIFIED**.
- **Copying/non-return:** photocopies reportedly taken before dispatch; originals reportedly not returned/located despite enquiry (guide: G33?G34). Possible later custody with Corelaw/successors/handwriting expert described in materials as speculative/asserted. **Status:** unresolved affidavit assertions; **NOT VISUALLY VERIFIED**.
- **2019 acceptance of copies:** probate reportedly granted on copies 17 Dec 2019 with limitation/qualification regarding production of originals (guide: G01, G55, G56). **Exact evidentiary basis and wording require visual confirmation.**
- **Caution:** missing originals and custody assertions are **not** evidence of forgery, concealment, or tampering absent independent corroboration.

## Findings relevant to grant limitation wording (evidence status only)
- **Critical pages:** G01 (originating motion/stamp context), G55 (Registrar?s order, 17 Dec 2019 per guide), G56 (sealed grant of probate, 17 Dec 2019 per guide, described as limited to copies).
- **Claimed substance (pending visual):** grant/order ?limited until the original Will and Codicil shall be produced?? / probate of copies (phrasing per supplied OCR/notes varies and is noisy). **Exact limitation/qualification wording is NOT confirmed** in this session and must be transcribed from scans.
- **Cross-ref:** CL017 notes grant of copies with executors Roger Leonard Butcher and Geoffrey John Benjamin Dawes (codicil substitution) ? **pending visual verification**.

## Name, property, and Masonic-related references (evidence status only)
*Mentions below reflect OCR/guide/notes signals only; presence, context, and wording unconfirmed on scans.*
- **Persons/names (key):** Anne Hamilton-Byrne (aka Fiona McDonald), Roger Leonard Butcher, Geoffrey John Benjamin Dawes (Geoffrey Dawes), John Anthony Howie, Keith Macdonald, Kon Koulouris, Violet Welsh, Michael Braham Stevenson-Helmer, Elizabeth Jean Whittaker, John Charles De Kever, Bernie Ridd, Andrew John Simpson (receipt, per guide G57) ? see page guide/register for attributed pages. **Pending visual confirmation.**
- **Property references:** 2005 will clause 7 (guide G09/G18/G48 region) states gift of **?The Hall and White Lodge?** to Life for all Creatures Limited (per research notes summary). Other properties named in will summaries (e.g. 1445 Mt Dandenong Tourist Rd Olinda, Broom Farm/Crowborough cottages UK, Sullivan County NY houses, Belgrave-Ferny Creek Rd, 12 St James Ave Kallista) appear in guide/notes ? **all pending visual confirmation** of scan text/clauses.
- **Masonic/Royal Freemasons-related:** inventory (guide G46 / Part 2 p21) lists **?Refundable accommodation deposit, Royal Freemasons Ltd: AUD $202,060.00?** (and address context ?Royal Freemasons Centennial Lodge, 13 Lewis Road Wantirna South? appears in motion/notes per complete text). **Status:** OCR/guide signal only; **pending visual confirmation** of amount, entity name, and context on scan. No inference beyond recorded estate/inventory reference.
- **Entity:** Life For All Creatures Ltd/liability and testamentary references appear in inventory/will materials per notes (CL018 context) ? **pending visual verification**.

## Cross-reference to claims (read-only context)
- **CL016** (death 13 Jun 2019, Wantirna South): supported by motion/death certificate exhibits per notes ? **pending visual verification** (e.g. G44, G01).
- **CL017** (grant of probate of copies 17 Dec 2019; executors Butcher/Dawes): **pending visual verification** of G01,G26,G55,G56.
- **CL018** (inventory items incl. LFAC liability; testamentary LFAC references): **pending visual verification** of G45?G46 and will/codicil copies; supplied notes flag TOTAL GROSS $0.00/form discrepancy ? treat as discrepancy, not true total, pending scan.

## Deliverables
- `reports/phase8/agents/agent_06/REPORT.md` (this file)
- `reports/phase8/agents/agent_06/S017_PAGE_VERIFICATION_REGISTER.csv` ? 57 rows, columns: `page_id,image_path,pdf_part,pdf_page_number,ocr_guide_description,key_elements_claimed,verification_method_used,verification_status,exact_notes,outstanding_action,image_file_present`

**Conclusion:** Structural mapping complete and critical pages identified; no semantic visual verification performed. Human/vision-capable review of priority scans required to confirm limitation wording, originals/England custody statements, inventory figures/entities (incl. Royal Freemasons Ltd/Centennial Lodge), and property/name mentions (incl. White Lodge/The Hall).
