import csv, json, os
from collections import defaultdict

base = r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
today = "2026-11-15"

def read_csv(p):
    path = os.path.join(base,p)
    if not os.path.exists(path): return []
    with open(path, newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def write_csv(p, rows, fieldnames):
    path = os.path.join(base,p)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k,'') for k in fieldnames})

# Load
legal = read_csv('data/legal_proceedings.csv')
pros = read_csv('data/prosecution_gaps.csv')
surv = read_csv('data/survivor_testimony_register.csv')
inst = read_csv('data/institutional_actions.csv')
entities = read_csv('data/master_entity_register.csv')
rels = read_csv('data/relationships.csv')
timeline = read_csv('data/timeline_events.csv')
claims = read_csv('data/claim_source_crossref.csv')
pdrs = read_csv('data/primary_document_requests.csv')
gaps = read_csv('data/evidence_gaps.csv')
research_rank = read_csv('data/research_gap_ranking.csv')
leadq = read_csv('data/lead_discovery_queue.csv')
sources = read_csv('sources/source_registry.csv')

# 4 Criminal proceedings
phase5_cp = []
for r in legal:
    et = r.get('event_type') or ''
    vo = (r.get('verdict_or_outcome') or '').lower()
    if r.get('record_id') in ['LP001','LP002']:
        coa = 'Extradition-stage bail/ruling findings as stated in captured opinion; not an AU criminal conviction'
    elif r.get('record_id')=='LP005':
        coa = 'Civil settlement approved; no merits adjudication; no admission of liability'
    elif 'conviction' in vo or 'guilty' in vo or 'fine' in vo:
        coa = 'Reported conviction/plea outcome pending primary AU court record' if r.get('verification_status','').startswith('report') else 'As recorded (verify primary record)'
    elif 'unknown' in vo:
        coa = 'Outcome unknown / not established in workspace'
    else:
        coa = 'Not established as conviction/acquittal in workspace; see recorded outcome'
    phase5_cp.append({
        'proceeding_id': r.get('record_id',''),
        'defendant': r.get('subject',''),
        'defendant_entity_id': r.get('subject_id',''),
        'exact_charge': r.get('charges_or_claims',''),
        'date_charged': r.get('date','') if ('charge' in et or 'prosecut' in et or '1993-08-31' in (r.get('date') or '')) else '',
        'date_or_period': r.get('date',''),
        'date_precision': r.get('date_precision',''),
        'court': r.get('court_or_body',''),
        'case_reference': r.get('case_number',''),
        'plea': r.get('plea_or_response',''),
        'trial_outcome': r.get('verdict_or_outcome',''),
        'conviction_or_acquittal': coa,
        'sentence': r.get('sentence_or_penalty',''),
        'appeal': r.get('appeals_or_subsequent',''),
        'subsequent_proceedings': r.get('appeals_or_subsequent',''),
        'official_source': r.get('source_ids',''),
        'confidence': r.get('verification_status',''),
        'evidence_classification': r.get('evidence_classification',''),
        'category_note': ('Civil claim/settlement context' if 'civil' in et else 'Criminal/extradition/investigation context'),
        'unresolved_questions': r.get('outstanding_questions','')
    })
cp_fields=['proceeding_id','defendant','defendant_entity_id','exact_charge','date_charged','date_or_period','date_precision','court','case_reference','plea','trial_outcome','conviction_or_acquittal','sentence','appeal','subsequent_proceedings','official_source','confidence','evidence_classification','category_note','unresolved_questions']
write_csv('data/phase5_criminal_proceedings.csv', phase5_cp, cp_fields)

