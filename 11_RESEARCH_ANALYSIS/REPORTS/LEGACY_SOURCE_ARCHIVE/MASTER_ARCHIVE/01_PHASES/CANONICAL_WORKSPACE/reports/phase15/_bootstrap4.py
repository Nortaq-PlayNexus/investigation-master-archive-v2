import os, csv
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
p15=os.path.join(base,'reports','phase15')

def w(name,content):
    with open(os.path.join(p15,name),'w',encoding='utf-8') as f: f.write(content)

w('PHASE15_EXECUTIVE_SUMMARY.md', r'''# Phase 15 Executive Summary

**Date:** 2026-11-16  
**Status:** **NOT COMPLETE — BOOTSTRAP/PRESERVATION COMPLETED, INVESTIGATION WORKSTREAMS NOT FULLY EXECUTED, NO NEW PRIMARY RECORDS RECOVERED**

## What was completed
- Created Phase 15 structure: `reports/phase15/`, `data/phase15/`, `reports/phase15/source_intake/`, `reports/phase15/agents/agent_01..15/`.
- Preserved full user-supplied Phase 15 directive and embedded Grok research dossier in immutable-style intake copy: `reports/phase15/source_intake/PHASE15_DIRECTIVE_AND_GROK_DOSSIER_INTAKE_2026-11-16.md` (SHA256 `1FFD92FCC9B89241DEF8EDC3B7A54915B1D1A48C85855C020DDD5E7FBC8CD3A0`, 48733 bytes). No separate `*grok*` source file found in workspace filename search.
- Rechecked integrity (scoped): S017 protected PDFs 3/3 hashes **MATCH**; Phase 11 protected baseline 206 **MATCH**, 0 mismatch, 0 missing. No protected originals/master registers/previous phase outputs modified.
- Preserved request statuses without duplication (NAA previously sent; PROV `PROV148202` submitted 16 Nov 2026; SDNY `PDR002` draft only/posting not confirmed; William and UK custodian requests draft only; Victoria Police FOI acknowledgement/processing delay recorded 2026-11-16 with OVIC/subpoena contacts noted as reference only; LexisNexis CourtLink and Archival Access Victoria previously contacted by user).
- Created core registers: `GROK_CLAIM_REGISTER.csv` (48 entries covering dossier sections 4.1–4.8, 5–11, custodians/status/media/audit issues), `PRIMARY_RECORD_RECOVERY_MATRIX.csv`, `MISSING_DOCUMENT_REGISTER.csv`, `SOURCE_REGISTER.csv`, `CONTRADICTION_REGISTER.csv`, `ARCHIVAL_CUSTODIAN_REGISTER.csv`, `MEDIA_AND_DOCUMENTARY_LEAD_REGISTER.csv`, `REQUEST_STATUS_REGISTER.csv`, `SEARCH_LOG.csv`, `AGENT_OUTPUT_REGISTER.csv`, `PHASE15_INTEGRITY_REPORT.md`.

## Central question status (9 July 1993 ~400-page package)
- **Unresolved / not recovered.** No contents, affiant identities, exhibit inventory, filing/receipt/custody/transfer chain, or duplicates verified. S009 remains secondary capture (not PACER-certified). Package must not be equated with full formal extradition request, supplementary evidence, or Victorian prosecution brief without records.

## Grok dossier audit (initial)
- All embedded Grok claims treated as **unverified leads/assertions pending primary/authoritative verification** unless previously supported by preserved workspace sources (limited). Key high-risk items: $5k fine/final outcome attribution, Count 2 post-duplicity outcome, affiant identities, Kibby statement details/inclusion, 1989 report recovery/causation, raid details, treaty operative text, and Hansard exact wording (not retrieved).

## Blockers
- No authenticated PACER/SDNY/NARA/FRC/court/agency/archive/BDM/land/probate or subscription/licensed/on-site access; no vision/OCR tooling for S017 visual verification.
- Full 15-agent recovery workstreams not executed to completion in this session; no primary documents located/recovered.

## Integrity
- No new requests submitted; no fees paid; no agencies/individuals contacted; no private/confidential/restricted access attempted.
''')

