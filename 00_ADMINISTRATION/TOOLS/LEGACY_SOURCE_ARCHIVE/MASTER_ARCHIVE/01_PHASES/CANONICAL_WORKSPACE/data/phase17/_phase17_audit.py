import csv, os, json, hashlib, datetime, pathlib
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
p17=os.path.join(base,'reports','phase17')
d17=os.path.join(base,'data','phase17')
sa=os.path.join(p17,'source_archive')
now=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')

def sha(p):
    h=hashlib.sha256();
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1024*1024),b''): h.update(c)
    return h.hexdigest().upper()

def w(path,content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path,'w',encoding='utf-8') as f: f.write(content)

# workspace audit
audit=f"""# Phase 17 Workspace Audit

**Date:** 2026-11-16  
**Workspace:** `{base}`  
**Git status:** not a git repository (`git status` returned fatal: not a git repository).

## Protected/prior materials (not modified)
- Originals: `sources/originals/` incl. S017 PDFs (hash-verified unchanged in prior phases), S006 presskit PDF, S011 transcript PDF, Creese/Kibby/S002/S009 materials etc.
- Registers/data: `data/*.csv`, `data/*.json`, `source_registry.csv`, master registers, `requests/` - not modified.
- Prior reports: `reports/phase1-16a`, root `PHASE5_*`, `reports/children_and_identity_investigation.md`, `reports/adoption_and_child_protection_history.md` etc. - not overwritten.

## Existing conventions observed
- Phase outputs under `reports/phaseX/` and `data/phaseX/` (12-16a present). Source notes in `sources/`, originals in `sources/originals/`, extracted text in `sources/extracted_text/`.
- Evidence labeling in prior phases uses source IDs (S001+), evidence/provenance registers, request status tracking, draft-only external actions.

## Phase 17 outputs created (new only)
- `reports/phase17/` incl. `agents/agent_01..14/`, `source_archive/`
- `data/phase17/` incl. extracted JSON for S006/S011

## Key local sources inspected this phase
- `sources/S001_bbc_2019.md`, `S003_abc_2004.md`, `S008_wikipedia.md`, `S011_transcript_deMan_Shenton_2025-10-20.md`, `S005_transcript_deMan_Shenton_2025-10-20.md`, `S006_presskit.md`, `S018_culteducation_crawford_2004.md`, `S019_culteducation_painful_justice_2009.md`, `S013_heraldsun_culteducation_2009.md`
- `sources/originals/S006_presskit.pdf` (23pp, extracted via pdfplumber to `data/phase17/S006_presskit_extracted.json`)
- `sources/originals/S011_transcript_deMan_Shenton_2025-10-20.pdf` (14pp, extracted via pdfplumber to `data/phase17/S011_transcript_extracted.json`)
- `reports/children_and_identity_investigation.md`, `reports/adoption_and_child_protection_history.md`
- Web search results (retrieval-time leads only, not primary records): WorldCat/SLNSW records for Sarah Moore *Unseen, Unheard, Unknown* (ISBN 0140174346), Ben Shenton *Life Behind the Wire* / rescuethefamily.com, press kit inquest-credit references.

## Limitations at start
- No direct access to restricted adoption/child-protection/police/court/BDM/hospital/school records; no login/paywall/subscription or archive reading-room access in-session.
- Books (Moore, Shenton) not fully readable as copyrighted texts in-session; only bibliographic/public excerpts/metadata used.
- VPRS 24 Inquest Deposition files item 71 827A and Royal Women's Hospital 1968-74 academic lead not verified from primary archival/academic sources in-session.
"""
w(os.path.join(p17,'PHASE17_WORKSPACE_AUDIT.md'), audit)

# source archive register
rows=[]
def add_sa(src_id,title,author,custodian,pub,url,local,access,notes,otype='document'):
    h=sha(local) if local and os.path.exists(local) else ''
    pc=''
    if local and os.path.exists(local) and local.lower().endswith('.pdf'):
        pc='PDF (page count noted in extraction/report)'
    rows.append([src_id,title,author,custodian,pub,url,os.path.abspath(local) if local else '',now,h,access,pc,notes,otype])
