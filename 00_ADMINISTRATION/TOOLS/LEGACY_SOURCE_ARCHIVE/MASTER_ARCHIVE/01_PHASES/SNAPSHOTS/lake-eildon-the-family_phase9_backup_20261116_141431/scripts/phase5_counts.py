import os, csv, json, glob, datetime
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
def count_csv(rel):
    p=os.path.join(base,rel)
    if not os.path.exists(p): return 0
    with open(p,newline='',encoding='utf-8-sig') as f:
        return sum(1 for _ in csv.DictReader(f))
def count_json(rel,key=None):
    p=os.path.join(base,rel)
    if not os.path.exists(p): return 0
    with open(p,encoding='utf-8-sig') as f:
        d=json.load(f)
    if key is not None:
        d=d.get(key,[])
    if isinstance(d,list): return len(d)
    if isinstance(d,dict): return len(d)
    return 0
counts={
 'source_registry': count_csv('sources/source_registry.csv'),
 'primary_document_inventory': count_csv('primary_document_inventory.csv'),
 'entities': count_csv('data/entities.csv'),
 'master_entities': count_csv('data/master_entity_register.csv'),
 'relationships': count_csv('data/relationships.csv'),
 'master_relationships': count_csv('data/master_relationship_register.csv'),
 'timeline_events': count_csv('data/timeline_events.csv'),
 'master_timeline_events': count_json('data/master_timeline.json','events'),
 'claims': count_csv('data/claim_source_crossref.csv'),
 'master_claims': count_csv('data/master_claim_source_crossref.csv'),
 'legal_proceedings': count_csv('data/legal_proceedings.csv'),
 'master_criminal_proceedings': count_csv('data/master_criminal_proceedings.csv'),
 'evidence_gaps': count_csv('data/evidence_gaps.csv'),
 'primary_document_requests': count_csv('data/primary_document_requests.csv'),
 'lead_discovery_queue': count_csv('data/lead_discovery_queue.csv'),
 'prosecution_gaps': count_csv('data/prosecution_gaps.csv'),
 'institutional_actions': count_csv('data/institutional_actions.csv'),
 'survivor_testimony': count_csv('data/survivor_testimony_register.csv'),
 'allegations': count_csv('data/master_allegation_register.csv'),
 'allegation_corroboration': count_csv('data/allegation_corroboration_matrix.csv'),
 'master_evidence': count_csv('data/master_evidence_register.csv'),
 'research_gap_ranking': count_csv('data/research_gap_ranking.csv'),
 'entity_verification_audit_phase4': count_csv('data/entity_verification_audit_phase4.csv'),
}
print(json.dumps(counts, indent=2))
# list phase reports
for p in sorted(glob.glob(os.path.join(base,'reports','*phase*'))+glob.glob(os.path.join(base,'reports','*PHASE*'))):
    print('PHASEFILE', os.path.basename(p))
# validation summaries
for rel in ['data/validation_report_phase4.json','data/final_validation.json','reports/phase_4_validation.md','reports/final_quality_assurance.md']:
    p=os.path.join(base,rel)
    print('EXISTS', rel, os.path.exists(p))