cross=[]
for r in legal:
    rid=r.get('record_id','')
    if rid in ['LP001','LP002']: ot='extradition_ruling'
    elif rid in ['LP003','LP004']: ot='reported_conviction_document_offence_au_unverified'
    elif rid=='LP005': ot='civil_settlement_approved_no_merits_finding'
    elif rid=='LP006': ot='civil_claim_filing_outcome_unknown'
    elif rid in ['LP007','LP008']: ot='reported_civil_settlement_or_compensation_unverified'
    elif rid in ['LP009','LP010','LP011','LP012']: ot='reported_welfare_fraud_conviction_unverified'
    elif rid=='LP013': ot='reported_charge_testimony_outcome_unknown'
    else: ot='other'
    cross.append({
        'crossref_id':'XREF-'+rid,'proceeding_id':rid,'subject':r.get('subject',''),'subject_id':r.get('subject_id',''),
        'allegation_or_charge_basis':r.get('charges_or_claims',''),'recorded_outcome':r.get('verdict_or_outcome',''),
        'outcome_type':ot,'source_ids':r.get('source_ids',''),'verification_status':r.get('verification_status',''),
        'distinction_note':('Extradition-stage only; not AU conviction.' if rid in ['LP001','LP002'] else 'No admission of liability; allegations not adjudicated on merits.' if rid=='LP005' else 'Reported outcome; primary AU record not obtained in workspace.' if r.get('verification_status','').startswith('report') else 'See evidence classification.')
    })
for g in pros:
    cross.append({
        'crossref_id':'XREF-'+g.get('record_id',''),'proceeding_id':'','subject':g.get('subject',''),'subject_id':g.get('subject_id',''),
        'allegation_or_charge_basis':g.get('alleged_or_reported_conduct',''),'recorded_outcome':g.get('documented_explanations',''),
        'outcome_type':g.get('gap_type',''),'source_ids':g.get('source_ids',''),'verification_status':g.get('verification_status',''),
        'distinction_note':f"Investigated={g.get('investigated','')}; Charged={g.get('charged','')}; Prosecuted to verdict={g.get('prosecuted_to_verdict','')}; Judicially tested={g.get('judicially_tested','')}"
    })
x_fields=['crossref_id','proceeding_id','subject','subject_id','allegation_or_charge_basis','recorded_outcome','outcome_type','source_ids','verification_status','distinction_note']
write_csv('data/phase5_legal_outcome_crossref.csv', cross, x_fields)

# 5 Survivor testimony index
st_rows=[]
for r in surv:
    st_rows.append({
        'testimony_id': r.get('testimony_id',''),
        'publication_or_interview': r.get('source_type',''),
        'source_id': r.get('source_id',''),
        'author_or_speaker': r.get('public_identifier',''),
        'publication_date': r.get('date_or_period',''),
        'relevant_historical_period': r.get('date_or_period',''),
        'events_described': r.get('topics_non_graphic',''),
        'direct_experience': 'Yes (public first-person account)' if r.get('testimony_id')=='T001' else 'Testimony/reporting context (see source)',
        'independently_corroborated': r.get('corroboration_notes',''),
        'appears_in_court_records': r.get('court_or_official_findings_relevance',''),
        'court_findings_relevant': r.get('court_or_official_findings_relevance',''),
        'conflicts_with_other_records': r.get('contradictions_uncertainty',''),
        'limitations': (r.get('privacy_note','') + ' | Non-graphic summary; testimony not equivalent to adjudicated finding.').strip(' |'),
        'themes': r.get('allegations_or_experiences_summary','')
    })
