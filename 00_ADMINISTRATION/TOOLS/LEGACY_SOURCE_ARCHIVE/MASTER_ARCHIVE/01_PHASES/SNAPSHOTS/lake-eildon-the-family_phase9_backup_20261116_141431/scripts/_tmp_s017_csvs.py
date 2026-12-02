import csv, os

base = r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"

# S017_name_and_identity_register.csv
rows = [
  # deceased
  ["N001","Deceased/testatrix (as named)","Anne Hamilton-Byrne","G01;G08;G17;G26;G44;G47;G53;G55;G56","OCR/guide text: 'Anne Hamilton-Byrne' appears in motion, will copies, codicil copies, death certificate page (per guide), order/grant","Character-by-character comparison against scan images not performed (no image-vision capability). OCR text noisy on G01 but legible in guide-consistent positions.","NOT VERIFIED","Verify spelling/capitalisation and any manuscript annotations on each scan."],
  ["N002","Deceased alias (as stated)","Fiona McDonald / also known as Fiona McDonald","G01?;G08;G17;G26;G47;G53","Will/codicil copies state 'Anne Hamilton-Byrne (also known as Fiona McDonald)' per OCR/guide; originating motion/death details to be checked on scans","OCR shows 'Anne Hamilton-Byrne (also known as Fiona McDonald)' on will/codicil text blocks but scan not visually inspected","NOT VERIFIED","Confirm exact form on G01/G44 and whether alias appears on death certificate/order/grant."],
  ["N003","Applicant/executor","Roger Leonard Butcher","G01;G02?;G26;G38-41;G53;G55;G56","Named in originating motion and as substitute executor in codicil (per OCR/guide); executor affidavit/order/grant pages","OCR on G01 shows 'ROGER LEONARD BUTCHER'; G26 OCR shows 'ROGER LEONARD BUTCHER of 11 Fuller Road, Inverleigh Victoria' (noisy). Not visually verified","NOT VERIFIED","Verify middle name, address, occupation and signatures on affidavit/grant pages."],
  ["N004","Applicant/executor","Geoffrey John Benjamin Dawes / Geoffrey Dawes (in codicil, per notes)","G01;G02;G26;G38-41;G53;G55;G56","Named in motion/codicil/executor papers; notes indicate 'called Geoffrey Dawes in codicil'","OCR G01 partially garbled; G26 shows 'GEOFFREY DAWES of 41 Sandells Road, Tecoma Victoria'. Full name form on motion/grant not visually verified","NOT VERIFIED","Confirm full legal name vs short form across all documents."],
  ["N005","Original executor/trustee (revoked by codicil)","John Charles De Kever","G08;G17;G47 (will clause 2, per guide/OCR)","Will clause 2 appoints John Charles De Kever and Bernie Ridd (per supplied text/guide); later revoked by codicil","OCR fragments consistent but not fully legible/verified against scan","NOT VERIFIED","Verify spelling and address as written."],
  ["N006","Original executor/trustee (revoked by codicil)","Bernie Ridd","G08;G17;G47","Will clause 2 per guide/OCR","Not visually verified","NOT VERIFIED","Verify spelling."],
  ["N007","Will witness (2005)","Kon Koulouris (solicitor)","G11;G14;G15;G16;G20?;G50?","Affidavit of due execution and witness signatures per guide","OCR/noise present; signature/printed name not visually inspected","NOT VERIFIED","Verify name, occupation, and signature on will and affidavit."],
  ["N008","Will witness (2005)","Violet Welsh (receptionist)","G11;G05;G06;G20?;G50?","Named as witness; affidavit as to witness re inability to locate her (per guide)","Not visually verified","NOT VERIFIED","Confirm spelling (Welsh/Walsh etc.) from scan."],
  ["N009","Codicil witness (2008)","Elizabeth Jean Whittaker / Elizabeth Whittaker (per notes)","G26;G53","Codicil witness per supplied notes/guide; also beneficiary named in will clause 8 (distinct context)","Not visually verified; identity same-as-beneficiary not assumed beyond notes","PARTIALLY VERIFIED (as transcribed in supplied notes) / scan NOT VERIFIED","Verify exact signature/printed name and distinguish from beneficiary if different."],
  ["N010","Codicil witness (2008)","Michael Braham Stevenson-Helmer","G23;G24;G25;G26?;G53","Affidavit of due execution for codicil witness per guide","OCR garbled; not visually verified","NOT VERIFIED","Verify full name and signature."],
  ["N011","Solicitor/affiant","John Frederick Henry","G01;G05;G06;G28-31?;G34;G45;G46 (per OCR/guide roles)","Prepared/attested various affidavits/forms per OCR headers/guide","OCR noisy on G01; not visually verified","NOT VERIFIED","Verify role and signatures on each page."],
  ["N012","Affiant (missing originals context)","John Anthony Howie","G32;G33;G34;G35;G36;G37","Affidavit re sending originals to England 2012 and inability to recover; 2012 letter author per guide","OCR text present for G32-34,36-37 but garbled; not visually verified","NOT VERIFIED","Verify statements and attachments against scans."],
  ["N013","England solicitor/contact (2012 letter)","Keith Macdonald / Mr Keith Macdonald, Corelaw, Crowborough, East Sussex, England","G32;G36","Recipient of 2012 letter enclosing original will/codicil for signature comparison per OCR/guide","OCR indicates 'Mr Keith Macdonald at Corelaw 1 Beacon Road, Crowborough, East Sussex, England' but not visually verified","NOT VERIFIED","Verify firm/address spelling and any response referenced."],
  ["N014","Beneficiary/named person in will","Di Sutherland","G09;G18;G48","Life tenancy Belgrave-Ferny Creek Road property per will clause 6 (guide/notes)","Not visually verified","NOT VERIFIED","Verify spelling."],
  ["N015","Beneficiary/named person in will","Anthony Ashcroft","G09;G18;G48","Trust/income interest after Di Sutherland per clause 6","Not visually verified","NOT VERIFIED","Verify spelling."],
  ["N016","Beneficiary/named person in will","Elizabeth Whittaker (and son Roland Whittaker)","G09;G18;G48","Clause 8 mortgage discharge provision per guide/notes","Spelling variant vs codicil witness; not visually verified","NOT VERIFIED","Verify exact names/relationship text in will."],
  ["N017","Beneficiary/named person in will","Helen McCoy","G09;G18;G48","$200,000 bequest to acquire adjoining property to animal shelter per clause 9","Not visually verified","NOT VERIFIED","Verify amount and spelling on scan."],
  ["N018","Entity/beneficiary/trust references","Life for all Creatures Limited / Life for all Creatures (USA)/(UK) trusts","G08;G09;G10?;G17-19;G26?;G45-49; will clauses 3,4,5,6,7,10,11","Repeated testamentary references and inventory liability to 'Life For All Creatures Ltd' per supplied materials","OCR/notes indicate references but scan not visually verified; clause 10 struck/obscured per notes","NOT VERIFIED (entity name forms/amounts pending scan)","Verify exact legal names and any struck-through text on scans."],
  ["N019","Other persons/entities in file (as transcribed)","John Mackay, Lionel Wale Harris, Trevor West, Katy Pethurst, Helna/Helen Buchanan, Andrew John Simpson, Royal Freemasons Ltd, Seutika Pharmacy, Belmore Fine Jewellers, Corelaw, De Kever Spaulding, Williams Winter, Pearce Webster Dugdales etc.","Various (G36-37,G44-46,G57 etc.)","Appear in OCR/notes in specific contexts (letter, death cert/address, inventory, receipt, firms)","Not visually verified; spellings uncertain in OCR","NOT VERIFIED","Record exact appearances per page during visual review; do not assume identity links beyond document."],
]
path=os.path.join(base,'data','S017_name_and_identity_register.csv')
with open(path,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f)
    w.writerow(['id','role_or_context','name_as_extracted','page_references','source_basis','comparison_note','verification_status','notes'])
    w.writerows(rows)

