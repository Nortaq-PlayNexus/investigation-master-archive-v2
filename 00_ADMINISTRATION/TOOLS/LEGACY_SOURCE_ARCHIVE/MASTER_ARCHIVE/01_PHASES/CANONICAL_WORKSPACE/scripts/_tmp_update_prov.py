import csv, os

base = r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"

# 1) source_registry: add S017
src_path = os.path.join(base, 'sources', 'source_registry.csv')
with open(src_path, newline='', encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f))
    fieldnames = list(rows[0].keys()) if rows else []
if not any(x['id'] == 'S017' for x in rows):
    rows.append({
        'id': 'S017',
        'title': 'PROV probate file (copies): Will and Codicil of Anne Hamilton-Byrne (also known as Fiona McDonald), Supreme Court of Victoria 2019 (archive 9BF05092; court file notation 18130/2019, series VPRS 17379 inferred/unconfirmed)',
        'type': 'archival_court_probate_record_scans',
        'creator_publisher': 'Public Record Office Victoria / Registrar of Probates Supreme Court of Victoria (VA 2620); user-supplied OCR/notes',
        'date': '2005-2019 (will 22 Feb 2005; codicil 21 Jan 2008; grant 17 Dec 2019)',
        'url_or_location': 'https://prov.vic.gov.au/archive/9BF05092-FB6C-11EC-82E6-BB1C24F89678; sources/originals/PROV_9BF05092-*-part00001-3.pdf',
        'status': 'retrieved_scans_user_ocr_metadata_partially_unverified',
        'access_date': '2026-11-15',
        'key_topics': 'Anne Hamilton-Byrne death/identity as recorded; will/codicil (copies); executors Roger Leonard Butcher & Geoffrey John Benjamin Dawes; probate grant of copies 17 Dec 2019; estate inventory/liabilities incl Life For All Creatures Ltd; missing originals sent to England 2012 (affidavit context)',
        'original_source_notes': 'See sources/S017_PROV_9BF05092_probate_Anne_Hamilton-Byrne.md and sources/extracted_text/PROV_9BF05092_* . Scans image-only (57 pp). Series/consignment/unit/item and record-level access unverified; court file 18130/2019 per supplied materials. OCR not independently verified against images.',
        'contradictions_uncertainties': 'Record-level PROV metadata unconfirmed; inventory form discrepancy noted in supplied notes (total gross line) - verify from scan; testamentary/affidavit assertions not independent proof of allegations; copy-probate (originals missing).'
    })
    with open(src_path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader(); w.writerows(rows)
    print('S017_added')
else:
    print('S017_exists')

# 2) primary_document_inventory update DOC_PROV_9BF05092
inv_path = os.path.join(base, 'primary_document_inventory.csv')
with open(inv_path, newline='', encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f))
    fn = list(rows[0].keys())
for row in rows:
    if row['document_id'] == 'DOC_PROV_9BF05092':
        row.update({
            'source_id': 'S017',
            'title': 'Will and Codicil of Anne Hamilton-Byrne (also known as Fiona McDonald) - probate file copies, Supreme Court of Victoria 2019 (PROV 9BF05092; court file notation 18130/2019; VPRS 17379 inferred/unconfirmed)',
            'issuing_authority': 'Public Record Office Victoria / Registrar of Probates, Supreme Court of Victoria (VA 2620)',
            'author': 'Supreme Court of Victoria probate filings (as recorded)',
            'document_type': 'archival_court_probate_record_scans',
            'publication_date': '2019-12-17 (grant date as recorded; file includes 2005-2020 materials)',
            'event_date': '2019-06-13 death; 2019-12-17 probate grant (as recorded)',
            'court_or_agency': 'Supreme Court of Victoria, Probate Jurisdiction',
            'case_number': '18130/2019 (court file notation per supplied materials; PROV item ref unverified)',
            'jurisdiction': 'Victoria, Australia',
            'local_path': 'sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf; sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00002.pdf; sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00003.pdf',
            'extracted_pages': '57 (user-supplied OCR/research text in sources/extracted_text/PROV_9BF05092_*; not independently verified against scans)',
            'extraction_method': 'image-only PDFs; pypdf found no text layer (2026-11-15); user-supplied Tesseract OCR/research notes ingested as text aids',
            'OCR_status': 'user_supplied_unverified',
            'authenticity_status': 'retrieved_digital_scan_copy_PROV_manifest_path_record_metadata_unverified',
            'evidence_classification': 'primary_court_probate_record_copies_pending_visual_verification',
            'associated_entities': 'E002;E026',
            'associated_proceedings': 'PROBATE_VIC_18130_2019',
            'claims_supported': 'CL016;CL017;CL018',
            'outstanding_questions': 'Verify record-level PROV metadata (VPRS/consignment/unit/item, title, access); visually verify key fields/pages (death cert, grant, inventory, codicil signatures, LFAC liability) against scans; resolve inventory total discrepancy noted; assess any property/trust links relevant to PDR013/LP005 context.',
            'retrieval_status': 'retrieved_scans_and_user_ocr_pending_visual_verification'
        })
        break