st_rows.extend([
    {'testimony_id':'T005','publication_or_interview':'Documentary/press materials (secondary reference)','source_id':'S006;S012','author_or_speaker':'Various former members/participants (as represented; not individually enumerated)','publication_date':'2016-2018','relevant_historical_period':'1960s-1990s (reported)','events_described':'Group life, alleged control/abuse, raid, investigations (reported representations)','direct_experience':'Reported for participants; not individually verified in workspace','independently_corroborated':'Partial consistency with other public sources; specifics require primary records','appears_in_court_records':'Unknown/not established','court_findings_relevant':'None established from this index entry','conflicts_with_other_records':'Date/site/detail variations possible (C001-C002)','limitations':'Secondary/promotional/journalistic representations; no identities/details extracted; not adjudicated fact.','themes':'Coercive control, upbringing, institutional responses (reported)'},
    {'testimony_id':'T006','publication_or_interview':'Academic discussion of insider testimony (secondary)','source_id':'S002','author_or_speaker':'Insider authors discussed in academic article (not reproduced here)','publication_date':'2025 (article)','relevant_historical_period':'various','events_described':'Believer/insider perspectives on group life and leadership (as analyzed)','direct_experience':'As claimed by discussed authors; not independently verified','independently_corroborated':'Requires reading cited works and corroborating records','appears_in_court_records':'Unknown','court_findings_relevant':'None established','conflicts_with_other_records':'Perspective-dependent','limitations':'Index entry only; not assessed for accuracy.','themes':'Insider belief, group identity, historical narrative'}
])
st_fields=['testimony_id','publication_or_interview','source_id','author_or_speaker','publication_date','relevant_historical_period','events_described','direct_experience','independently_corroborated','appears_in_court_records','court_findings_relevant','conflicts_with_other_records','limitations','themes']
write_csv('data/phase5_survivor_testimony_index.csv', st_rows, st_fields)

# 6 Institutional interactions & decision timeline
ii_rows=[]; dt_rows=[]
for r in inst:
    ii_rows.append({
        'interaction_id': r.get('record_id',''),
        'institution': r.get('institution',''),
        'relevant_individual_or_department': r.get('subject',''),
        'date_or_period': r.get('date',''),
        'date_precision': r.get('date_precision',''),
        'nature_of_connection': r.get('action_type','') + ': ' + r.get('action_or_event',''),
        'supporting_document_source_ids': r.get('source_ids',''),
        'independently_verified': 'Partial/No - see verification_status (' + r.get('verification_status','') + ')',
        'documented_knowledge_of_allegations': r.get('what_known',''),
        'action_taken': r.get('action_taken',''),
        'official_explanation_exists': r.get('documented_explanations','') if r.get('record_id') in pros else r.get('action_not_taken_if_established',''),
        'what_remains_unknown': r.get('outstanding_questions',''),
        'evidence_classification': r.get('evidence_classification','')
    })
    dt_rows.append({
        'event_id': r.get('record_id',''),
        'date_or_period': r.get('date',''),
        'institution': r.get('institution',''),
        'decision_or_action': r.get('action_or_event',''),
        'action_taken': r.get('action_taken',''),
        'action_not_taken_or_unknown': r.get('action_not_taken_if_established',''),
        'source_ids': r.get('source_ids',''),
        'verification_status': r.get('verification_status',''),
        'notes': r.get('outstanding_questions','')
    })
ii_fields=['interaction_id','institution','relevant_individual_or_department','date_or_period','date_precision','nature_of_connection','supporting_document_source_ids','independently_verified','documented_knowledge_of_allegations','action_taken','official_explanation_exists','what_remains_unknown','evidence_classification']
dt_fields=['event_id','date_or_period','institution','decision_or_action','action_taken','action_not_taken_or_unknown','source_ids','verification_status','notes']
write_csv('data/phase5_institutional_interactions.csv', ii_rows, ii_fields)
write_csv('data/phase5_institutional_decision_timeline.csv', dt_rows, dt_fields)