# estate inventory
inv=[
  ["I001","Real estate in Victoria","NIL","G45 (Inventory p1, per guide)","NIL (as transcribed in supplied notes/OCR context)","NOT VERIFIED","Scan required to confirm entry and any handwritten marks."],
  ["I002","Personal estate - Money at bank, Bendigo and Adelaide Bank","$36,177.35","G45","Amount per supplied notes/OCR excerpt; account identifier sensitive/omitted in summary","NOT VERIFIED","Verify digits, cents, and account details on scan; do not republish sensitive identifiers."],
  ["I003","Personal estate - Jewellery, valued by Belmore Fine Jewellers","$19,832.00","G46","Per supplied notes","NOT VERIFIED","Verify amount and valuer name."],
  ["I004","Personal estate - Items at 1447 Mount Dandenong Tourist Road, Olinda (executor's estimate)","$500.00","G46","Per supplied notes","NOT VERIFIED","Verify address and amount."],
  ["I005","Personal estate - Items at Bright Self Storage (executor's estimate)","$750.00","G46","Per supplied notes","NOT VERIFIED","Verify facility name and amount."],
  ["I006","Personal estate - Refundable accommodation deposit, Royal Freemasons Ltd","$202,060.00","G46","Per supplied notes","NOT VERIFIED","Verify payee/entity and amount."],
  ["I007","Total personal estate in Victoria (stated)","$259,319.35","G46","Per supplied notes; sum of I002-I006 = $259,319.35 (arithmetically consistent with listed components)","PARTIALLY VERIFIED (arithmetic of transcribed figures) / values NOT VERIFIED against scan","Confirm stated total on form."],
  ["I008","Assets outside Victoria","NIL","G46","Per supplied notes","NOT VERIFIED",""],
  ["I009","Total gross value line (form)","$0.00 (as reported in supplied notes - possible discrepancy)","G46","Supplied notes flag apparent 'TOTAL GROSS VALUE' showing $0.00 inconsistent with listed personal estate","NOT VERIFIED (presence/value and reason not visually confirmed)","Must verify exact line on scan; do not infer misconduct from discrepancy alone."],
  ["I010","Liability - Seutika Pharmacy","$142.42","G46","Per supplied notes","NOT VERIFIED",""],
  ["I011","Liability - Life For All Creatures Ltd","$42,566.92","G46","Per supplied notes","NOT VERIFIED","Critical entity reference; verify exact creditor name and amount on scan."],
  ["I012","Total liabilities (stated)","$42,709.34","G46","Per supplied notes; $142.42+$42,566.92=$42,709.34 (arithmetically consistent)","PARTIALLY VERIFIED (arithmetic of transcribed figures) / values NOT VERIFIED against scan",""],
  ["I013","Arithmetic difference (personal estate minus liabilities, calculated)","$216,610.01","G45-G46 (calculated from transcribed I007-I012)","Calculated only from supplied figures; not a formally certified net estate value","NOT VERIFIED (depends on unverified inputs; not stated on form per notes)","Use only as calculation note, not fact of net estate."]
]
path=os.path.join(base,'data','S017_estate_inventory_verified.csv')
with open(path,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f)
    w.writerow(['item_id','category_or_item','amount_or_value_as_transcribed','page_references','basis','verification_status','notes'])
    w.writerows(inv)