add_sa('P17-SA-001','S006 press kit (The Family, 2016) - original PDF','Big Stories Co / Rosie Jones & Anna Grieve (as credited)','MIFF Industry / publisher host','2016 (hosted 2021)','https://miffindustry.com/wp-content/uploads/2021/04/The-Family-Presskit-FINAL.pdf',os.path.join(base,'sources','originals','S006_presskit.pdf'),'retrieved_local_original','Extracted to data/phase17/S006_presskit_extracted.json (23 pages). Press kit is S2/promotional secondary; claims require corroboration.')
add_sa('P17-SA-002','S006 press kit extracted text (JSON)','Derived via pdfplumber in-session','workspace derivation',now,'',os.path.join(d17,'S006_presskit_extracted.json'),'generated_derivative','Text extraction for analysis; not a substitute for original PDF.')
add_sa('P17-SA-003','S011 Parliamentary transcript PDF (Lex de Man & Ben Shenton, 20 Oct 2025)','Parliament of Victoria, LASIC','Parliament of Victoria','2025-10-20','https://www.parliament.vic.gov.au/.../2025_10_20_final-transcript_l-de-man_b-shenton.pdf',os.path.join(base,'sources','originals','S011_transcript_deMan_Shenton_2025-10-20.pdf'),'retrieved_local_original','Extracted to data/phase17/S011_transcript_extracted.json (14 pages). Direct testimony (P2/P3 context).')
add_sa('P17-SA-004','S011 transcript extracted text (JSON)','Derived via pdfplumber in-session','workspace derivation',now,'',os.path.join(d17,'S011_transcript_extracted.json'),'generated_derivative','Extraction for analysis; verify against official PDF for exact wording/pagination.')
add_sa('P17-SA-005','S001 BBC News Ben Shenton account (source note)','BBC News / Miriam Annenberg','BBC / workspace note','2019-08-20','https://www.bbc.co.uk/news/stories-49400118',os.path.join(base,'sources','S001_bbc_2019.md'),'verified_text_note_in_workspace','First-person account/reporting; testimony and reported context.')
add_sa('P17-SA-006','S008 Wikipedia compilation (source note)','Wikipedia contributors','Wikipedia / workspace note','ongoing','https://en.wikipedia.org/wiki/The_Family_(Australian_New_Age_group)',os.path.join(base,'sources','S008_wikipedia.md'),'secondary_leads_note','Tertiary lead map only; requires citation/primary verification.')
add_sa('P17-SA-007','WorldCat/SLNSW bibliographic records: Unseen, Unheard, Unknown (Sarah Hamilton-Byrne)','Sarah Hamilton-Byrne; Penguin 1995','WorldCat/SLNSW/Goodreads/Wikipedia (web results)','1995 / web retrieved 2026-11-16','https://collection.sl.nsw.gov.au/record/74VMBXLydNDA; https://search.worldcat.org/... (web results)','',now,'web_search_bibliographic_lead','ISBN 0140174346/9780140174342; SLNSW call 305.6999/1; full text not accessed in-session.')
add_sa('P17-SA-008','Rescue the Family / Life Behind the Wire (Ben Shenton)','Ben Shenton','rescuethefamily.com / retailers (web results)','web retrieved 2026-11-16','https://rescuethefamily.com/; https://rescuethefamily.com/book','',now,'web_search_public_lead','Public website/book listing observed via search snippets; book content not fully accessed/reproduced.')
with open(os.path.join(sa,'SOURCE_ARCHIVE_REGISTER.csv'),'w',newline='',encoding='utf-8') as f:
    wri=csv.writer(f); wri.writerow(['archive_id','document_title','author_or_issuer','custodian_or_publisher','publication_date','url','local_path','retrieval_or_generation_date','sha256','access_status','page_count_or_extent','notes','object_type']); wri.writerows(rows)

# negative search register seed
neg=[
 ['N-001','VPRS 24 Inquest Deposition files item 71 827A (PROV)','Public Record Office Victoria catalogue/website; web search',now,'Not located/confirmed in-session (web search tool responses malformed/unusable for this query)','Attempt direct PROV catalogue search by VPRS/item; request archival description from PROV. Do not assume relevance to The Family.','N'],
 ['N-002','Royal Women’s Hospital 1968-1974 academic lead (children obtained through hospital)','Workspace sources; general web search not completed with primary academic source retrieval',now,'Specific academic source/page and primary corroboration not identified in-session','Locate exact cited academic paper/report; check hospital archives custody/access lawfully.','N'],
 ['N-003','Full text/copyrighted content of Sarah Moore *Unseen, Unheard, Unknown* (1995)','Workspace, web search, public excerpts',now,'Book not lawfully accessible in full in-session; bibliographic records found (ISBN 0140174346, SLNSW etc.)','Access via library/NLA/SLV/WorldCat holding (lawful). Extract only short necessary factual refs with page numbers when legitimately accessed.','N'],
 ['N-004','Full text of Ben Shenton *Life Behind the Wire* beyond public website snippets','Workspace, web search',now,'Full book not accessed in-session','Lawful access/purchase/library; corroborate claims independently.','N'],
 ['N-005','1987 raid warrants/search inventories/seizure schedules/child statements/custody records (primary)','Local sources and public web leads',now,'Not located in workspace; restricted records likely held by Victoria Police/child protection agencies','Identify custodians/record IDs/FOI-archival pathways (draft only).','N'],
 ['N-006','Adoption/guardianship/welfare/BDM original files (Vic/NZ) for children','Local sources',now,'Not accessed; privacy/access restricted','Lawful custodian/access review pathways only; no circumvention.','N'],
]
with open(os.path.join(p17,'NEGATIVE_SEARCH_REGISTER.md'),'w',encoding='utf-8') as f:
    f.write('# Phase 17 Negative Search Register\n\nDocumented searches/leads not located, not accessible, or not confirmed. Negative result is not proof of non-existence.\n\n')
    f.write('| ID | Target | Where searched | Date | Result/status | Next lawful route | Class |\n|---|---|---|---|---|---|---|\n')
    for r in neg:
        f.write('| '+' | '.join([str(x).replace('|','/') for x in r])+' |\n')

print('audit and source archive created')