# 7 Property/financial/estate
prop_rows=[
 {'record_id':'PR001','record_type':'Property/civil vesting dispute (Ferny Creek land)','subject_entities':'E009;E014;E002 (context)','date':'1998-11-25 (judgment)','description':'Kibby v Santiniketan Park Association Inc [1998] VSC 148 concerned vesting/title of Ferny Creek land; court found no unincorporated association existed at 1968 transfer/registration for vesting purposes claimed and declared Santiniketan Park Association Inc not entitled to be recorded as proprietor. Historical background recited in judgment.','source_ids':'S016','verification_status':'Verified primary court judgment (scope limited)','notes':'Civil property/vesting findings only; not proof of broader control/wrongdoing.'},
 {'record_id':'PR002','record_type':'Property transfers referenced in probate/civil context','subject_entities':'E002;E026','date':'2010 transfers referenced; 2005-2019 testamentary/probate context (S017 pending visual verification)','description':'Creese proceedings and S017 materials (as recorded/supplied) reference Olinda properties and transfers to/benefit involving Life For All Creatures Ltd; S017 will/codicil copies describe dispositions and estate inventory/liabilities including LFAC. Specific terms/figures pending visual verification of scans and primary title/corporate records.','source_ids':'S014;S017','verification_status':'S014 terms verified in retrieved primary docs (settlement context); S017 pending visual verification','notes':'Testamentary/affidavit assertions not independent proof of control or wrongdoing; obtain title/corporate records (PDR013).'},
 {'record_id':'PR003','record_type':'Property/location lead (unverified)','subject_entities':'E001;E009;L001','date':'1968 onward (reported)','description':'Santiniketan (Ferny Creek), Kai Lama/Uptop (Lake Eildon) and other properties referenced in secondary sources; ownership/control/transfer history not fully documented by primary records in workspace.','source_ids':'S002;S008;S011;S016','verification_status':'Unverified/partially evidenced (S016 provides limited Ferny Creek history within case scope)','notes':'Requires land title, council, and archival records.'}
]
fin_rows=[
 {'relationship_id':'FR001','from_entity':'E002 / estate context','to_entity':'E026 Life For All Creatures Ltd','relationship_type':'Recorded liability and testamentary beneficiary/reference context (S017, as transcribed/pending visual verification); defendant in Creese civil settlement context (S014)','date_or_period':'2005-2022','evidence_basis':'2019 probate inventory/will-codicil copies (S017, pending visual verification); Creese [2022] VSC 153 and notices (S014)','source_ids':'S014;S017','verification_status':'Partially verified (S014 primary docs) / pending visual verification (S017)','notes':'Documentary/estate/civil-proceeding context only; no inference of hidden control, payments, or wrongdoing beyond stated records.'},
 {'relationship_id':'FR002','from_entity':'Reported welfare/social security benefits','to_entity':'E016;E017;E018;E019','relationship_type':'Reported welfare-fraud convictions (amounts/periods reported; primary court records not obtained)','date_or_period':'1978-1988 (reported offending periods)','evidence_basis':'Secondary reporting/compilations','source_ids':'S008;S014','verification_status':'Reported/unverified by primary AU records (PDR004)','notes':'Do not treat as independently established finding without court records.'},
 {'relationship_id':'FR003','from_entity':'Settlement payment','to_entity':'Creese group proceeding parties/group members (as ordered)','relationship_type':'Civil settlement sum AUD $600,000 inclusive of legal costs (no admission of liability)','date_or_period':'2021 agreement / 2022 approval','evidence_basis':'[2022] VSC 153 and notices','source_ids':'S014','verification_status':'Verified by retrieved primary court documents','notes':'Distribution as ordered; not a finding on merits.'}
]
estate_rows=[
 {'item_id':'ES001','category':'S017 probate status','description':'Application for probate of copies of 2005 will and 2008 codicil; originals reported missing (sent to England 2012 for handwriting comparison, not located per supplied affidavits). Grant/order dated 17 Dec 2019 (as recorded) with limitation wording pending visual verification.','amount_or_value':'N/A','source_ids':'S017','page_refs':'G01,G32-G34,G36-G37,G55,G56 (guide-based; NOT visually verified)','verification_status':'NOT VERIFIED against scans','notes':'Do not infer forgery/concealment/criminal conduct from missing originals.'},
 {'item_id':'ES002','category':'Deceased identity/date (as recorded)','description':'Anne Hamilton-Byrne (also known as Fiona McDonald), death recorded 13 Jun 2019 Wantirna South VIC (per supplied probate materials).','amount_or_value':'N/A','source_ids':'S017','page_refs':'G01,G44 (guide-based; NOT visually verified)','verification_status':'NOT VERIFIED against scans (CL016 pending)','notes':'Corroborate with BDM records if required.'},
 {'item_id':'ES003','category':'Executors/trustees (as recorded)','description':'Codicil (21 Jan 2008) substitutes Roger Leonard Butcher and Geoffrey John Benjamin Dawes as executors/trustees (replacing earlier appointees in 2005 will clause 2, per supplied summaries).','amount_or_value':'N/A','source_ids':'S017','page_refs':'G08,G26,G53,G55,G56 (guide-based; NOT visually verified)','verification_status':'NOT VERIFIED against scans (CL017 pending)','notes':'Verify names/addresses/signatures on scans.'},
 {'item_id':'ES004','category':'Inventory (transcribed, unverified)','description':'Personal estate in Victoria listed (bank, jewellery, items, RAD) total $259,319.35; liabilities incl. Seutika Pharmacy $142.42 and Life For All Creatures Ltd $42,566.92 (total $42,709.34); real estate in VIC nil; assets outside VIC nil. "TOTAL GROSS VALUE $0.00" inconsistency flagged in supplied notes.','amount_or_value':'Components as transcribed: $259,319.35 personal / $42,709.34 liabilities; arithmetic difference $216,610.01 (calculated, not certified)','source_ids':'S017','page_refs':'G45,G46 (guide-based; NOT visually verified)','verification_status':'PARTIALLY VERIFIED (arithmetic on transcribed figures only); values/lines NOT VERIFIED against scans','notes':'Distinguish estate liabilities/assets from personal wealth/control; sensitive identifiers must not be republished.'},
 {'item_id':'ES005','category':'Beneficiaries/dispositions (as summarized, unverified)','description':'Will/codicil copies reference dispositions involving properties and Life for all Creatures entities/trusts and named individuals (per supplied notes). Clause 10 reported struck/obscured in supplied notes.','amount_or_value':'Various (see S017 notes)','source_ids':'S017','page_refs':'G08-G12,G17-G21,G26,G47-G51,G53 (guide-based; NOT visually verified)','verification_status':'NOT VERIFIED','notes':'Testamentary dispositions are not proof of broader allegations or asset control beyond document terms.'}
]
write_csv('data/phase5_property_records.csv', prop_rows, ['record_id','record_type','subject_entities','date','description','source_ids','verification_status','notes'])
write_csv('data/phase5_financial_relationships.csv', fin_rows, ['relationship_id','from_entity','to_entity','relationship_type','date_or_period','evidence_basis','source_ids','verification_status','notes'])
write_csv('data/phase5_estate_analysis.csv', estate_rows, ['item_id','category','description','amount_or_value','source_ids','page_refs','verification_status','notes'])

