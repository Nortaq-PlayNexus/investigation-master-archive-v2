import csv, json, os

base = r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
today = "2026-11-15"
jp = os.path.join(base, 'journalist_package')
os.makedirs(jp, exist_ok=True)

def read_csv(p):
    with open(os.path.join(base,p), newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def read_json(p):
    with open(os.path.join(base,p), encoding='utf-8-sig') as f:
        return json.load(f)

def w(name, text):
    with open(os.path.join(jp, name), 'w', encoding='utf-8') as f:
        f.write(text.strip() + "\n")

sources = read_csv('data/phase5_source_integrity.csv')
legal = read_csv('data/phase5_criminal_proceedings.csv')
timeline = read_json('data/phase5_reconciled_timeline.json')
gaps = read_csv('data/phase5_research_gap_rankings.csv')

# EVIDENCE_INDEX.csv
with open(os.path.join(jp, 'EVIDENCE_INDEX.csv'), 'w', newline='', encoding='utf-8') as f:
    fn = ['source_id','title','type_class','date','author_institution','url_or_reference','retrieval_status','reliability','key_limitations','claims_or_value']
    wcsv = csv.DictWriter(f, fieldnames=fn)
    wcsv.writeheader()
    for s in sources:
        wcsv.writerow({
            'source_id': s.get('source_id',''),
            'title': s.get('full_title',''),
            'type_class': s.get('primary_secondary_tertiary',''),
            'date': s.get('publication_or_creation_date',''),
            'author_institution': s.get('author_or_originating_institution',''),
            'url_or_reference': s.get('original_url_or_archival_reference',''),
            'retrieval_status': s.get('document_complete_status',''),
            'reliability': s.get('reliability_assessment',''),
            'key_limitations': s.get('known_limitations',''),
            'claims_or_value': s.get('claims_supported','')
        })

# LEGAL_ACCOUNTABILITY_SUMMARY.md
lines = ["# Legal Accountability Summary", f"**Date:** {today}", "",
"This summary distinguishes allegations, investigations, charges, pleas, convictions, acquittals, civil findings, settlements, and unresolved outcomes. Reported outcomes without primary AU records are not treated as independently established convictions.", "",
"| ID | Defendant(s) | Matter (summary) | Period | Court/ref | Recorded outcome | Classification | Confidence |",
"|---|---|---|---|---|---|---|---|"]
for r in legal:
    matter = str(r.get('exact_charge','')).replace('|','/').replace('\n',' ')[:120]
    outcome = str(r.get('trial_outcome','')).replace('|','/').replace('\n',' ')[:140]
    cls = (str(r.get('category_note','')) + ' / ' + str(r.get('conviction_or_acquittal',''))[:80]).replace('|','/')
    lines.append(f"| {r.get('proceeding_id','')} | {r.get('defendant','')} | {matter} | {r.get('date_or_period','')} | {r.get('court','')} {r.get('case_reference','')} | {outcome} | {cls} | {r.get('confidence','')} |")
lines += ["",
"## Key confirmed points (within scope of retrieved records)",
"- **S009 (US extradition, 1993):** Captured opinion text records extradition sought on conspiracy to commit perjury/defraud charges and alleged false birth certificates; bail/risk findings stated. Extradition-stage only (official copy preferred).",
"- **S014 Creese [2022] VSC 153:** Settlement approved (A$600,000 inclusive of legal costs), **no admission of liability, no adjudication on merits** of abuse allegations.",
"- **S016 [1998] VSC 148:** Civil property/vesting judgment (Santiniketan/Ferny Creek) — not a perjury/disciplinary outcome.",
"",
"## Reported but not verified by primary AU records",
"- AU 1993–94 Hamilton-Byrne outcomes (fines/false declaration plea, dropped counts) — PDR001.",
"- Welfare-fraud convictions of Whitaker/MacLellan/Travellyn/Buchanan — PDR004.",
"- Kibby perjury charge disposition/disciplinary outcome — PDR005.",
"",
"No child-abuse criminal conviction identified in collected workspace sources; absence of located conviction is not proof allegations are false."]
w('LEGAL_ACCOUNTABILITY_SUMMARY.md', '\n'.join(lines))

# MASTER_CHRONOLOGY.md
lines = ["# Master Chronology (Condensed)", f"**Date:** {today}", "", "Dates/ranges and statuses as recorded; conflicts noted (C001–C008). S017-derived death/probate entries pending visual verification.", "",
"| ID | Date | Event | Sources | Status/confidence |",
"|---|---|---|---|---|"]
for e in timeline.get('events', []):
    desc = str(e.get('description','')).replace('|','/').replace('\n',' ')[:220]
    lines.append(f"| {e.get('event_id','')} | {e.get('date_or_range','')} ({e.get('date_precision','')}) | {desc} | {e.get('supporting_sources','')} | {e.get('source_quality','')} / {e.get('confidence','')} |")
w('MASTER_CHRONOLOGY.md', '\n'.join(lines))

# UNRESOLVED_QUESTIONS.md
def sort_key(r):
    gid = r.get('gap_id','')
    pri = 0 if gid in ['S017-VV','PDR001','PDR004','PDR005','PDR006','PDR011','PDR007','PDR008'] else 1
    return (pri, gid)
lines = ["# Unresolved Questions", f"**Date:** {today}", "", "Prioritized questions requiring lawful records/review. See `data/phase5_research_gap_rankings.csv` and PDRs.", ""]
for i, r in enumerate(sorted(gaps, key=sort_key), 1):
    lines.append(f"## {i}. {r.get('gap_id','')} — {r.get('question','')}")
    lines.append(f"- **Why it matters:** {r.get('why_it_matters','')}")
    lines.append(f"- **Currently known:** {r.get('currently_known','')}")
    lines.append(f"- **Missing:** {r.get('evidence_missing','')}")
    lines.append(f"- **Possible source/location:** {r.get('where_evidence_might_exist','')}")
    lines.append(f"- **Lawful route:** {r.get('recommended_lawful_retrieval_route','')}")
    lines.append("")
w('UNRESOLVED_QUESTIONS.md', '\n'.join(lines))

w('SOURCE_LIMITATIONS.md', f"""# Source Limitations
**Date:** {today}

## General
- Desk-based reconstruction from workspace materials; prior phase validations are not assumed correct.
- **Repetition is not corroboration:** multiple secondary sources repeating one report do not equal independent verification.
- OCR/extracted texts may contain errors; page-cited visual checks incomplete except where noted.
- S009 captured from secondary host mirror; official/PACER copy preferred.

## Critical pending verification
- **S017 (PROV 9BF05092 probate scans):** 57 pages retrieved but **no independent visual verification against scans** in-session. CL016–CL018, EV019–EV020, R026 and all transcribed names/figures/grant wording remain **pending visual verification**. Missing originals and inventory discrepancies must not be treated as evidence of wrongdoing.
- **AU criminal outcomes:** 1993–94 Hamilton-Byrne charges/pleas/sentences/discontinuance and member welfare-fraud convictions lack primary AU court records in workspace (reported only).
- **Kibby:** perjury charge disposition and any disciplinary outcome unknown (S016 is civil property matter only).
- **Operation Forest / institutional files:** primary mandates, decisions, raid/welfare/coronial/medical records not obtained; access may be restricted.

## Interpretation
- Allegations and testimony are not judicial findings. Civil settlements without admission/finding do not establish merits. Absence of located prosecution/conviction is not proof allegations are false.
""")

w('PRIVACY_AND_SOURCE_HANDLING.md', f"""# Privacy and Source Handling
**Date:** {today}

## Do not distribute without review
- Original scans, extracted page images, raw OCR, and full datasets may contain sensitive identifiers or unredacted personal information. Review/redact before any external sharing.
- Do **not** package or share the complete private research repository by default.

## Survivor and third-party privacy
- No attempt made to uncover or publish private identities of survivors, children, or unrelated family members. Use only identities already clearly public in cited records and only where relevant. Avoid graphic descriptions.

## Researcher privacy
- Do not include researcher residential address, school, private contact details, or unnecessary identifying information in external materials.

## Lawful/ethical handling
- No restricted documents obtained unlawfully. No contact, confrontation, doxxing, or publication of unverified allegations against identifiable living people. Any external communication, FOI, interviews, or disclosure requires explicit human approval and, given the researcher is young, review with a trusted adult.
""")

w('EXECUTIVE_BRIEFING.md', f"""# Executive Briefing — The Family (Lake Eildon Historical Investigation)
**Date:** {today} | **Phase 5 desk reconstruction**

## What the investigation concerns
A documentary, evidence-led examination of Anne Hamilton-Byrne and The Family/Santiniketan Park Association (including Kai Lama/"Uptop", Lake Eildon; Newhaven context; Operation Forest), focusing on organisation/membership, children raised in the group, allegations of abuse, institutional responses, and the historical legal record.

## Why it matters
Public-interest questions remain about the treatment of children, the adequacy and documentation of official responses, and why criminal accountability documented in accessible records appears limited relative to the seriousness of allegations reported over decades.

## Central investigative question
**Does the surviving historical record adequately explain the organisation's activities, the treatment of children, the responses of authorities, and the limited documented criminal accountability?** On current evidence: **not yet**. The record establishes some key procedural and civil milestones but leaves major factual, legal, and institutional questions unresolved due to missing primary records and unverified claims.

## What has been independently verified (within workspace scope)
- Retrieved primary court materials: Creese v Life for All Creatures [2022] VSC 153 and related notices (S014, PDFs/extracts) — settlement approved (A$600,000 inclusive of legal costs), **no admission of liability, no merits adjudication** of abuse allegations.
- Kibby v Santiniketan Park Association Inc [1998] VSC 148 (S016) — civil property/vesting findings (Santiniketan/Ferny Creek context); **not** a perjury/disciplinary outcome.
- US extradition opinion text captured (S009, secondary host) — records extradition sought on conspiracy to commit perjury/defraud charges and alleged false birth certificates; extradition-stage only (official/PACER copy preferred).
- Parliamentary testimony excerpts (S011) provide investigative recollections (testimony, requiring corroboration).
- PROV probate file scans for Anne Hamilton-Byrne (S017, 57 pages) ingested and forensically inventoried/mapped; **all transcribed particulars pending visual verification against scans**.

## What remains alleged or unverified
- Serious allegations of physical, psychological, sexual abuse and coercive control appear in testimony, reporting, and pleadings but are **not adjudicated on merits** in recovered records. **No child-abuse criminal conviction** identified in collected workspace sources.
- AU 1993–94 criminal outcomes for Hamilton-Byrnes and welfare-fraud convictions for associated members are **reported in secondary sources but not verified by primary AU court records**.
- Peter Kibby perjury charge disposition and any disciplinary outcome remain **unknown**.
- Newhaven/medical, adoption/child-protection, Operation Forest mandates/decisions, and many civil outcomes lack primary records.

## What the legal record establishes (and does not)
- Extradition and some civil/procedural matters are partially documented; civil settlements resolved claims without findings on merits.
- Gaps in primary AU criminal/prosecutorial records prevent confirmation of exact charges, pleas, sentences, discontinuance reasons, and accountability outcomes.

## Major institutional questions
When authorities first knew of concerns, what information was received, what actions were taken or not taken, and reasons for limited charges/prosecutions cannot be determined from records currently obtained. No finding of corruption or deliberate misconduct is made; gaps and attributed explanations remain unverified.

## New documentary material and probate (S017)
- S014 and S016 primary documents recovered/ingested; S017 scans and forensic registers created.
- S017 (as supplied, unverified visually): probate of copies materials for Anne Hamilton-Byrne (court notation 18130/2019) including will/codicil copies, grant/order context, recorded death 13 Jun 2019, executors Butcher/Dawes, inventory/liabilities references (incl. LFAC), and affidavits describing missing originals reportedly sent to England (2012). **None of these particulars are promoted to confirmed fact pending visual verification.** Missing originals or discrepancies are not evidence of wrongdoing.

## Further records to resolve outstanding questions
Highest priorities: PDR001 (AU 1993–94 criminal records), PDR004 (welfare-fraud court records), PDR005 (Kibby outcome/discipline), PDR006/PDR011 (Operation Forest/raid records), PDR007/PDR008 (inquest/medical regulatory), PDR002 official extradition copy, S017 visual verification.

## Evidence boundaries
Allegations ≠ findings; settlements ≠ liability findings; absence of located conviction ≠ proof allegations false. All major claims should be read with source limitations and unresolved-questions records.
""")

print('journalist_package_written')