# discrepancies
disc=[
  ["D001","OCR quality/noise","G01-G57 (all)","RAW_OCR text contains extensive character corruption, misread stamps/handwriting, and garbled words (e.g. G01 motion text)","Machine OCR of scanned images; no text layer in PDFs","Expected for scan OCR; prevents character-by-character verification without image inspection","UNREADABLE/NOT VERIFIED at character level in many spans; preserve raw OCR and use scan for authority"],
  ["D002","Page numbering schemes","G01-G57","Three schemes exist: global sequential 1-57, PDF part/page (P1 p01-25, P2 p01-25, P3 p01-07), and OCR block headers. Court/document internal pagination/folio numbers not observable without visual inspection","File structure and OCR headers","Record all known mappings; mark court pagination NOT VERIFIED","PARTIALLY VERIFIED (structural mapping)"],
  ["D003","Duplicate/repeated document copies","G08-G12, G17-G21, G47-G51 (2005 will sets); G26, G53 (codicil); G13,G22,G52 and G16,G25,G27,G54 (exhibits/endorsements/covers per guide)","Supplied research guide identifies repeated certified copies/exhibits within 57-page record","Guide/OCR headers consistent with duplicates but not visually compared page-to-page","Possible minor differences (stamps, endorsements, copy quality) not assessed","NOT VERIFIED - requires visual side-by-side comparison"],
  ["D004","Inventory 'TOTAL GROSS VALUE' vs components","G46 (I009 vs I007)","Supplied notes report TOTAL GROSS VALUE line apparently $0.00 while personal estate in Victoria listed as $259,319.35; liabilities listed separately","Research notes summary of inventory","Could be form issue, category-specific total, transcription/read error, or other; scan not inspected","NOT VERIFIED; do not infer misconduct"],
  ["D005","Missing original will/codicil","G32-G34,G36-G37,G40?,G55-G56 (per guide/context)","Affidavits/letter describe originals sent to England (2012) for handwriting comparison and later not located; probate granted on copies with limitation as to originals (wording to be verified)","OCR/guide describe missing-original chain; exact legal wording of limitation not visually verified","Absence/missing status is recorded in file but cannot be independently confirmed beyond documents","PARTIALLY VERIFIED (claimed in documents per OCR/notes) / limitation wording NOT VERIFIED"],
  ["D006","Will clause 10 legibility/strike-through","G09,G18,G48 (clause 10 area, per notes)","Supplied notes state clause 10 'struck through or obscured on the scanned copy and should not be treated as unqualified operative wording'","Research notes; OCR garbled in that region","Visual confirmation required","NOT VERIFIED"],
  ["D007","Name spelling/format variants","G01,G02,G26,G53,G44 etc.","OCR shows variants/garble (e.g. Geoffrey Dawes vs Geoffrey John Benjamin Dawes; Whittaker/Whittaker spellings; Wantima/Wantirna)","OCR noise and supplied notes","Cannot confirm correct spellings without scan","NOT VERIFIED"],
  ["D008","Sensitive identifiers in raw materials","G45/G46 and OCR","Bank account identifier may appear in raw OCR/images; research notes state omitted from summary","File content handling","Preserved in originals/OCR as received; must not be republished in reports","Handling note (not evidentiary discrepancy)"]
]
path=os.path.join(base,'data','S017_document_discrepancies.csv')
with open(path,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f)
    w.writerow(['discrepancy_id','issue','page_references','observation','basis','assessment','verification_status'])
    w.writerows(disc)

print('csvs_written')