w('PHASE15_FULL_INVESTIGATION_REPORT.md', r'''# Phase 15 Full Investigation Report

**Status:** NOT COMPLETE — bootstrap preservation and register creation only. No new primary records recovered.

## 1. Preservation and integrity
- Full Phase 15 directive and embedded Grok dossier preserved: `reports/phase15/source_intake/PHASE15_DIRECTIVE_AND_GROK_DOSSIER_INTAKE_2026-11-16.md` (SHA256 `1FFD92FCC9B89241DEF8EDC3B7A54915B1D1A48C85855C020DDD5E7FBC8CD3A0`). No separate Grok source file found in workspace.
- S017 hashes unchanged (part00001-3 MATCH). Scoped Phase 11 baseline recheck: 206 MATCH / 0 mismatch / 0 missing.
- Protected originals, master/shared registers, `sources/originals/`, `sources/extracted_text/`, prior phase outputs: not modified.

## 2. Central question
**What was in the ~400-page Australian Government evidentiary package presented 9 July 1993 (S.D.N.Y.)?**
- Current evidence: reported in published judgment/secondary capture S009 only (affidavit by AU police officer, affidavit by AU solicitor, numerous exhibits). Not recovered, not examined, not PACER-certified. Affiants unidentified; exhibit inventory/contents/custody/filing status/duplicates unknown. Must distinguish original extradition request, supporting/supplementary evidence, 9 July presentation, and Victorian prosecution materials.

## 3. Grok dossier handling
- Entire embedded dossier represented in `GROK_CLAIM_REGISTER.csv` (48 claim/audit entries). Claims classified as reported/unverified/lead/partially supported context where applicable; none treated as independently established primary fact absent verification.
- Priority unresolved audits: Hansard 20 Oct 2025 exact text; 1989 de Man report; Operation Forest files/identifiers; Kibby 365-page statement; NZ birth/declaration records; Vic prosecution/sentencing/final orders; Count 2 post-duplicity outcome and reported $5k fines; extradition chronology/affiants/package custody; Kai Lama title chain; treaty/protocol operative text.

## 4. Records recovery and custodians
- See `PRIMARY_RECORD_RECOVERY_MATRIX.csv`, `MISSING_DOCUMENT_REGISTER.csv`, `ARCHIVAL_CUSTODIAN_REGISTER.csv`, `REQUEST_STATUS_REGISTER.csv`. Priority: SDNY paper file/package; AU transmission/authorisation records; affiant affidavits/exhibits; Operation Forest identifiers/1989 report; Kibby statement; Vic DPP/court records; NZ records; Kai Lama title; final report/royal commission evidence; media/documentary leads.
- No requests sent/duplicated. Vic Police FOI acknowledgement recorded (processing delay) — not confirmation of existence/holding; OVIC/subpoena contacts reference only.

## 5. Agent workstreams (agent_01–15)
- Folders and status files created under `reports/phase15/agents/`. All **NOT_COMPLETED (bootstrap only)**. No new primary documents located. Detailed outputs required: US court file recovery, AU extradition records, Operation Forest records, 1989 report, Kibby statement, NZ birth records, Vic court records, affiant identification, Kai Lama property, media/documentary leads, historical reconstruction, treaty/legal audit, red-team, cross-agency mapping, Grok findings audit.

## 6. Evidence assessment
- **Verified in-session (Phase 15):** intake preservation/hash, S017 hash matches, scoped baseline match, preserved request statuses.
- **Not recovered:** 400-page package, affidavits/exhibits, Operation Forest primaries, 1989 report, Kibby statement, NZ/Vic primary files, SDNY paper file confirmation.
- **Not retrieved/verified:** Hansard PDF, full [1995] 1 VR 129 text, Catanzariti full text, treaty consolidated operative text, primary sentencing/outcome records.

## 7. Conclusion
Phase 15 cannot be marked complete. Useful groundwork preserved (intake, registers, recovery matrix, custodian map, audit flags), but core investigative objective remains unmet pending primary-record access and full workstream execution.
''')

