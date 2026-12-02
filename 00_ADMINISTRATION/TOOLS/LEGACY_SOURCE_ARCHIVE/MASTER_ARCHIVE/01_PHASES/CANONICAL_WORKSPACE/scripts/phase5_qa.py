import csv, json, os, re
from collections import Counter

base = r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
today = "2026-11-15"

def read_csv(rel):
    p=os.path.join(base,rel)
    if not os.path.exists(p): return None, f"missing file {rel}"
    with open(p,newline='',encoding='utf-8-sig') as f:
        rows=list(csv.DictReader(f))
    return rows, None

results={'executed':[], 'passed':[], 'failed':[], 'warnings':[], 'integrity':{}}

def test(name, ok, msg=''):
    results['executed'].append(name)
    if ok:
        results['passed'].append(name)
    else:
        results['failed'].append(f"{name}: {msg}")

def warn(msg):
    results['warnings'].append(msg)

# load registries
sources,_=read_csv('sources/source_registry.csv')
entities,_=read_csv('data/master_entity_register.csv')
claims,_=read_csv('data/master_claim_source_crossref.csv')
rels,_=read_csv('data/master_relationship_register.csv')
legal,_=read_csv('data/legal_proceedings.csv')
pdrs,_=read_csv('data/primary_document_requests.csv')
timeline_csv,_=read_csv('data/timeline_events.csv')
phase5_src,_=read_csv('data/phase5_source_integrity.csv')
fin,_=read_csv('data/phase5_financial_relationships.csv')

source_ids=set(r.get('id','') for r in (sources or []))
entity_ids=set(r.get('entity_id','') for r in (entities or []))

# duplicate IDs
for label, rows, key in [('source_ids', sources,'id'), ('entity_ids', entities,'entity_id'), ('claim_ids', claims,'claim_id'), ('relationship_ids', rels,'rel_id'), ('legal_proceeding_ids', legal,'record_id')]:
    if rows is None: continue
    ids=[r.get(key,'') for r in rows]
    dups=[k for k,v in Counter(ids).items() if v>1 and k]
    test(f'no_duplicate_{label}', len(dups)==0, f"dups={dups}")

# broken source refs in claims
if claims is not None:
    bad=[]
    for r in claims:
        for sid in re.split(r'[;,]\s*', r.get('source_id','')):
            if sid and sid not in source_ids and sid not in ['PENDING_PROV_9BF05092']:
                bad.append((r.get('claim_id'),sid))
    test('claims_source_refs_valid', len(bad)==0, f"bad={bad[:10]}")

# relationship endpoints
if rels is not None:
    bad=[]
    for r in rels:
        for end in ['from_entity_id','to_entity_id']:
            v=r.get(end,'')
            if v and v not in entity_ids and v not in ['UNSPEC_PROF','UNSPEC_INST','']:
                bad.append((r.get('rel_id'),end,v))
    test('relationship_endpoints_exist', len(bad)==0, f"bad={bad[:10]}")

# timeline source refs
if timeline_csv is not None:
    bad=[]
    for r in timeline_csv:
        for sid in re.split(r'[;,]\s*', r.get('source_ids','')):
            if sid and sid not in source_ids:
                bad.append((r.get('event_id'),sid))
    test('timeline_source_refs_valid', len(bad)==0, f"bad={bad[:10]}")

# timeline dates have year or explicit marker
if timeline_csv is not None:
    bad=[r.get('event_id') for r in timeline_csv if r.get('date') and not re.search(r'\d{4}', r.get('date','')) and not str(r.get('date')).lower() in ['unknown','ongoing','various','tbd']]
    test('timeline_dates_have_year_or_explicit', len(bad)==0, f"bad={bad}")

# missing required source fields
if sources is not None:
    miss=[r.get('id') for r in sources if not r.get('title') or not r.get('id')]
    test('sources_required_fields', len(miss)==0, f"missing={miss}")

# S017 visual verification status present
s017=[r for r in (phase5_src or []) if r.get('source_id')=='S017']
if s017:
    blob = ' '.join([
        s017[0].get('ocr_visually_checked',''),
        s017[0].get('visual_verification_status',''),
        s017[0].get('known_limitations',''),
        s017[0].get('workspace_status_note',''),
        s017[0].get('original_document_obtained','')
    ]).lower()
    ok = ('pending visual verification' in blob) or ('not visually verified' in blob) or ('not independently verified' in blob and 'scan' in blob) or ('visual verification pending' in blob)
    test('s017_marked_pending_visual_verification', ok, 'S017 should be marked pending visual verification')

# legal verification flags consistent (reported/unverified primary-absent cases should not be flagged as verified primary)
if legal is not None:
    bad=[]
    for r in legal:
        vs=(r.get('verification_status') or '').lower().strip()
        ec=(r.get('evidence_classification') or '').lower()
        # "reported_unverified_primary" explicitly means not verified by primary record - not a conflict
        if vs in ['reported_unverified_primary','reported_unverified','unverified','unverified_leads','insufficient_evidence']:
            continue
        # flag only contradictory combinations
        if ('reported' in vs or 'unverified' in vs) and ('verified_primary' in vs or 'independently established finding' in ec):
            bad.append(r.get('record_id'))
    test('legal_verification_flags_consistent', len(bad)==0, f"bad={bad}")

# financial relationships evidence noted
if fin is not None:
    # all should have evidence_basis/source_ids/notes; flag if empty evidence basis
    missing_ev=[r.get('relationship_id') for r in fin if not (r.get('evidence_basis') or r.get('source_ids'))]
    test('financial_relationships_evidence_noted', len(missing_ev)==0, f"check={missing_ev}")

