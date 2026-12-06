#!/usr/bin/env python3
import csv, json, sqlite3, sys
from pathlib import Path

base = Path(__file__).resolve().parent
errors = []
warnings = []

def read_csv(name):
    p = base / name
    if not p.exists():
        errors.append(f'Missing file: {name}')
        return []
    with p.open(newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

persons = read_csv('CRAWFORD_PERSON_REGISTER.csv')
rels = read_csv('CRAWFORD_RELATIONSHIP_REGISTER.csv')
sources = read_csv('CRAWFORD_SOURCE_REGISTER.csv')
chron = read_csv('CRAWFORD_CHRONOLOGY.csv')

req = [
 'CRAWFORD_MASTER_INVESTIGATION.md','ANOUREE_CRAWFORD_DOSSIER.md','ST_KILDA_CRAWFORD_FAMILY_TREE.md',
 'CRAWFORD_COOK_HAMILTON_CHAN_AUDIT.md','CRAWFORD_LEGAL_PROCEEDINGS_AUDIT.md','CRAWFORD_IDENTITY_DISCREPANCY_AUDIT.md',
 'CRAWFORD_PROPERTY_INVESTIGATION.md','CRAWFORD_THE_FAMILY_CROSS_REFERENCE.md','CRAWFORD_HYPOTHESIS_REGISTER.md',
 'CRAWFORD_SOURCE_REGISTER.csv','CRAWFORD_PERSON_REGISTER.csv','CRAWFORD_RELATIONSHIP_REGISTER.csv','CRAWFORD_CHRONOLOGY.csv',
 'CRAWFORD_AGENT_REPORTS.md','CRAWFORD_EVIDENCE_GAPS.md','CRAWFORD_INDEPENDENT_AUDIT.md',
 'data/crawford_entities.sqlite','data/crawford_network.json','crawford_network.html'
]
for r in req:
    if not (base / r).exists():
        errors.append(f'Missing required artifact: {r}')

pids = {p.get('person_id') for p in persons}
sids = {s.get('source_id') for s in sources}
for r in rels:
    srcs = [x.strip() for x in r.get('source_ids','').split(';') if x.strip()]
    for s in srcs:
        if s and s not in sids:
            warnings.append(f'Relationship {r.get("relationship_id")} cites unknown source {s}')
for c in chron:
    srcs = [x.strip() for x in c.get('source_ids','').split(';') if x.strip()]
    for s in srcs:
        if s and s not in sids:
            warnings.append(f'Chronology {c.get("event_id")} cites unknown source {s}')

db = base / 'data' / 'crawford_entities.sqlite'
if db.exists():
    conn = sqlite3.connect(db)
    cur = conn.cursor()
    for t in ('persons','relationships','sources','chronology'):
        cur.execute(f'SELECT count(*) FROM {t}')
        n = cur.fetchone()[0]
        if n == 0:
            errors.append(f'SQLite table {t} is empty')
    conn.close()

for label, rows, field in [('persons', persons, 'identity_status'), ('sources', sources, 'verification_status'), ('chronology', chron, 'evidence_status')]:
    for row in rows:
        if not row.get(field):
            warnings.append(f'{label} row missing {field}: {row}')

print('Crawford audit results')
print(f'Errors: {len(errors)}')
for e in errors: print('ERROR:', e)
print(f'Warnings: {len(warnings)}')
for w in warnings[:50]: print('WARN:', w)
if len(warnings) > 50: print(f'WARN: ... {len(warnings)-50} more')
sys.exit(1 if errors else 0)