# 8 Network claims (Freemasonry etc.) - evidence-based: none documented
net_rows=[
 {'claim_id':'NC001','exact_person_or_organisation':'Unknown / no specific person identified in workspace records','claimed_relationship':'Alleged Freemasonry or other network connection to The Family/Anne Hamilton-Byrne (general speculation)','earliest_available_source':'Not identified in verified workspace sources','source_ids':'','independently_verified':'No','contradictory_evidence':'No evidence located supporting a specific documented Masonic or coordinated external network connection in reviewed records','confidence_rating':'Unsubstantiated / not evidenced in workspace','notes':'No claim recorded as fact. Shared membership, social proximity, symbols, or unverified online claims are not treated as proof. Any future specific claim must meet evidence requirements (person/org, relationship, earliest source, independent verification).'},
 {'claim_id':'NC002','exact_person_or_organisation':'The Family and external institutions/professionals (general)','claimed_relationship':'Broad coordinated conspiracy/control of institutions','earliest_available_source':'Not established as evidenced claim','source_ids':'S005;S008;S011 (contextual references to professionals/members in society - not proof of conspiracy)','independently_verified':'No','contradictory_evidence':'Available records show documented contacts/allegations in specific contexts but no verified evidence of a statewide coordinated conspiracy in workspace','confidence_rating':'Unsubstantiated','notes':'Distinguish documented relationships (see phase5 relationship/institutional datasets) from speculative conspiracy claims.'}
]
write_csv('data/phase5_network_claims.csv', net_rows, ['claim_id','exact_person_or_organisation','claimed_relationship','earliest_available_source','source_ids','independently_verified','contradictory_evidence','confidence_rating','notes'])

