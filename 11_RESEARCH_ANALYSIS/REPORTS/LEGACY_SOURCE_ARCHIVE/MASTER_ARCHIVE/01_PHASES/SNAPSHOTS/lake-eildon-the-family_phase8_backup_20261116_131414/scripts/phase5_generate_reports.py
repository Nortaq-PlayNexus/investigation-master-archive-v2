import csv, json, os, datetime

base = r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
today = "2026-11-15"

def read_csv(p):
    with open(os.path.join(base,p), newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
def read_json(p):
    with open(os.path.join(base,p), encoding='utf-8-sig') as f:
        return json.load(f)
def w(path, text):
    path=os.path.join(base,path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path,'w',encoding='utf-8') as f:
        f.write(text.strip()+"\n")

sources = read_csv('sources/source_registry.csv')
legal = read_csv('data/legal_proceedings.csv')
pros = read_csv('data/prosecution_gaps.csv')
inst = read_csv('data/institutional_actions.csv')
surv = read_csv('data/phase5_survivor_testimony_index.csv')
estate = read_csv('data/phase5_estate_analysis.csv')
net = read_csv('data/phase5_network_claims.csv')
rg = read_csv('data/phase5_research_gap_rankings.csv')
pdrs = read_csv('data/primary_document_requests.csv')
timeline = read_json('data/phase5_reconciled_timeline.json')
contr = open(os.path.join(base,'notes/contradictions.md'),encoding='utf-8',errors='replace').read()

# 4 Criminal accountability report
lines=[f"# PHASE 5 Criminal Accountability Reconstruction", f"**Date:** {today}", "", "## Scope and method",
"Desk reconstruction from existing workspace registers (`data/legal_proceedings.csv`, `data/prosecution_gaps.csv`, `data/phase5_criminal_proceedings.csv`, `data/phase5_legal_outcome_crossref.csv`), retrieved primary materials (S009 captured text, S014 Creese judgment/notices, S016 [1998] VSC 148), testimony/reporting, and prior audits. No new primary AU court, disciplinary, or police records were obtained in this phase. Reported outcomes are not treated as independently established convictions without primary records.",
"", "## Category distinctions (applied throughout)",
"- **Allegation:** claim made in testimony, reporting, or pleadings; not a finding.",
"- **Police investigation / arrest / charge / plea / conviction / acquittal:** recorded only where evidenced; AU outcomes for Hamilton-Byrnes and member welfare-fraud matters remain largely **reported/unverified** in workspace.",
"- **Civil finding:** adjudicated liability/fact finding by a court (none established for abuse merits in recovered records).",
"- **Settlement:** agreement/resolution (Creese: approved, **no admission of liability, no merits adjudication**).",
"- **Unresolved proceeding / no verified outcome located:** explicitly recorded (e.g. LP006, LP013, LP009–LP012 primary confirmation).",
"", "## Proceedings register (summary)",
"| ID | Defendant(s) | Matter | Date/period | Court/body | Case ref | Plea/response | Recorded outcome | Outcome classification | Source(s) | Confidence |",
"|---|---|---|---|---|---|---|---|---|---|---|"]
for r in legal:
    cls = ('Extradition ruling (US)' if r['record_id'] in ['LP001','LP002'] else 'Reported AU conviction/plea (unverified primary)' if r['record_id'] in ['LP003','LP004'] else 'Civil settlement approved (no merits finding)' if r['record_id']=='LP005' else 'Civil claim (outcome unknown/reported)' if r['record_id'] in ['LP006','LP007','LP008'] else 'Reported welfare-fraud conviction (unverified primary)' if r['record_id'] in ['LP009','LP010','LP011','LP012'] else 'Reported charge/testimony, outcome unknown' if r['record_id']=='LP013' else 'Other')
    outcome = (r.get('verdict_or_outcome') or '').replace('|','/').replace('\n',' ')[:180]
    lines.append(f"| {r['record_id']} | {r.get('subject','')} | {r.get('proceeding_or_event','')} | {r.get('date','')} | {r.get('court_or_body','')} | {r.get('case_number','')} | {(r.get('plea_or_response') or '')[:80]} | {outcome} | {cls} | {r.get('source_ids','')} | {r.get('verification_status','')} |")

lines += ["", "## Individuals examined",
"### Anne Hamilton-Byrne (E002) and William (Bill) Hamilton-Byrne (E006)",
"- **US extradition (LP001/LP002):** Captured opinion text (*Matter of Extradition of Hamilton-Byrne*, 831 F. Supp. 287 (S.D.N.Y. 1993), S009 secondary host) records extradition sought on conspiracy to commit perjury/defraud charges and alleged falsification of birth certificates in that context; bail denial/revocation discussed. This is extradition-stage material, **not** an AU conviction. Official/PACER copy still preferred.",
"- **AU 1993–94 proceedings (LP003/LP004):** Secondary/reporting sources state initial conspiracy/perjury-related charges, later plea to false declaration/falsifying statutory declaration and fines (commonly reported A$5,000 each), with other counts dropped; **exact charges/statutes, plea terms, sentencing remarks, and discontinuance reasons remain unverified by primary AU records** (PDR001, C004). No child-abuse criminal conviction identified in collected workspace sources.",
"- **Civil matters (LP005–LP008):** Creese (LP005) **verified by retrieved primary documents** as settlement approved ([2022] VSC 153, 29 Mar 2022), A$600,000 inclusive of legal costs, **no admission of liability, no merits adjudication**. Crawford (LP006) filing reported, outcome unknown. Cook-Hamilton/Chan (LP007/LP008) reported outcomes unverified by primary records.",
"",
"### Peter Kibby (E014)",
"- Parliamentary testimony (S011 excerpts) and reporting (S010) indicate identification, arrest/charge with perjury and cooperation solicited/reported in Operation Forest context; **court disposition and any solicitor disciplinary outcome remain unknown/unverified** (LP013, PG006, PDR005). [1998] VSC 148 (S016) is a **civil property/vesting** matter confirming identity/context but **not** a perjury or disciplinary outcome.",
"",
"### Helen Buchanan (E019), Elizabeth Whitaker (E016), Margot MacLellan (E017), Joy Travellyn (E018)",
"- Welfare/social-security fraud convictions are **reported** in secondary compilations with amounts/periods (LP009–LP012) but **not confirmed by primary court records** in workspace (PDR004).",
"",
"### Other individuals",
"- No additional verifiable court/official criminal proceedings directly connected to The Family were established in reviewed workspace records beyond those registered. Allegations involving clinicians or other members remain allegations/leads absent primary findings (PG003–PG007).",
"",
"## Investigative questions (evidence-limited answers)",
"- **Allegations formally investigated:** Operation Forest investigated The Family-related matters (reported scope includes adoptions/false identities/documents, fraud/perjury; S005/S006/S010/S011 testimony/reporting) — **official mandate/scope records not obtained** (PDR006).",
"- **Charges resulting:** Extradition-requested charges reflected in S009; AU document-related charges reported (LP003/LP004, PDR001); Kibby perjury charge reported/testified (LP013, outcome unknown); welfare-fraud convictions reported (LP009–LP012). **Child-abuse charges not identified** in collected sources.",
"- **Charges unrelated to abuse allegations:** Document/false-declaration/perjury/welfare-fraud matters as recorded are distinct from adjudicated child-abuse offences (none identified).",
"- **Investigations discontinued / prosecution decisions documented:** Not documented in primary records obtained; attributed explanations appear in testimony/reporting but **not independently verified** (PG001–PG002, PG009).",
"- **Public accessibility:** Some court judgments obtained (S014, S016) and extradition opinion captured (S009). Key AU criminal/prosecutorial/disciplinary files not retrieved; access may require registry/archival/FOI or be restricted.",
"- **Professional disciplinary records:** Not located for Kibby or clinicians in workspace (PDR005, PDR008).",
"- **Missing records/unexplained gaps:** Yes — PDR001,PDR004,PDR005,PDR006,PDR011 and related records; reasons for non-prosecution not established by primary evidence.",
"",
"## Evidence limitations",
"No inference of corruption, influence, or deliberate concealment is made absent supporting evidence. Absence of located convictions/charges in workspace is not proof allegations are false; equally, allegations are not findings.",
"",
"## Outputs",
"- `data/phase5_criminal_proceedings.csv`",
"- `data/phase5_legal_outcome_crossref.csv`",
"- `reports/PHASE5_CRIMINAL_ACCOUNTABILITY_RECONSTRUCTION.md`"]
w('reports/PHASE5_CRIMINAL_ACCOUNTABILITY_RECONSTRUCTION.md', '\n'.join(lines))

# 5 Survivor evidence analysis
lines=[f"# PHASE 5 Survivor Evidence Analysis", f"**Date:** {today}", "",
"## Approach and safeguards",
"Publicly documented accounts were reviewed at index/summary level using existing workspace records. Testimony is treated as evidence of experience/allegation where stated, **not** as adjudicated fact unless supported by judicial findings. No graphic descriptions reproduced. No attempt made to identify private individuals. Public identities included only where already public in cited materials.",
"",
"## Indexed accounts/materials",
"| ID | Speaker/author (public) | Source(s) | Date/period | Direct experience | Corroboration | Court relevance | Conflicts/limitations |",
"|---|---|---|---|---|---|---|---|"]
for r in surv:
    lines.append(f"| {r['testimony_id']} | {r['author_or_speaker']} | {r['source_id']} | {r['publication_date']} / {r['relevant_historical_period']} | {r['direct_experience']} | {str(r['independently_corroborated'])[:120]} | {str(r['court_findings_relevant'])[:120]} | {str(r['conflicts_with_other_records'])[:100]} |")
lines += ["",
"## Themes examined (as publicly documented; non-graphic summaries)",
"- **Separation, identity and registration:** Public accounts and S009 extradition context allege/refer to false identities/birth certificates and irregular custody/adoption arrangements (A003, S001, S009, S011); primary AU adjudication details limited.",
"- **Physical/psychological abuse and coercive control:** Alleged in survivor testimony, reporting, and civil pleadings (A001, A005, T001, T003, T004, S001, S003, S014). **No merits adjudication** in recovered Creese materials; no child-abuse criminal conviction identified in workspace.",
"- **Sexual abuse allegations:** Appear in some public claims/pleadings as reported (e.g. S003 context) but are not detailed or adjudicated in recovered records; treated as **unadjudicated allegations** where referenced.",
"- **Medical treatment, medication, LSD allegations:** Reported in testimony/secondary sources (A002, S001, S008, S015); primary clinical/regulatory proof not obtained (EG006, PDR007/PDR008).",
"- **Living conditions, education, isolation, leaving, long-term consequences:** Described in public accounts (T001, S001) and reflected in proceedings context; corroboration varies and is often testimonial.",
"- **Contact with authorities:** 1987 raid/removal and later investigations documented/reported (S001, S005, S011, EV005, IA001).",
"",
"## Corroboration and limits",
"- Multiple public accounts and legal proceedings indicate allegations were made consistently in broad terms, but **consistency is not proof of adjudicated fact**.",
"- Absence of criminal conviction does not invalidate testimony; testimony alone does not establish legal findings.",
"- Key corroborating records (welfare/child-protection files, medical/inquest records, full Operation Forest materials, AU criminal outcomes) remain outstanding.",
"",
"## Outputs",
"- `data/phase5_survivor_testimony_index.csv`",
"- `reports/PHASE5_SURVIVOR_EVIDENCE_ANALYSIS.md`"]
w('reports/PHASE5_SURVIVOR_EVIDENCE_ANALYSIS.md', '\n'.join(lines))

# 6 Institutional accountability
lines=[f"# PHASE 5 Institutional Accountability", f"**Date:** {today}", "",
"## Scope",
"Reconstruction of documented/reported interactions with Victoria Police, child-protection/adoption systems, medical institutions (Newhaven context), courts, prosecutorial/government bodies, and parliamentary scrutiny based on `data/institutional_actions.csv`, `data/phase5_institutional_interactions.csv`, and related sources. Primary institutional files largely not obtained.",
"",
"## Interactions and decisions (recorded)",
"| ID | Institution | Period | Interaction/decision | Knowledge/action (as recorded) | Action taken | Unknowns | Verification |",
"|---|---|---|---|---|---|---|---|"]
for r in inst:
    lines.append(f"| {r['record_id']} | {r.get('institution','')} | {r.get('date','')} | {(r.get('action_or_event') or '').replace('|','/')} | {(r.get('what_known') or '')[:120]} | {(r.get('action_taken') or '')[:120]} | {(r.get('outstanding_questions') or '')[:120]} | {r.get('verification_status','')} |")
lines += ["",
"## Key questions (evidence status)",
"- **When authorities first received information / what received / complaints / interviews / medical concerns:** **Not established** in primary records obtained. Chronology suggests long period before 1987 intervention; prior reports/knowledge not documented in workspace (IA001, IA005, PG008).",
"- **Investigations opened/closed and documented reasons:** Operation Forest and 1987 intervention are reported; **mandate, closure, and non-prosecution reasons not documented by primary records** (IA002, IA003, PDR006).",
"- **Inter-agency communication and missed opportunities:** Possible but **not evidenced** as specific documented failures; remains an unresolved research question.",
"- **Official inquiries:** 2025–26 Victorian parliamentary inquiry heard The Family-related testimony (S005/S011, IA007) but subject-specific historical findings require full extraction; not a substitute for primary historical records.",
"",
"## Interpretation guardrails",
"A person/institution appearing in records does not establish complicity. Missing records do not establish cover-up. Failed or limited investigations do not automatically establish corruption. This report distinguishes **documented actions (as recorded/reported)**, **possible negligence/limitations (unresolved)**, **conflicting evidence**, and **unexplained gaps**; **no evidence of deliberate misconduct** is asserted as a finding.",
"",
"## Outputs",
"- `data/phase5_institutional_interactions.csv`",
"- `data/phase5_institutional_decision_timeline.csv`",
"- `reports/PHASE5_INSTITUTIONAL_ACCOUNTABILITY.md`"]
w('reports/PHASE5_INSTITUTIONAL_ACCOUNTABILITY.md', '\n'.join(lines))

# 7 Financial/property
lines=[f"# PHASE 5 Financial and Property Reconstruction", f"**Date:** {today}", "",
"## Scope and limits",
"Reconstruction limited to verifiable workspace records (S014, S016, S017 materials) and clearly labelled reported/unverified leads. No hidden ownership, bribery, payments, or control inferred from association or similarity.",
"",
"## Property records",
"| ID | Type | Subject | Date | Verification | Notes |",
"|---|---|---|---|---|---|"]
props = read_csv('data/phase5_property_records.csv')
for r in props:
    lines.append(f"| {r['record_id']} | {r['record_type']} | {r['subject_entities']} | {r['date']} | {r['verification_status']} | {str(r['notes'])[:140]} |")
lines += ["", "## Estate/probate (S017) — special attention",
"Source: PROV 9BF05092 / court file notation 18130/2019 (S017). Scans retrieved; **OCR and key fields NOT visually verified against images** (see `reports/S017_visual_verification_report.md`, `data/S017_*`).",
"",
"| Item | Description | Amount/value (transcribed) | Page refs (guide) | Status |",
"|---|---|---|---|---|"]
for r in estate:
    lines.append(f"| {r['item_id']} | {r['category']}: {str(r['description'])[:140]} | {r['amount_or_value']} | {r['page_refs']} | {r['verification_status']} |")
lines += ["",
"### S017 verification requirements (status)",
"- OCR vs scanned pages: **not completed** (no image-capable tooling); page images extracted for review.",
"- Material dates, monetary figures, names/aliases/signatures, grant limitation wording: **NOT VERIFIED** pending visual inspection (G01,G44-G46,G55-G56 etc.).",
"- Estate liabilities vs personal wealth: distinguished conceptually; values unverified.",
"- Beneficiaries vs asset controllers: not conflated; testamentary text not proof of control.",
"- Affidavit allegations vs judicial findings: treated as sworn assertions/record content only.",
"- Inconsistencies/missing pages: duplicates and inventory discrepancy documented as **NOT VERIFIED** (D001–D008); no inference of misconduct.",
"- Archival catalogue: record-level PROV metadata **unverified** (VPRS 17379 inferred). Missing originals/copy-probate **not** treated as forgery/tampering/criminal conduct.",
"",
"## Financial relationships (documented/reported only)",
"| ID | From | To | Type | Period | Verification |",
"|---|---|---|---|---|---|"]
fins = read_csv('data/phase5_financial_relationships.csv')
for r in fins:
    lines.append(f"| {r['relationship_id']} | {r['from_entity']} | {r['to_entity']} | {r['relationship_type'][:100]} | {r['date_or_period']} | {r['verification_status']} |")
lines += ["",
"## Outputs",
"- `reports/PHASE5_FINANCIAL_AND_PROPERTY_RECONSTRUCTION.md`",
"- `data/phase5_property_records.csv`, `data/phase5_financial_relationships.csv`, `data/phase5_estate_analysis.csv`"]
w('reports/PHASE5_FINANCIAL_AND_PROPERTY_RECONSTRUCTION.md', '\n'.join(lines))

# 8 Network connections
lines=[f"# PHASE 5 Network Connections Audit", f"**Date:** {today}", "",
"## Scope",
"Separate, evidence-first review of alleged external/network connections (including Freemasonry) as requested. No assumption and no dismissal without evidence.",
"",
"## Findings",
"| Claim ID | Person/organisation | Claimed relationship | Earliest source | Independently verified | Contradictory/absence evidence | Confidence |",
"|---|---|---|---|---|---|---|---|"]
for r in net:
    lines.append(f"| {r['claim_id']} | {r['exact_person_or_organisation']} | {r['claimed_relationship'][:120]} | {r['earliest_available_source']} | {r['independently_verified']} | {str(r['contradictory_evidence'])[:120]} | {r['confidence_rating']} |")
lines += ["",
"## Assessment",
"- **No publicly documented, verifiable evidence** was identified in the reviewed workspace sources establishing that specific members of The Family were Freemasons, held Masonic offices, or had documented institutional Masonic relationships relevant to the case.",
"- No reliable primary records of meetings, correspondence, or financial dealings evidencing a coordinated Masonic/network connection were located.",
"- General references to professionals or societal positions (where reported) do not constitute proof of coordinated wrongdoing or conspiracy.",
"",
"## Required evidence standard (for any future claim)",
"Each claim must specify person/organisation, exact relationship, earliest source, independent verification, contradictory evidence, and confidence rating. Shared membership, proximity, symbols, acquaintances, or unverified online claims are insufficient.",
"",
"## Output",
"- `data/phase5_network_claims.csv`",
"- `reports/PHASE5_NETWORK_CONNECTIONS_AUDIT.md`"]
w('reports/PHASE5_NETWORK_CONNECTIONS_AUDIT.md', '\n'.join(lines))

# 9 Operation Forest
lines=[f"# PHASE 5 Operation Forest Reconstruction", f"**Date:** {today}", "",
"## Known/reported information (workspace evidence)",
"- **Subject/mandate (reported):** Investigation into The Family-related matters including alleged illegal adoptions, false identities/birth registrations, document offences, fraud, perjury and related conduct (S005, S006, S010, S011, S014; IA002). **Official mandate documents not obtained.**",
"- **Timing (reported):** Commonly reported as commencing late 1989 (e.g. 11 Dec 1989 per secondary timeline, S006) and continuing into early 1990s; multi-year effort described in testimony/reporting (C006 unresolved).",
"- **Actions/outcomes (reported/partially evidenced):** Evidence compilation, international cooperation leading to 1993 arrests/extradition context (S009), and reported AU document-related charges/plea outcomes (LP003/LP004, unverified by primary AU records). Creese civil context and survivor accounts reference raid/investigation background. Peter Kibby cooperation/charge described in testimony (LP013, outcome unknown).",
"- **Recorded limits:** Parliamentary testimony (S011) describes resourcing constraints and document handling; claims not independently verified by primary records. No child-abuse convictions identified in workspace; reasons not documented by primary prosecutorial/police records.",
"",
"## Unavailable material and gaps",
"- Primary police files, briefs, warrants/seizure logs, interview indexes, prosecution decision records, and official summaries/reviews: **not obtained** (PDR006, PDR011, EG005).",
"- Any official explanation for historical record gaps: **not located**.",
"- FOI/access pathways and archive catalogue searches required (PROV/NAA/VicPol/child-welfare).",
"",
"## Assessment",
"Operation Forest can be described as a significant reported investigation associated with later extradition and document-related proceedings, but **its full scope, evidentiary holdings, and decision-making cannot be reconstructed** without primary records. No speculation about individual officers' motives is made.",
"",
"## Output",
"- `reports/PHASE5_OPERATION_FOREST_RECONSTRUCTION.md`"]
w('reports/PHASE5_OPERATION_FOREST_RECONSTRUCTION.md', '\n'.join(lines))

# 10 Archival discovery
search = read_csv('data/phase5_archival_search_log.csv')
lines=[f"# PHASE 5 Archival Discovery Report", f"**Date:** {today}", "",
"## Summary",
"Structured searches were conducted/logged using available in-session web access and prior recorded retrieval attempts. Key primary recoveries in project history include S014 Creese court documents and S016 [1998] VSC 148; S017 probate scans ingested from user-provided materials. Critical AU primary records remain not located in accessible form or restricted.",
"",
"## Search log",
"| Date | Database/source | Search terms | Results | Recovered | Unsuccessful | Access restrictions | Classification |",
"|---|---|---|---|---|---|---|---|---|"]
for r in search:
    lines.append(f"| {r['search_date']} | {r['database_or_source']} | {str(r['search_terms'])[:120]} | {str(r['relevant_results'])[:120]} | {str(r['relevant_documents_recovered'])[:100]} | {str(r['unsuccessful_searches'])[:100]} | {str(r['access_restrictions'])[:100]} | {r['classification']} |")
lines += ["",
"## Databases/targets (requested)",
"Trove, SLV, PROV, Supreme Court of Victoria public material, AustLII, parliamentary records, NAA, ABC archives, newspaper archives, academic repositories, books/documentaries: **partially attempted or indirectly referenced**; many require authenticated/manual access, have JS/catalogue barriers, or were not retrievable as primary documents in-session. Not-located items are classified as not located/not digitised/restricted/not indexed/unknown as appropriate — **not** asserted nonexistent.",
"",
"## Outputs",
"- `data/phase5_archival_search_log.csv`",
"- `reports/PHASE5_ARCHIVAL_DISCOVERY_REPORT.md`"]
w('reports/PHASE5_ARCHIVAL_DISCOVERY_REPORT.md', '\n'.join(lines))

# 11 Chronology
events = timeline.get('events',[])
lines=[f"# PHASE 5 Master Historical Chronology", f"**Date:** {today}", "",
"Reconciled from `data/timeline_events.csv` / `data/master_timeline.json` with source-basis and conflict notes. Dates are ranges or as recorded; not manufactured. See `notes/contradictions.md` (C001–C008).",
"",
"| Event ID | Date/range | Precision | Description | Sources | Source quality | Confidence | Conflicts |",
"|---|---|---|---|---|---|---|---|---|"]
for e in events:
    desc=(e.get('description') or '').replace('|','/').replace('\n',' ')[:220]
    lines.append(f"| {e['event_id']} | {e['date_or_range']} | {e['date_precision']} | {desc} | {e['supporting_sources']} | {e['source_quality']} | {e['confidence']} | {e.get('conflicting_dates','')} |")
lines += ["",
"## Key unresolved chronological issues",
"- C001/C002: 1987 raid date/site naming/count details vary across sources.",
"- C004: AU 1993–94 charge/plea/sentencing/discontinuance details require primary records.",
"- EV019/EV020 (S017): death/probate dates recorded in supplied probate copies but **pending visual verification**.",
"",
"## Outputs",
"- `data/phase5_reconciled_timeline.json`",
"- `reports/PHASE5_MASTER_HISTORICAL_CHRONOLOGY.md`"]
w('reports/PHASE5_MASTER_HISTORICAL_CHRONOLOGY.md', '\n'.join(lines))

# 13 Priority research gaps
lines=[f"# PHASE 5 Priority Research Gaps", f"**Date:** {today}", "",
"Ranked gaps prioritize historical importance, accountability relevance, availability/corroboration potential, and lawful retrievability. Scoring is transparent/qualitative where exact metrics unavailable; dramatic value not used as a criterion.",
"",
"| Gap/PDR | Priority | Question | Why it matters | Currently known | Missing evidence | Where to look | Access | Lawful route | Confidence in lead |",
"|---|---|---|---|---|---|---|---|---|---|"]
# sort: put key PDRs and S017-VV first by custom order
order={'PDR001':1,'PDR004':2,'PDR005':3,'PDR006':4,'PDR011':5,'PDR007':6,'PDR008':7,'PDR003':8,'PDR002':9,'PDR009':10,'PDR010':11,'PDR013':12,'S017-VV':0}
def keyf(r):
    gid=r.get('gap_id','')
    return (order.get(gid, 50), r.get('priority_score_or_rank',''))
for r in sorted(rg, key=keyf):
    lines.append(f"| {r.get('gap_id','')} | {r.get('priority_score_or_rank','')} | {str(r.get('question',''))[:120]} | {str(r.get('why_it_matters',''))[:140]} | {str(r.get('currently_known',''))[:120]} | {str(r.get('evidence_missing',''))[:120]} | {str(r.get('where_evidence_might_exist',''))[:120]} | {str(r.get('publicly_accessible',''))[:60]} | {str(r.get('recommended_lawful_retrieval_route',''))[:120]} | {str(r.get('confidence_in_lead',''))[:60]} |")
lines += ["",
"## Notes",
"- PDR001, PDR004, PDR005, PDR006/PDR011, PDR007/PDR008 remain highest-value for establishing verified legal/institutional outcomes.",
"- S017 visual verification is high-value and immediately actionable within workspace-held materials.",
"- All retrieval must be lawful (registries, archives, FOI/RTI where eligible, authorised access). No restricted/unofficial access.",
"",
"## Output",
"- `data/phase5_research_gap_rankings.csv`",
"- `reports/PHASE5_PRIORITY_RESEARCH_GAPS.md`"]
w('reports/PHASE5_PRIORITY_RESEARCH_GAPS.md', '\n'.join(lines))

print('reports_core_done')