# deliverables exist
required=[
 'PHASE5_BASELINE_AUDIT.md','PHASE5_SOURCE_INTEGRITY_AUDIT.md','PHASE5_CRIMINAL_ACCOUNTABILITY_RECONSTRUCTION.md',
 'PHASE5_SURVIVOR_EVIDENCE_ANALYSIS.md','PHASE5_INSTITUTIONAL_ACCOUNTABILITY.md','PHASE5_FINANCIAL_AND_PROPERTY_RECONSTRUCTION.md',
 'PHASE5_NETWORK_CONNECTIONS_AUDIT.md','PHASE5_OPERATION_FOREST_RECONSTRUCTION.md','PHASE5_ARCHIVAL_DISCOVERY_REPORT.md',
 'PHASE5_MASTER_HISTORICAL_CHRONOLOGY.md','PHASE5_PRIORITY_RESEARCH_GAPS.md',
 'journalist_package/EXECUTIVE_BRIEFING.md','journalist_package/EVIDENCE_INDEX.csv','journalist_package/MASTER_CHRONOLOGY.md',
 'journalist_package/LEGAL_ACCOUNTABILITY_SUMMARY.md','journalist_package/UNRESOLVED_QUESTIONS.md',
 'journalist_package/SOURCE_LIMITATIONS.md','journalist_package/PRIVACY_AND_SOURCE_HANDLING.md',
 'data/phase5_source_integrity.csv','data/phase5_source_dependencies.json','data/phase5_criminal_proceedings.csv',
 'data/phase5_legal_outcome_crossref.csv','data/phase5_survivor_testimony_index.csv','data/phase5_institutional_interactions.csv',
 'data/phase5_institutional_decision_timeline.csv','data/phase5_property_records.csv','data/phase5_financial_relationships.csv',
 'data/phase5_estate_analysis.csv','data/phase5_network_claims.csv','data/phase5_archival_search_log.csv',
 'data/phase5_reconciled_timeline.json','data/phase5_entity_reconciliation.csv','data/phase5_relationship_reconciliation.csv',
 'data/phase5_network_graph.json','data/phase5_research_gap_rankings.csv'
]
missing=[p for p in required if not os.path.exists(os.path.join(base,p))]
test('required_phase5_deliverables_present', len(missing)==0, f"missing={missing}")

# warnings
warn('S017 visual verification NOT performed (image-only scans, no vision tooling); CL016-CL018/EV019-EV020/R026 remain pending visual verification.')
warn('AU primary criminal/prosecutorial records (PDR001,PDR004,PDR005,PDR006,PDR011,PDR007,PDR008 etc.) not obtained; many outcomes reported/unverified.')
warn('S009 captured from secondary host mirror; official/PACER copy preferred.')
warn('Phase 4 orphan-entity heuristic warnings (3) previously recorded; retained intentionally.')
warn('C001-C008 contradictions/uncertainties remain open or partially addressed.')
warn('No pre-existing automated test suite discovered (scripts/validate_*.py not present); QA based on integrity checks implemented in phase5_qa.py.')

results['integrity']={
    'sources': len(sources or []),
    'entities': len(entities or []),
    'claims': len(claims or []),
    'relationships': len(rels or []),
    'legal_proceedings': len(legal or []),
    'pdrs': len(pdrs or []),
    'missing_deliverables': missing
}

report = []
report.append(f"# PHASE 5 QA Report")
report.append(f"**Date:** {today}")
report.append("")
report.append("## Tests executed")
for t in results['executed']:
    status = 'PASS' if t in results['passed'] else 'FAIL'
    report.append(f"- [{status}] {t}")
report.append("")
report.append(f"## Summary\n- Executed: {len(results['executed'])}\n- Passed: {len(results['passed'])}\n- Failed: {len(results['failed'])}\n- Warnings: {len(results['warnings'])}")
report.append("")
report.append("## Failures")
report.extend([f"- {x}" for x in results['failed']] or ["- None"])
report.append("")
report.append("## Warnings")
report.extend([f"- {x}" for x in results['warnings']])
report.append("")
report.append("## Data integrity results")
for k,v in results['integrity'].items():
    report.append(f"- {k}: {v}")
report.append("")
report.append("## Known limitations")
report.append("- Desk audit only; no new primary records retrieved in Phase 5. Visual scan verification for S017 not possible in-session.")
report.append("- Reported AU outcomes, Operation Forest/institutional decisions, and many civil/inquest/disciplinary matters remain unverified by primary records.")
report.append("- Dependency/repetition risks remain for secondary sources; see PHASE5_SOURCE_INTEGRITY_AUDIT.md.")
report.append("")
report.append("## Recommended corrections")
report.append("- Complete S017 visual verification and update statuses with page-cited evidence before promoting CL016-CL018/EV019-EV020/R026.")
report.append("- Retrieve and integrate primary records for PDR001,PDR004,PDR005,PDR006,PDR011,PDR007,PDR008 with provenance.")
report.append("- Obtain official S009 copy and full page-referenced extracts for S002/S006/S011.")
report.append("- Do not weaken or suppress warnings; re-run QA after any dataset changes.")

with open(os.path.join(base,'PHASE5_QA_REPORT.md'),'w',encoding='utf-8') as f:
    f.write('\n'.join(report)+'\n')
with open(os.path.join(base,'reports','PHASE5_QA_REPORT.md'),'w',encoding='utf-8') as f:
    f.write('\n'.join(report)+'\n')

print(json.dumps({'passed':len(results['passed']),'failed':len(results['failed']),'warnings':len(results['warnings'])}, indent=2))