# 10 Archival search log
search_rows=[
 {'search_date':'2026-11-15','database_or_source':'Web search (general/news/legal mirrors)','search_terms':'Hamilton-Byrne 1994 County Court sentencing details case number; Peter Kibby solicitor perjury discipline outcome; Whitaker MacLellan Travellyn Buchanan welfare fraud court records Victoria; Crawford v Hamilton-Byrne outcome; Newhaven 1975 death 1992 inquest','relevant_results':'Secondary compilations/reporting (Wikipedia, Bound by Fear, press kit timelines, media summaries) repeating known reported outcomes','sources_opened':'Various web results; AustLII/registry/catalogue pages limited/blocked in-session (403/JS)','relevant_documents_recovered':'None (no new primary AU court judgments/case numbers/sentencing remarks/disciplinary entries/inquest findings)','unsuccessful_searches':'Primary AU criminal/welfare-fraud/Kibby/Crawford/inquest records not located as retrievable public documents','access_restrictions':'AustLII 403 via automation; JS-rendered catalogue pages; some mirrors blocked/unavailable; PACER/official registries not accessed','classification':'Not located in accessible web sources / access restricted'},
 {'search_date':'2026-11-15','database_or_source':'PROV (web)','search_terms':'ACA29A0F-1127-11F1-8856-01FFF508396A; 9BF05092-FB6C-11EC-82E6-BB1C24F89678','relevant_results':'9BF05092 scans provided by user and ingested (S017). ACA29A0F page JS-rendered, no metadata exposed.','sources_opened':'PROV archive pages','relevant_documents_recovered':'S017 probate file scan set (3 PDFs) and user-supplied OCR/notes','unsuccessful_searches':'ACA29A0F metadata/content not retrievable without user-supplied details/file','access_restrictions':'JS-rendered pages; record-level metadata not machine-readable in-session','classification':'S017 partially obtained (visual verification pending); ACA29A0F not located/not digitised details unavailable in-session'},
 {'search_date':'2026-11-15','database_or_source':'Trove/newspaper-oriented leads (attempted)','search_terms':'Hamilton-Byrne welfare fraud convictions; Kibby perjury; Newhaven inquest','relevant_results':'No retrievable primary records captured in-session','sources_opened':'Search results/leads as available','relevant_documents_recovered':'None','unsuccessful_searches':'Contemporaneous primary court/inquest reports not retrieved','access_restrictions':'Not fully accessible/retrievable in-session','classification':'Not located / not digitised or not indexed in accessible form (unknown)'},
 {'search_date':'Prior to 2026-11-15 (recorded in progress)','database_or_source':'AustLII, VicSC, CourtListener, Leagle, Justia, Casetext, Plainsite, Jade (attempts)','search_terms':'Hamilton-Byrne extradition; Creese v Life For All Creatures; Kibby v Santiniketan Park Association','relevant_results':'S009 text captured from mirror; S014 primary PDFs obtained; S016 obtained (user-supplied/AustLII text context)','sources_opened':'Multiple legal sources','relevant_documents_recovered':'S009 captured text, S014 PDFs/extracts, S016 judgment text/PDF/RTF','unsuccessful_searches':'Official PACER copy of S009 not obtained; Creese pleadings/full standalone agreement not saved','access_restrictions':'Some sites 403/blocked/unavailable','classification':'Partially recovered'}
]
write_csv('data/phase5_archival_search_log.csv', search_rows, ['search_date','database_or_source','search_terms','relevant_results','sources_opened','relevant_documents_recovered','unsuccessful_searches','access_restrictions','classification'])

# 11 Reconciled timeline
with open(os.path.join(base,'data','master_timeline.json'), encoding='utf-8-sig') as f:
    mt = json.load(f)