w('GROK_RESEARCH_FORENSIC_AUDIT.md', r'''# Grok Research Forensic Audit

**Source:** Preserved intake `reports/phase15/source_intake/PHASE15_DIRECTIVE_AND_GROK_DOSSIER_INTAKE_2026-11-16.md` (SHA256 `1FFD92FCC9B89241DEF8EDC3B7A54915B1D1A48C85855C020DDD5E7FBC8CD3A0`).  
**Register:** `GROK_CLAIM_REGISTER.csv` (48 entries covering all embedded dossier sections).

## Audit approach
- Treated Grok dossier as a separate research contribution requiring forensic verification; assertions not adopted as fact.
- No primary/authoritative sources retrieved and verified in-session during this Phase 15 bootstrap beyond preserved workspace context; therefore most dossier claims remain **unverified / not retrieved / not recovered / lead**.
- Prior-phase findings preserved (e.g. 400-page package reported not recovered; S017 anomalies transcription-only).

## Key findings
| Area | Dossier assertion (summary) | Audit status | Notes |
|---|---|---|---|
| Hansard 20 Oct 2025 | Lex de Man/Ben Shenton testimony details incl. 1987-89 chronology, Operation Forest, Kibby ~365pp, royal commission recommendation | UNVERIFIED_NOT_RETRIEVED | Official PDF not retrieved; exact wording/pages required. Sensitive causation statement must remain attributed only. |
| 400-page package | Presented 9 July 1993 with AU police officer + AU solicitor affidavits and exhibits | REPORTED_NOT_RECOVERED | Consistent with prior phases/S009 secondary capture; contents/affiants/custody unknown. |
| Affiants | Two unnamed affiants | UNRESOLVED | Must not guess; Kibby not assumed solicitor. |
| 1989 de Man report | Mid-1989, ~2 weeks, recommended taskforce, led to Operation Forest | NOT_RECOVERED_UNVERIFIED | Primary report and circulation/approval records not located. |
| Kibby statement | ~365 pages handwritten, ~3 months cooperation c.1990, important to document fraud | NOT_RECOVERED_UNVERIFIED | Length/format/status/inclusion in extradition package unverified. |
| Operation Forest files | Operational files/brief/exhibits/running sheets/final report not publicly located | NOT_LOCATED_IN_PUBLIC_SOURCES | Not proof of non-existence; custodians/transfers require investigation. |
| [1995] 1 VR 129 | Case stated; Count 1 extra-territorial; Count 2 valid in principle but bad for duplicity; specialty unnecessary to determine | UNVERIFIED_PENDING_FULL_TEXT | Full judgment not retrieved in-session; holdings/outcome must be checked against actual text. |
| Final outcome/$5k fines | Anne and William each received A$5,000 fines (repeated) | UNVERIFIED_HIGH_PRIORITY | Primary sentencing/orders not recovered; risk of misattribution to SCV decision. |
| NZ birth matter | Alleged false triplet registrations 1984 using NZ declarations/affidavits | REPORTED_ALLEGATION_REQUIRES_PRIMARY_VERIFICATION | Distinguish particulars from established facts; recover NZ primary records. |
| Kai Lama/Uptop | Main children’s compound, Bolte/Taylor Bay refs, used until Aug 1987 | UNVERIFIED_NOT_ESTABLISHED | Primary property identity/title chain not reconstructed. |
| Treaty/legal | 1974 treaty + 1990 Protocol operative issues; Extradition Act 1988 refs | REQUIRES_AUTHORITATIVE_VERIFICATION | Consolidated operative text and correct statutory framing required. |
| Request statuses | NAA sent, PROV148202 submitted, SDNY draft, VicPol ack etc. | CARRIED_FORWARD_PRESERVED | No duplicates/submissions made. |

## Contradictions/flags
- DOB transcription conflict (S017 30 Dec 1921 vs S002 31 Dec 1921) unresolved.
- William death 16 May 2001 vs probate granted 3 Oct 2000 anomaly unresolved (not fraud evidence).
- 2019 inventory $0.00 discrepancy unresolved.

## Conclusion
Dossier provides structured leads but is not a substitute for primary records. Phase 15 must independently retrieve/verify each material claim (especially Hansard, court files, sentencing outcomes, affiants, and package contents/custody) before acceptance.
''')