with open(inv_path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=fn)
    w.writeheader(); w.writerows(rows)
print('doc_updated')

# 3) claims
cl_path = os.path.join(base, 'data', 'claim_source_crossref.csv')
with open(cl_path, newline='', encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f)); fn = list(rows[0].keys())
existing = {r['claim_id'] for r in rows}
new_claims = [
    {'claim_id':'CL016','claim':'Probate materials for Anne Hamilton-Byrne (also known as Fiona McDonald) record death on 13 June 2019 at Wantirna South, Victoria (as stated in motion/death certificate details per supplied copy).','source_id':'S017','page_or_section':'S017 source note; PROV 9BF05092 scans (e.g. death certificate exhibit/originating motion) - user-supplied OCR/notes pending visual verification','supporting_passage':'Supplied research notes/OCR summarize death certificate registration 4819606/2019 and motion details; verify against scanned images.','claim_classification':'primary_record_copies_pending_visual_verification','corroboration':'Single probate file set (copies) as supplied; corroborate with BDM/other records if required.','contradictions':'None identified in supplied materials; record-level metadata unverified.','confidence':'medium (pending visual verification of scan)'},
    {'claim_id':'CL017','claim':'Supreme Court of Victoria granted probate of copies of the will (22 Feb 2005) and codicil (21 Jan 2008) of Anne Hamilton-Byrne on 17 December 2019 (court file notation 18130/2019 as recorded in supplied materials), with executors Roger Leonard Butcher and Geoffrey John Benjamin Dawes appointed by codicil.','source_id':'S017','page_or_section':'S017 source note; PROV 9BF05092 scans (originating motion, codicil, order/grant) - pending visual verification','supporting_passage':'Supplied OCR/notes describe codicil substituting executors and Registrar order/grant dated 17 Dec 2019 limited to copies.','claim_classification':'primary_record_copies_pending_visual_verification','corroboration':'Internal consistency across supplied motion/codicil/order/grant summaries; verify signatures/dates on scans.','contradictions':'Originals reported missing per affidavits; grant qualified accordingly.','confidence':'medium (pending visual verification)'},
    {'claim_id':'CL018','claim':'2019 probate inventory (as recorded in supplied copies) lists Victorian personal estate items and liabilities including an amount owing to Life For All Creatures Ltd; testamentary documents include bequests/references involving Life for all Creatures entities/trusts.','source_id':'S017','page_or_section':'S017 source note; PROV 9BF05092 inventory and will/codicil copies - pending visual verification','supporting_passage':'Supplied notes summarize inventory figures (incl. LFAC liability) and will clauses benefiting LFAC; figures/wording must be verified against scans and inventory discrepancy noted.','claim_classification':'primary_record_copies_pending_visual_verification','corroboration':'Relates to existing entity E026 (LFAC) named in Creese matter (S014) - distinct evidentiary contexts (estate/probate vs civil settlement).','contradictions':'Supplied notes flag possible inventory total/form discrepancy; testamentary intent/assertions not proof of control or wrongdoing.','confidence':'medium (pending visual verification)'}
]
for c in new_claims:
    if c['claim_id'] not in existing:
        rows.append(c)
with open(cl_path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=fn); w.writeheader(); w.writerows(rows)
print('claims_updated')

# 4) timeline events
tl_path = os.path.join(base, 'data', 'timeline_events.csv')
with open(tl_path, newline='', encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f)); fn = list(rows[0].keys())
existing = {r['event_id'] for r in rows}
new_events = [
    {'event_id':'EV019','date':'2019-06-13','date_precision':'day','title':'Death of Anne Hamilton-Byrne recorded in Victorian probate materials (as stated)','description':'Supreme Court of Victoria probate file materials (copies) for Anne Hamilton-Byrne (also known as Fiona McDonald) record death on 13 June 2019 at Wantirna South, Victoria (details as stated in motion/death certificate exhibit per supplied OCR/notes). Pending visual verification against scanned record.','location':'Wantirna South, Victoria','actors_entity_ids':'E002','event_type':'death_record','status_basis':'primary_record_copies_pending_visual_verification','source_ids':'S017','notes':'Verify DOB/place/registration details from scan; record-level PROV metadata unverified (archive 9BF05092, court file notation 18130/2019).'},
    {'event_id':'EV020','date':'2019-12-17','date_precision':'day','title':'Probate of copies granted for will/codicil of Anne Hamilton-Byrne (Supreme Court of Victoria)','description':'Registrar granted probate of copies of 2005 will and 2008 codicil of Anne Hamilton-Byrne (file 18130/2019 as recorded), appointing Roger Leonard Butcher and Geoffrey John Benjamin Dawes as executors/trustees per codicil; grant qualified regarding originals/authentic copies as described in supplied materials. Estate inventory/liabilities recorded in file (incl. LFAC reference) pending visual verification.','location':'Supreme Court of Victoria, Melbourne','actors_entity_ids':'E002;E026','event_type':'probate_grant','status_basis':'primary_record_copies_pending_visual_verification','source_ids':'S017','notes':'VPRS 17379 inferred/unconfirmed; originals reported missing per affidavits in file. Inventory figures/discrepancy and specific bequests require scan verification; do not treat as proof of wrongdoing or full asset control.'}
]
for e in new_events:
    if e['event_id'] not in existing:
        rows.append(e)