recon_events=[]
for e in mt.get('events',[]):
    recon_events.append({
        'event_id': e.get('event_id',''),
        'date_or_range': e.get('date',''),
        'date_precision': e.get('date_precision',''),
        'description': e.get('title','') + ' - ' + e.get('description',''),
        'supporting_sources': e.get('source_ids',''),
        'source_quality': e.get('status_basis',''),
        'confidence': 'Pending primary verification' if 'reported' in (e.get('status_basis') or '') or 'lead' in (e.get('status_basis') or '') or 'pending' in (e.get('status_basis') or '') else 'As per source basis',
        'conflicting_dates': 'See C001/C002/C004 where applicable' if e.get('event_id') in ['EV005','EV010','EV011','EV019','EV020'] else '',
        'notes': e.get('notes','')
    })
with open(os.path.join(base,'data','phase5_reconciled_timeline.json'),'w',encoding='utf-8') as f:
    json.dump({'generated':today,'events':recon_events,'contradictions_reference':'notes/contradictions.md (C001-C008)'}, f, indent=2, ensure_ascii=False)

# 12 Entity/relationship reconciliation
ent_rows=[]
for e in entities:
    ent_rows.append({
        'entity_id': e.get('entity_id',''),
        'canonical_name': e.get('name',''),
        'entity_type': e.get('entity_type',''),
        'aliases': e.get('aliases',''),
        'duplicate_or_match_notes': 'No confirmed duplicates merged; preserve ID. Review aliases/name variants during primary-record verification.',
        'relationships_summary': 'See data/phase5_relationship_reconciliation.csv and master registers',
        'verification_status': e.get('verification_status','') or e.get('status_basis','') or 'as recorded',
        'source_ids': e.get('source_ids',''),
        'notes': e.get('notes','')
    })
write_csv('data/phase5_entity_reconciliation.csv', ent_rows, ['entity_id','canonical_name','entity_type','aliases','duplicate_or_match_notes','relationships_summary','verification_status','source_ids','notes'])

def rel_cat(r):
    sb=(r.get('status_basis') or '').lower()
    if 'primary_court' in sb or 'judgment' in sb: return 'Court-documented'
    if 'primary_record' in sb or 'official' in sb: return 'Officially recorded'
    if 'reported' in sb or 'secondary' in sb: return 'Independently reported (secondary) / reported'
    if 'alleg' in sb: return 'Alleged'
    if 'inferred' in sb: return 'Inferred'
    if 'disputed' in sb: return 'Disputed'
    if 'pending' in sb: return 'Documented in record copies pending verification'
    return 'Directly documented / as recorded (review basis)'

rel_rows=[]
for r in rels:
    rel_rows.append({
        'relationship_id': r.get('rel_id',''),
        'source_entity': r.get('from_entity_id',''),
        'target_entity': r.get('to_entity_id',''),
        'relationship_type': r.get('relationship_type',''),
        'date_range': (r.get('start_date','') or '') + ' to ' + (r.get('end_date','') or ''),
        'source_ids': r.get('source_ids',''),
        'confidence': r.get('status_basis',''),
        'evidence_description': r.get('description',''),
        'verification_status': rel_cat(r),
        'notes': r.get('notes','')
    })
write_csv('data/phase5_relationship_reconciliation.csv', rel_rows, ['relationship_id','source_entity','target_entity','relationship_type','date_range','source_ids','confidence','evidence_description','verification_status','notes'])

graph={'generated':today,'nodes':[{'id':e.get('entity_id'),'name':e.get('name'),'type':e.get('entity_type'),'aliases':e.get('aliases'),'verification':e.get('verification_status','')} for e in entities],'edges':[{'id':r['relationship_id'],'source':r['source_entity'],'target':r['target_entity'],'type':r['relationship_type'],'verification_category':r['verification_status'],'source_ids':r['source_ids']} for r in rel_rows]}
with open(os.path.join(base,'data','phase5_network_graph.json'),'w',encoding='utf-8') as f:
    json.dump(graph,f,indent=2,ensure_ascii=False)