# Per-topic reports (evidence-bounded)
topics = {
'US_EXTRADITION_PACKAGE_RECOVERY_REPORT.md': ('US Extradition Package Recovery', 'MD-001/PRM-001', 'NOT RECOVERED. ~400 pages presented 9 July 1993 reported (S009 secondary). Affidavits (AU police officer, AU solicitor), numerous exhibits, index/custody/filing/transmission/duplicates unknown.'),
'SDNY_COURT_FILE_INVESTIGATION.md': ('SDNY Court File Investigation', 'PRM-001/MD-011', 'NOT CONFIRMED EXAMINED. No authenticated PACER/docket/file access in-session. CourtListener previously showed no public entries/docs (not proof of absence). Distinguish no electronic index from paper file held/transferred/unavailable/destroyed. Verify current SDNY records contacts; draft request only.'),
'AUSTRALIAN_EXTRADITION_TRANSMISSION_REPORT.md': ('Australian Extradition Transmission', 'MD-002/PRM-002', 'NOT LOCATED. Formal request, authorisation, diplomatic transmission, supporting/supplementary evidence and AU copies not recovered. NAA previously sent; no confirmed holdings.'),
'OPERATION_FOREST_RECORDS_INVESTIGATION.md': ('Operation Forest Records', 'MD-007/PRM-003', 'NOT LOCATED IN PUBLIC SOURCES. No operational files/brief/running sheets/exhibit registers/property receipts/final report/taskforce file number identified. Vic Police FOI ack 2026-11-16 (processing delay) is not confirmation of existence/holdings.'),
'LEX_DE_MAN_1989_REPORT_RECOVERY.md': ('Lex de Man 1989 Report Recovery', 'MD-006', 'NOT RECOVERED/UNVERIFIED. Report, drafts, memos, circulation, approval, taskforce establishment records not located. Hansard 20 Oct 2025 not retrieved for exact wording.'),
'PETER_KIBBY_STATEMENT_RECOVERY.md': ('Peter Kibby Statement Recovery', 'MD-008/PRM-004', 'NOT RECOVERED/UNVERIFIED. ~365-page handwritten statement, preparation period, signature/witness/exhibit status, annexures, copies, and use in extradition/prosecution unconfirmed. Do not assume inclusion in 400-page package.'),
'AFFIANT_IDENTIFICATION_REPORT.md': ('Affiant Identification', 'MD-003/MD-004/GROK-6.1-004', 'UNRESOLVED. Australian police officer and Australian solicitor affiants unidentified. No guessing; Peter Kibby must not be assumed solicitor.'),
'VICTORIAN_PROSECUTION_RECORDS_REPORT.md': ('Victorian Prosecution Records', 'MD-009/PRM-005', 'NOT RECOVERED. Presentment, case-stated docs, agreed facts, submissions, sentencing remarks, final orders and complete court/DPP files not obtained. [1995] 1 VR 129 full text unretrieved in-session; reported $5k fines and post-duplicity outcome unverified.'),
'NEW_ZEALAND_BIRTH_RECORDS_REPORT.md': ('New Zealand Birth Records', 'MD-010/PRM-006', 'NOT RECOVERED. NZ birth entries, applications, declarations/affidavits, corrections, correspondence for three children not obtained. Access/privacy restrictions likely; lawful routes only.'),
'KAI_LAMA_PROPERTY_INVESTIGATION.md': ('Kai Lama Property Investigation', 'MD-012/PRM-007', 'NOT ESTABLISHED. Historical address/lot-plan/title/ownership/transfers/encumbrances/warrants not reconstructed from primary records. Distinguish from Santiniketan/Olinda; no trespass or private contact.'),
'TREATY_AND_LEGAL_FRAMEWORK_AUDIT.md': ('Treaty and Legal Framework Audit', 'GROK-7.1-001/002', 'REQUIRES AUTHORITATIVE VERIFICATION. 1974 treaty and 1990 Protocol consolidated operative text on 9 July 1993 not verified in-session; Art XI/XIII, Extradition Act 1988 framing, and distinction between request/supporting/supplementary evidence require primary/legal-source confirmation.'),
}
for fn,(title,refs,body) in topics.items():
    w(fn, f'# {title}\n\n**Date:** 2026-11-16  \n**Status:** Evidence-bounded; no new primary records recovered.  \n**Refs:** {refs}\n\n## Findings\n{body}\n\n## Sources/constraints\n- Preserved intake and prior phases (S009 secondary, Phase 11-14 registers). No authenticated court/agency/archive/BDM/land/probate or subscription access in-session.\n- Next actions: targeted custodian/record recovery per `PRIMARY_RECORD_RECOVERY_MATRIX.csv` and `PHASE15_NEXT_ACTION_PLAN.md` (draft requests only).\n')

