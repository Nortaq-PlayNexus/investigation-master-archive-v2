import csv, os, re, glob
base = r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
img_dir = os.path.join(base, r"sources\extracted_text\S017_page_images")
ocr_path = os.path.join(base, r"sources\extracted_text\PROV_9BF05092_RAW_OCR.txt")
guide_path = os.path.join(base, r"sources\extracted_text\PROV_9BF05092_Complete_Archive_Text.txt")
out_csv = os.path.join(base, r"reports\phase7\S017_PAGE_VERIFICATION_REGISTER.csv")

guide = {}
with open(guide_path, encoding='utf-8', errors='replace') as f:
    txt = f.read()
for m in re.finditer(r'^(G\d{2}) / (P\d) p(\d{2}): (.+)$', txt, re.M):
    g, part, pnum, desc = m.group(1), m.group(2), int(m.group(3)), m.group(4).strip()
    guide[g] = {'part': part, 'pdf_page': pnum, 'desc': desc}

ocr_blocks = {}
with open(ocr_path, encoding='utf-8', errors='replace') as f:
    ocr = f.read()
for m in re.finditer(r'===== GLOBAL PAGE (\d+) \| PART (\d+) PDF PAGE (\d+) =====\n(.*?)(?=\n===== GLOBAL PAGE |\Z)', ocr, re.S):
    gp = int(m.group(1)); body = m.group(4).strip()
    snippet = re.sub(r'\s+', ' ', body)[:350]
    ocr_blocks[gp] = {'present': True, 'chars': len(body), 'snippet': snippet}

images = sorted(glob.glob(os.path.join(img_dir, 'G*.jpg')))

def key_refs(g, desc):
    refs = []
    d = (desc or '').lower()
    if 'will' in d and 'codicil' not in d: refs.append('2005 will (copy/exhibit)')
    if 'codicil' in d: refs.append('2008 codicil')
    if 'affidavit' in d: refs.append('affidavit/supporting evidence')
    if any(x in d for x in ['howie','england','corelaw','macdonald','original']): refs.append('England/original will-codicil custody context')
    if any(x in d for x in ['order','grant','granted','limitation']): refs.append('2019 probate order/grant (limitation wording critical)')
    if 'inventory' in d: refs.append('estate inventory/assets-liabilities')
    if 'white lodge' in d or 'the hall' in d: refs.append('property name: White Lodge/The Hall')
    if 'royal freemasons' in d or 'centennial' in d: refs.append('Royal Freemasons Ltd/Centennial Lodge reference')
    if 'death certificate' in d: refs.append('death certificate/identity details')
    if 'advertis' in d or 'notice' in d: refs.append('probate notice/advertisement')
    return '; '.join(refs) if refs else 'see description'

rows = []
for path in images:
    name = os.path.basename(path)
    g = name[:3]
    gp = int(g[1:])
    gi = guide.get(g, {})
    ob = ocr_blocks.get(gp, {'present': False, 'chars': 0, 'snippet': ''})
    desc = gi.get('desc','DESCRIPTION NOT FOUND IN GUIDE (manual review required)')
    ocr_status = 'OCR_BLOCK_PRESENT' if ob['present'] else 'OCR_BLOCK_NOT_FOUND'
    if ob['present']:
        compare_note = (
            f"STRUCTURAL/TEXT CHECK ONLY: OCR block present ({ob['chars']} chars) for {g}. "
            f"No pixel-level or visual comparison possible in-session (no tesseract/vision). Raw noisy snippet: {ob['snippet']}"
        )
    else:
        compare_note = "No matching OCR block found in RAW_OCR.txt; scan requires manual/vision OCR and comparison."
    rows.append({
        'global_page': g,
        'pdf_part': gi.get('part',''),
        'pdf_page_number': gi.get('pdf_page',''),
        'scan_image_path': f"sources/extracted_text/S017_page_images/{name}",
        'document_type_or_description_inferred': desc,
        'key_references_flags': key_refs(g, desc),
        'ocr_vs_scan_comparison': compare_note,
        'unclear_text_or_ocr_noise': 'OCR likely noisy/garbled in places (scan-derived); handwriting, stamps, signatures, struck-through/obscured text and exact printed wording cannot be assessed without visual inspection.',
        'handwritten_amendments': 'NOT VISUALLY VERIFIED (image not inspectable in-session)',
        'names_and_dates_verification': 'NOT VISUALLY VERIFIED - compare OCR/guide names and dates against scan',
        'property_references': ('Guide/description indicates property references (may include White Lodge/The Hall) - NOT VISUALLY VERIFIED' if key_refs(g,desc).find('property')!=-1 or 'will' in desc.lower() or 'inventory' in desc.lower() else 'NOT VISUALLY VERIFIED; review scan for property terms'),
        'england_or_originals_references': ('Guide/description indicates England/originals/custody context - NOT VISUALLY VERIFIED' if 'England' in key_refs(g,desc) or 'original' in desc.lower() else 'NOT VISUALLY VERIFIED unless stated on scan'),
        'exact_page_reference': f"{g} = {gi.get('part','?')} page {gi.get('pdf_page','?')} (file: {name})",
        'visual_verification_status': 'NOT_VISUALLY_VERIFIED',
        'verification_basis': 'Scan image enumerated and path confirmed; no image-vision/semantic OCR capability available (tesseract/pytesseract absent). OCR presence checked only; visual content not inspected.',
        'outstanding_action': 'Perform human/vision-capable review of scan: transcribe/confirm text, handwriting, stamps, signatures, dates, names, property references (White Lodge/The Hall), Royal Freemasons Ltd/Centennial Lodge mentions, England/original will-codicil custody statements, and exact probate grant limitation wording.'
    })

fieldnames = ['global_page','pdf_part','pdf_page_number','scan_image_path','document_type_or_description_inferred','key_references_flags','ocr_vs_scan_comparison','unclear_text_or_ocr_noise','handwritten_amendments','names_and_dates_verification','property_references','england_or_originals_references','exact_page_reference','visual_verification_status','verification_basis','outstanding_action']
os.makedirs(os.path.dirname(out_csv), exist_ok=True)
with open(out_csv, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader(); w.writerows(rows)
print('written', len(rows))