# 13 Research gap rankings (Phase 5)
# start from existing research_gap_ranking and PDRs
rg_rows=[]
# include existing ranked gaps
for r in research_rank:
    rg_rows.append({
        'gap_id': r.get('gap_id') or r.get('id') or '',
        'question': r.get('question') or r.get('description') or r.get('gap',''),
        'why_it_matters': r.get('why_it_matters') or r.get('impact') or r.get('rationale',''),
        'currently_known': r.get('currently_known') or r.get('current_evidence') or '',
        'evidence_missing': r.get('evidence_missing') or r.get('missing_evidence') or '',
        'where_evidence_might_exist': r.get('where_evidence_might_exist') or r.get('custodian') or '',
        'publicly_accessible': r.get('publicly_accessible') or r.get('access') or 'Unknown/partial',
        'recommended_lawful_retrieval_route': r.get('recommended_route') or r.get('next_action') or '',
        'confidence_in_lead': r.get('confidence') or r.get('priority') or '',
        'priority_score_or_rank': r.get('rank') or r.get('priority_score') or r.get('priority') or '',
        'scoring_notes': r.get('scoring_notes') or 'Derived from prior Phase 4 ranking; review against Phase 5 criteria.'
    })
# ensure key PDRs present
pdr_map={ (p.get('request_id') or p.get('pdr_id') or ''): p for p in pdrs }
key_pdrs=['PDR001','PDR003','PDR004','PDR005','PDR006','PDR007','PDR008','PDR009','PDR010','PDR011','PDR013']
existing_ids=set(r.get('gap_id','') for r in rg_rows)
for pid in key_pdrs:
    if pid in existing_ids: continue
    p=pdr_map.get(pid,{})
    if not p: continue
    rg_rows.append({
        'gap_id': pid,
        'question': f"Obtain/verify: {p.get('document_type','')} - {p.get('description','')}",
        'why_it_matters': p.get('reason_needed',''),
        'currently_known': p.get('notes','') or p.get('status',''),
        'evidence_missing': p.get('description',''),
        'where_evidence_might_exist': p.get('custodian_or_repository',''),
        'publicly_accessible': 'Possibly via court/registry/archive/FOI where eligible; some records restricted',
        'recommended_lawful_retrieval_route': p.get('retrieval_instructions',''),
        'confidence_in_lead': 'High that records exist/existed; access uncertain',
        'priority_score_or_rank': p.get('priority',''),
        'scoring_notes': 'Phase 5 priority PDR; scored qualitatively (historical importance/accountability high, access difficulty variable).'
    })
# add S017 visual verification gap
if 'S017-VV' not in existing_ids:
    rg_rows.append({
        'gap_id':'S017-VV','question':'Visually verify PROV 9BF05092 probate scans (57 pages) against OCR/notes and confirm grant limitation wording, inventory lines, names, signatures, dates.',
        'why_it_matters':'Promotes CL016-CL018/EV019-EV020/R026 and estate facts from pending to verified with page-cited evidence; resolves D001-D008.',
        'currently_known':'Scans and user-supplied OCR/notes ingested; forensic register created; no visual verification possible in-session.',
        'evidence_missing':'Human/vision review of extracted page images or rescans with tooling; confirmed court foliation and exact text.',
        'where_evidence_might_exist':'sources/extracted_text/S017_page_images/G01-G57.jpg and originals in sources/originals/',
        'publicly_accessible':'Yes (workspace-held copies)',
        'recommended_lawful_retrieval_route':'Manual visual review by researcher/adult supervisor; record page-cited corrections.',
        'confidence_in_lead':'High',
        'priority_score_or_rank':'High',
        'scoring_notes':'High importance for probate/estate reconstruction; high likelihood if reviewed; low external access barrier.'
    })

rg_fields=['gap_id','question','why_it_matters','currently_known','evidence_missing','where_evidence_might_exist','publicly_accessible','recommended_lawful_retrieval_route','confidence_in_lead','priority_score_or_rank','scoring_notes']
write_csv('data/phase5_research_gap_rankings.csv', rg_rows, rg_fields)

print('datasets_done')