with open(tl_path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=fn); w.writeheader(); w.writerows(rows)
print('timeline_updated')

# 5) relationships (documented links from probate record, limited)
rel_path = os.path.join(base, 'data', 'relationships.csv')
with open(rel_path, newline='', encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f)); fn = list(rows[0].keys())
existing = {r['rel_id'] for r in rows}
new_rels = [
    {'rel_id':'R026','from_entity_id':'E002','to_entity_id':'E026','relationship_type':'testamentary_reference_and_recorded_liability_context (probate 2019, as recorded)','start_date':'2005-02-22','end_date':'2019-12-17','description':'2005 will/2008 codicil copies and 2019 probate inventory (as recorded in supplied PROV file copies) include bequests/references involving Life for all Creatures entities and a recorded estate liability to Life For All Creatures Ltd. Relationship is documentary/estate-context only; does not establish operational control, asset ownership beyond stated terms, or findings of wrongdoing.','status_basis':'primary_record_copies_pending_visual_verification','source_ids':'S017','notes':'Distinct from R023/R024 (Creese civil settlement context, S014). Verify clause wording, amounts, and entity identity against scans; VPRS/record metadata unverified.'}
]
for r in new_rels:
    if r['rel_id'] not in existing:
        rows.append(r)
with open(rel_path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=fn); w.writeheader(); w.writerows(rows)
print('relationships_updated')

# 6) entities E002 update (add death/alias info conservatively) and E026 note
ent_path = os.path.join(base, 'data', 'entities.csv')
with open(ent_path, newline='', encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f)); fn = list(rows[0].keys())
for row in rows:
    if row['entity_id'] == 'E002':
        if 'Fiona McDonald' not in row.get('aliases',''):
            row['aliases'] = (row.get('aliases','') + '; also known as Fiona McDonald (per S017 probate record, as recorded)').strip('; ')
        # add death note to summary without removing prior content
        if 'd. 13 Jun 2019' not in row.get('summary',''):
            row['summary'] = row['summary'] + ' Death recorded as 13 Jun 2019 Wantirna South VIC in 2019 probate materials (S017, pending visual verification).'
        if 'S017' not in row.get('source_ids',''):
            row['source_ids'] = row['source_ids'] + ';S017'
        row['last_reviewed'] = '2026-11-15'
    if row['entity_id'] == 'E026':
        if 'S017' not in row.get('source_ids',''):
            row['source_ids'] = row['source_ids'] + ';S017'
        if 'probate' not in row.get('summary','').lower():
            row['summary'] = row['summary'] + ' Referenced in 2019 probate inventory/will-codicil copies of Anne Hamilton-Byrne as recorded liability/beneficiary context (S017, pending visual verification); distinct from Creese settlement role.'
        row['last_reviewed'] = '2026-11-15'
with open(ent_path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=fn); w.writeheader(); w.writerows(rows)
print('entities_updated')

# 7) PDR013 note touch
pdr_path = os.path.join(base, 'data', 'primary_document_requests.csv')
with open(pdr_path, newline='', encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f)); fn = list(rows[0].keys())
for row in rows:
    if row['pdr_id'] == 'PDR013':
        note = row.get('notes','')
        add = ' S017 probate file (copies, 2019) adds recorded LFAC references/liability and property/trust mentions in will/codicil/inventory context (pending visual verification); may inform targeted property/corporate/trust searches but does not replace primary title/corporate records.'
        if 'S017' not in note:
            row['notes'] = (note + add).strip()
        if 'S017' not in row.get('related_sources',''):
            row['related_sources'] = row['related_sources'] + ';S017'
with open(pdr_path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=fn); w.writeheader(); w.writerows(rows)
print('pdr_updated')

print('done')