w('PHASE15_RED_TEAM_REVIEW.md', r'''# Phase 15 Red-Team Review

## Status
Bootstrap-level audit only. Full workstream evidence not available; conclusions constrained accordingly.

## Key challenges / non-negotiable controls applied
- No claim accepted from Grok dossier without independent verification; all treated as unverified/lead unless supported by preserved workspace evidence.
- 400-page package: reported ≠ recovered; presentation ≠ filed; not assumed to be formal request, complete package, or prosecution brief. Affiants not guessed.
- Kibby statement: existence/details/inclusion in extradition package not assumed.
- Final outcome: $5k fines and conviction pathway not asserted without primary sentencing/orders; Count 2 "valid in principle but bad for duplicity" not treated as conviction.
- NZ/Vic allegations: particulars distinguished from established facts/judicial findings.
- Absence online/public index ≠ absence/destruction; Vic Police acknowledgement/delay ≠ confirmation of records.
- No external contact/requests/submissions/fees; no private/confidential access.

## Answers to Phase 15 final questions (current evidence state)
1-16,18-19: **Unresolved/unknown from primary records in-session.** Insufficient recovered documents to confirm package identity/filing/supplementary status/completeness, affiants, Kibby inclusion, 1989 report/Op Forest file number, prosecution brief, NZ originals, final outcome, presentment/orders, royal commission recommendation, or Kai Lama title.
17. Possible other copy-holders include AGD, DPP, Victoria Police, courts, US DOJ/OIA/USAO/State, NARA/FRC — **leads only, unconfirmed**.
20. Five most promising next steps: (1) SDNY records/NARA-FRC recovery path for 93 Cr Misc 1 and 9 July 1993 materials; (2) retrieve/verify Hansard 20 Oct 2025 PDF and full [1995] 1 VR 129 + primary sentencing/orders; (3) targeted AGD/NAA transmission/authorisation record requests (drafts); (4) Operation Forest file identifiers/series via PROV148202 response and VicPol historical records pathways; (5) lawful NZ BDM/Archives and Vic land-title primary searches.
''')

w('PHASE15_QA_REPORT.md', r'''# Phase 15 QA Report

- Intake preserved and hashed: **yes** (`1FFD92FCC9B89241DEF8EDC3B7A54915B1D1A48C85855C020DDD5E7FBC8CD3A0`).
- Grok dossier represented in claim register: **yes** (`GROK_CLAIM_REGISTER.csv`, 48 entries; sections 4.1–4.8, 5–11, custodians/status/media/leads/audits).
- Protected files/registers/previous outputs modified: **none recorded**.
- S017 hashes: **3/3 MATCH**. Baseline recheck (scoped): **206 MATCH, 0 mismatch, 0 missing**.
- Request statuses preserved, no duplicates sent: **yes**.
- New primary records recovered: **no**.
- Agent workstreams 01–15 fully executed with evidence outputs: **no (bootstrap only)**.
- Required 28 deliverables present: **files created**, but several are evidence-bounded bootstrap reports pending full investigation/access.
- Overall Phase 15 completion standard met: **NO**.
''')

w('PHASE15_NEXT_ACTION_PLAN.md', r'''# Phase 15 Next Action Plan

**All external actions draft-only; require explicit human + trusted-adult approval. No submissions, fees, commitments, or contacts.**

## Immediate (in-workspace / accessible)
1. Retrieve and preserve official Victorian Parliament Hansard PDF for 20 Oct 2025 hearing (Lex de Man, Ben Shenton); extract exact wording/pages and update `GROK_CLAIM_REGISTER.csv`.
2. Retrieve and audit full authoritative text of *Re Anne Hamilton-Byrne and Others* [1995] 1 VR 129 / [1995] VicRp 8 and identify primary sentencing/final order records.
3. Expand `GROK_CLAIM_REGISTER.csv` to one-row-per-atomic-claim where needed and complete source/quotation/page fields from retrieved primaries.
4. Complete agent_01–15 detailed investigation notes from accessible public sources with citations and strict evidence classifications.

## Priority primary-record recovery (draft requests / lawful access)
1. **SDNY/NARA:** 93 Cr Misc 1 (VLB) paper file, 9 July 1993 materials, exhibit index, affidavits, orders, certification/surrender docs; verify contacts; search FRC/accession/catalogue entries.
2. **AU transmission:** AGD/NAA/US agency records for formal request, authorisation, diplomatic transmission, supplemental evidence, copies.
3. **Operation Forest/Vic:** file identifiers/series/taskforce register, 1989 de Man report chain, final report, exhibit/running records (track PROV148202 and VicPol FOI; historical access routes).
4. **Kibby statement & prosecution:** custody/exhibit/use in DPP/court/extradition records.
5. **NZ:** lawful access routes for birth registrations/declarations/affidavits/corrections (privacy-restricted).
6. **Kai Lama:** legitimate land-title/archival reconstruction.

## Verification gates
- Confirm affiant identities only from original documents.
- Confirm final criminal outcomes only from primary court/sentencing records.
- Mark each documentary-chain arrow as supported or unresolved.
''')

print('reports written')
