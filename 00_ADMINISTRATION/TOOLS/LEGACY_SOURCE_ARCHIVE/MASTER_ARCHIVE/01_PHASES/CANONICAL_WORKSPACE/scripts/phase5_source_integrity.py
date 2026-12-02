import csv, json, os

base = r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
today = "2026-11-15"

def read_csv(path):
    with open(path, newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

sources = read_csv(os.path.join(base,'sources','source_registry.csv'))
pdi = read_csv(os.path.join(base,'primary_document_inventory.csv'))
claims = read_csv(os.path.join(base,'data','claim_source_crossref.csv'))

claims_by_src = {}
for c in claims:
    claims_by_src.setdefault(c.get('source_id',''), []).append(c.get('claim_id',''))

pdi_by_src = {}
for d in pdi:
    pdi_by_src.setdefault(d.get('source_id',''), []).append(d)

def classify_source(s):
    sid=s['id']; stype=(s.get('type') or '').lower()
    if sid in ['S009','S014','S016','S017']:
        return 'A - Primary evidence (court/archival record; with noted capture/verification limitations)'
    if 'parliamentary_transcript' in stype or sid=='S011':
        return 'A/B - Primary testimony record (parliamentary transcript excerpts; full page-cited extraction pending)'
    if sid=='S002':
        return 'B - Strong secondary evidence (peer-reviewed/academic journal article; partial extraction)'
    if sid in ['S001','S003','S010','S012','S013']:
        return 'C - Supporting secondary evidence (reputable/news reporting or reprints; not independent primary proof of legal outcomes)'
    if sid=='S005': return 'B/C - Official inquiry portal/structure (partially captured); substantive findings not fully extracted'
    if sid=='S006': return 'D/C - Promotional/secondary press kit (timeline claims require primary verification)'
    if sid=='S008': return 'D - Tertiary/compilation (use for leads/citation-chase only)'
    if sid=='S015': return 'D/C - Secondary historical narrative (claims require verification)'
    if sid=='S004': return 'C/D - Archive/support website (relevant holdings not indexed)'
    if sid=='S007': return 'D - Placeholder collection (to collect/index)'
    return 'Unclassified (review required)'

def original_obtained(s):
    sid=s['id']
    if sid in ['S009','S014','S016','S017','S002','S006','S011']:
        return 'Yes (with limitations: secondary host capture, partial extraction, or scan/OCR pending visual verification)'
    if sid in ['S001','S003']: return 'Yes (text captured in source note)'
    if sid in ['S004','S005']: return 'Partial (web/structure accessed; specific holdings/full texts not fully obtained)'
    if sid in ['S010','S012','S013']: return 'Partial/No (accessed or secondary reproduction; full local original text not saved as verified copy)'
    if sid in ['S007','S008','S015']: return 'No/Partial (index, compilation, or article not fully preserved as verified primary set)'
    return 'Unknown'

def ocr_status(s):
    docs=pdi_by_src.get(s['id'],[])
    if not docs: return 'N/A'
    vals=sorted(set((d.get('OCR_status') or '').strip() for d in docs if (d.get('OCR_status') or '').strip()))
    return '; '.join(vals) or 'N/A'

def visual_checked(s):
    docs=pdi_by_src.get(s['id'],[])
    if not docs: return 'N/A'
    vals=sorted(set((d.get('visual_verification_status') or '').strip() for d in docs if (d.get('visual_verification_status') or '').strip()))
    return '; '.join(vals) or 'N/A'

corr_notes={
    'S001':'Personal testimony corroborates raid/removal context reported elsewhere; legal summary requires primary verification.',
    'S002':'Scholarly synthesis drawing on cited/insider sources; specific claims require tracing to cited originals.',
    'S003':'Contemporaneous report of civil filing (allegations); outcome unverified.',
    'S004':'Relevance/holdings not indexed; corroboration unknown.',
    'S005':'Official inquiry context; specific The Family references require full extraction/corroboration.',
    'S006':'Promotional timeline repeats reported dates; partially consistent with other secondary sources but not independent primary proof.',
    'S007':'Placeholder; not applicable.',
    'S008':'Tertiary compilation; aggregates other sources (dependency risk), not independent corroboration.',
    'S009':'Primary US court opinion (captured from secondary host) states charges/alleged basis in extradition context; corroborates reporting of extradition proceedings.',
    'S010':'Interview/reprint; claims attributed to Lex de Man partially consistent with S011 testimony excerpts.',
    'S011':'Primary parliamentary testimony; factual assertions require corroboration against records.',
    'S012':'Secondary broadcast reporting; leads require corroboration.',
    'S013':'Secondary reproduction of media reports; not independently verified.',
    'S014':'Retrieved primary court judgment/notices for Creese settlement; Bound by Fear compilation portion is secondary.',
    'S015':'Secondary narrative; allegations/leads require verification.',
    'S016':'Primary court judgment; independently establishes civil property findings in that proceeding.',
    'S017':'Primary probate record copies retrieved; key fields/wording pending visual verification against scans.'
}

def superseded(s):
    sid=s['id']
    if sid=='S014': return 'Partially - earlier secondary timing confusion corrected by retrieved [2022] VSC 153/approval materials; compilation context retained.'
    if sid in ['S008','S013']: return 'Should be superseded by primary records where available; retained as lead/index.'
    return 'No known supersession recorded; verify against later primary records.'

reliability_map={
    'S001':'Medium for first-person experience as reported; low-medium for legal/context summaries without primary records.',
    'S002':'Medium as academic secondary synthesis; dependent on cited sources and partial extraction.',
    'S003':'Medium for reporting that claim filed/allegations made; low for outcome (unknown).',
    'S004':'Unknown/low until holdings indexed.',
    'S005':'Medium for existence of inquiry/transcript; low-medium for unextracted specific findings.',
    'S006':'Low-medium (promotional/secondary).',
    'S007':'N/A (placeholder).',
    'S008':'Low (tertiary compilation).',
    'S009':'High for captured opinion text content (subject to official copy); extradition-stage only.',
    'S010':'Low-medium (secondary reprint of interview).',
    'S011':'Medium-high for testimony as given (excerpts); factual assertions uncorroborated unless supported.',
    'S012':'Low-medium (secondary journalism).',
    'S013':'Low (secondary reproduction).',
    'S014':'High for retrieved primary Creese judgment/notices (text-extracted); secondary compilation portion low-medium.',
    'S015':'Low-medium (secondary narrative).',
    'S016':'High for retrieved primary judgment text/findings within scope.',
    'S017':'Medium-high for existence/retrieval of probate copies; low-medium for specific transcribed fields until visually verified.'
}

claims_not_supported={
    'S001':'Does not independently establish AU criminal charge/plea/sentencing details or child-abuse findings.',
    'S002':'Does not by itself establish primary legal outcomes or uncorroborated historical assertions.',
    'S003':'Does not establish truth of allegations or court outcome.',
    'S006':'Does not establish primary AU court/prosecution records or exact official figures without verification.',
    'S008':'Does not establish any claim as primary fact; repetition not independent corroboration.',
    'S009':'Does not establish AU guilt/conviction; states extradition allegations/findings only.',
    'S010':'Does not establish legal outcomes/disciplinary findings without records.',
    'S011':'Testimony alone does not establish factual assertions, charges outcomes, or institutional effects without corroboration.',
    'S014':'Creese approval/settlement does not establish merits/adjudicated findings of abuse; no admission of liability.',
    'S016':'Does not establish LP013 perjury disposition, discipline, or abuse findings.',
    'S017':'Pending visual verification; does not establish broader conduct allegations, asset control beyond stated terms, or wrongdoing from missing originals/discrepancies.'
}

out_rows=[]
for s in sources:
    sid=s['id']
    docs=pdi_by_src.get(sid,[])
    doc_complete='; '.join(sorted(set((d.get('retrieval_status') or '') for d in docs if (d.get('retrieval_status') or '')))) or 'Unknown'
    supported=claims_by_src.get(sid,[])
    out_rows.append({
        'source_id': sid,
        'full_title': s.get('title',''),
        'author_or_originating_institution': s.get('creator_publisher',''),
        'publication_or_creation_date': s.get('date',''),
        'document_type': s.get('type',''),
        'original_url_or_archival_reference': s.get('url_or_location',''),
        'original_publication_or_repository': s.get('creator_publisher',''),
        'primary_secondary_tertiary': classify_source(s),
        'original_document_obtained': original_obtained(s),
        'document_complete_status': doc_complete,
        'ocr_generated': ocr_status(s),
        'ocr_visually_checked': visual_checked(s),
        'independently_corroborated': corr_notes.get(sid,'Review required'),
        'superseded': superseded(s),
        'reliability_assessment': reliability_map.get(sid,'Review required'),
        'known_limitations': (s.get('contradictions_uncertainties','') + ' | ' + s.get('original_source_notes','')).strip(' |'),
        'claims_supported': '; '.join(supported) if supported else 'None directly coded in claim register (may inform context/leads)',
        'claims_not_supported_or_limits': claims_not_supported.get(sid,'Review against specific claims; do not overstate.'),
        'access_date': s.get('access_date',''),
        'workspace_status_note': s.get('status','')
    })

with open(os.path.join(base,'data','phase5_source_integrity.csv'),'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(out_rows[0].keys()))
    w.writeheader(); w.writerows(out_rows)

dep_map={
 'S001': {'origin':'Original BBC reporting/interview (2019)','reproduces':[], 'reproduced_by':['Media summaries (not indexed as separate source IDs)'], 'independently_verified_by':['Raid/removal context consistent with S003,S006,S008,S011,S014 leads but details differ (counts/site naming)'], 'contradicts':[], 'uncorroborated_claims':['Specific legal outcome wording/details without primary AU record']},
 'S002': {'origin':'Cusack 2025, Journal of CESNUR (academic article)','reproduces':[], 'reproduced_by':[], 'independently_verified_by':['Some org/name/history elements echoed in S006/S008 (secondary)'], 'contradicts':[], 'uncorroborated_claims':['Claims dependent on bibliography/insider sources not fully audited in workspace']},
 'S003': {'origin':'ABC News report of 2004 civil filing','reproduces':[], 'reproduced_by':['S013/blog reproductions reference related reporting clusters (indirect)'], 'independently_verified_by':['Filing-stage fact consistent with S008/S013 leads; outcome unknown'], 'contradicts':[], 'uncorroborated_claims':['Abuse allegations (unadjudicated at time of report)']},
 'S004': {'origin':'CIFS website/resources','reproduces':[], 'reproduced_by':[], 'independently_verified_by':[], 'contradicts':[], 'uncorroborated_claims':['Holdings relevance not indexed']},
 'S005': {'origin':'Parliament of Victoria inquiry portal/materials','reproduces':[], 'reproduced_by':[], 'independently_verified_by':['S011 transcript is part of inquiry record'], 'contradicts':[], 'uncorroborated_claims':['Specific findings/references pending full extraction']},
 'S006': {'origin':'2016 documentary press kit (promotional timeline)','reproduces':['Reported timelines from public accounts (not fully attributed in workspace)'], 'reproduced_by':[], 'independently_verified_by':['Some dates consistent with S008/S009/S014 reporting; requires primary verification'], 'contradicts':[], 'uncorroborated_claims':['Official figures (e.g. 35,000 pages), precise charge/outcome characterisations']},
 'S007': {'origin':'Placeholder collection/index','reproduces':[], 'reproduced_by':[], 'independently_verified_by':[], 'contradicts':[], 'uncorroborated_claims':['All (not compiled)']},
 'S008': {'origin':'Wikipedia compilation (tertiary)','reproduces':['Multiple cited secondary/primary sources (not all verified in workspace)'], 'reproduced_by':[], 'independently_verified_by':['Some items corroborated by S001/S003/S009/S011/S014/S016; many remain leads'], 'contradicts':[], 'uncorroborated_claims':['Numerous claims require citation tracing and primary verification']},
 'S009': {'origin':'US SDNY court opinion (Hamilton-Byrne extradition), captured via secondary host mirror','reproduces':[], 'reproduced_by':['Legal databases/mirrors; secondary reporting summaries'], 'independently_verified_by':['Consistent with reported extradition chronology in S006/S008/S014'], 'contradicts':[], 'uncorroborated_claims':['AU affidavit exhibits and AU case outcomes not contained']},
 'S010': {'origin':'Herald Sun interview (Lex de Man) as reproduced on Cult Education Institute','reproduces':[], 'reproduced_by':[], 'independently_verified_by':['Kibby cooperation/document focus consistent in part with S011 testimony excerpts'], 'contradicts':[], 'uncorroborated_claims':['Attributed claims without primary records']},
 'S011': {'origin':'Victorian Parliament public hearing transcript (Lex de Man & Ben Shenton)','reproduces':[], 'reproduced_by':[], 'independently_verified_by':['Some operational/legal context consistent with secondary reporting; requires records for factual assertions'], 'contradicts':[], 'uncorroborated_claims':['Operational figures, outcomes, institutional effects, and document handling assertions pending corroboration']},
 'S012': {'origin':'CBS News broadcast/reporting','reproduces':[], 'reproduced_by':[], 'independently_verified_by':[], 'contradicts':[], 'uncorroborated_claims':['Investigative narrative claims require corroboration']},
 'S013': {'origin':'Blog reproduction of Herald Sun cluster (archived/reproduced)','reproduces':['Herald Sun reporting (original not retrieved in workspace)'], 'reproduced_by':[], 'independently_verified_by':[], 'contradicts':[], 'uncorroborated_claims':['Settlement amounts/outcomes; civil case details']},
 'S014': {'origin':'Primary Creese court judgment/notices (retrieved) + Bound by Fear compilation context','reproduces':['Compilation summarizes proceedings; primary docs are original court materials in workspace copies'], 'reproduced_by':[], 'independently_verified_by':['Primary terms confirmed by retrieved [2022] VSC 153 and notices'], 'contradicts':['Corrects earlier secondary timing confusion re approval date'], 'uncorroborated_claims':['Compilation statements beyond retrieved primary docs need verification']},
 'S015': {'origin':'Entheogenesis Australis / Primaldata article','reproduces':[], 'reproduced_by':[], 'independently_verified_by':[], 'contradicts':[], 'uncorroborated_claims':['Newhaven/LSD/clearing allegations and historical claims']},
 'S016': {'origin':'Supreme Court of Victoria judgment [1998] VSC 148 (primary)','reproduces':[], 'reproduced_by':['AustLII/VR reports/mirrors'], 'independently_verified_by':['Self-contained judicial findings within scope'], 'contradicts':[], 'uncorroborated_claims':['Historical background recitals include evidence summaries; not all background facts independently adjudicated beyond proceeding']},
 'S017': {'origin':'PROV/Supreme Court probate file copies (scanned) + user-supplied OCR/notes','reproduces':[], 'reproduced_by':[], 'independently_verified_by':['Internal consistency suggested by supplied summaries; pending visual verification of scans'], 'contradicts':[], 'uncorroborated_claims':['All transcribed fields pending visual verification; affidavit assertions not independent proof']}
}
deps={'generated': today, 'method_note': 'Dependency graph based on workspace provenance, source notes, and known citation/reproduction relationships. Not exhaustive; external citations in PDFs/articles not fully audited.', 'sources': {}}
for s in sources:
    sid=s['id']
    deps['sources'][sid]={'title': s.get('title',''), 'workspace_classification': classify_source(s), 'supported_claim_ids': claims_by_src.get(sid,[]), **dep_map.get(sid,{})}
with open(os.path.join(base,'data','phase5_source_dependencies.json'),'w',encoding='utf-8') as f:
    json.dump(deps,f,indent=2,ensure_ascii=False)

# report
lines=[]
lines.append('# PHASE 5 Source Integrity Audit')
lines.append(f'**Date:** {today}  ')
lines.append('**Scope:** All registered sources (S001–S017), primary document inventory, claims cross-reference, and workspace provenance.  ')
lines.append('**Method:** Desk audit of existing files/metadata/extracts; no new primary records obtained in this step. Previous phase validations not assumed correct.')
lines.append('')
lines.append('## Summary')
lines.append(f'- Sources audited: {len(sources)} (S001–S017)')
lines.append('- Retrieved primary legal/archival materials in workspace: S009 (US extradition opinion text, secondary host), S014 (Creese judgment/notices PDFs+extracts), S016 ([1998] VSC 148 text/PDF/RTF), S017 (probate scans+user OCR, **visual verification pending**), S011 (parliamentary testimony excerpts).')
lines.append('- Key integrity risks: repetition of secondary reporting treated as independent corroboration; OCR/extracts not visually/page-cited in all cases; S017 key fields unverified against scans; AU criminal outcomes largely reported without primary records.')
lines.append('')
lines.append('## Source-by-source findings (condensed)')
lines.append('| ID | Class | Original obtained | OCR/visual | Corroboration (summary) | Superseded | Reliability |')
lines.append('|---|---|---|---|---|---|---|')
for r in out_rows:
    corr=str(r['independently_corroborated']).replace('|','/').replace('\n',' ')[:120]
    lines.append(f"| {r['source_id']} | {r['primary_secondary_tertiary'].replace('|','/')} | {r['original_document_obtained'].replace('|','/')} | {r['ocr_generated']} / {r['ocr_visually_checked']} | {corr} | {r['superseded'][:70]} | {r['reliability_assessment'][:80]} |")
lines.append('')
lines.append('## Dependency and repetition findings')
lines.append('- **S008 (Wikipedia)** and **S013 (blog reproduction)** are dependency-heavy/derivative; useful for leads but do not constitute independent corroboration.')
lines.append('- **S006** press kit timeline and **S001/S003/S010/S012** reporting repeat some reported legal/event details; consistency across secondary sources ≠ primary verification.')
lines.append('- **S014**: primary Creese court materials now reduce reliance on compilation summaries for settlement terms/orders (within extracted scope); compilation context retained.')
lines.append('- **S009**: captured from secondary host mirror; official/PACER copy still preferred for formal citation.')
lines.append('- **S017**: user-supplied OCR/research notes are not independent of scans and are unverified against images; see `reports/S017_visual_verification_report.md` and `data/S017_*`.')
lines.append('')
lines.append('## Claims support (high-level)')
lines.append('- Claims directly coded: CL001–CL018. Primary-supported in scope: CL004–CL005 (S009 as stated), CL014 (S014 primary docs), CL015 (S016), CL007–CL010 (S011 testimony as given). Pending visual verification: CL016–CL018 (S017). Others primarily secondary/reported/testimony requiring corroboration or primary AU records.')
lines.append('')
lines.append('## Outputs')
lines.append('- `data/phase5_source_integrity.csv`')
lines.append('- `data/phase5_source_dependencies.json`')
lines.append('- `reports/PHASE5_SOURCE_INTEGRITY_AUDIT.md`')
with open(os.path.join(base,'reports','PHASE5_SOURCE_INTEGRITY_AUDIT.md'),'w',encoding='utf-8') as f:
    f.write('\n'.join(lines))

print('ok', len(out_rows))
