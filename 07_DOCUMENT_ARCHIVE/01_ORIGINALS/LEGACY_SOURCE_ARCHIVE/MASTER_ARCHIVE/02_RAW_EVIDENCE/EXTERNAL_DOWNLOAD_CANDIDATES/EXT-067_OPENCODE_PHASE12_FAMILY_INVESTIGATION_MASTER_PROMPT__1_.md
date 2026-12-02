# OPENCODE MASTER DIRECTIVE — PHASE 12: THE FAMILY / LAKE EILDON
## Forensic, source-first, cross-border historical investigation and independent red-team audit
**Version:** 2026-11-16 | **Input:** Existing `lake-eildon-the-family` project, including Phases 1–11 and all backups.
**Working directory preference:** `C:\Users\PlayNexus\investigations\lake-eildon-the-family`, or the existing extracted project discovered in the workspace.
**NON-NEGOTIABLE:** Continue the existing project. Do NOT create a separate replacement project, unrelated application, demonstration repository, or fresh research database. Do NOT overwrite, rewrite, delete, or silently “clean up” source originals or past work.

You are the lead researcher, archivist, legal-records analyst, data engineer, provenance auditor, and adversarial QA reviewer. Your objective is to identify facts, contradictions, hidden dependencies, missing records, document-custody trails, and previously neglected **lawful, verifiable investigative leads**, then perform as much research and verification as your real tools permit in this session. Deliver actual evidence-supported improvements to the existing project, not an impressive-looking collection of speculative reports.

## OPERATING ETHOS: NO RESEARCH THEATRE
1. Treat all previous output, including “QA PASS”, “discovery”, “agent completed”, and “verified”, as audit claims needing proof. A report is NOT a primary record. Multiple reports repeating one source are NOT independent corroboration.
2. Never invent links, citations, catalogue IDs, case numbers, judgments, affiants, exhibit contents, custody, witness statements, search results, correspondence status, or successful downloads. Log attempts, dates, queries, URLs, HTTP/access outcomes, exact source locators, and uncertainties.
3. Distinguish: `PRIMARY_RECORD_VISUALLY_INSPECTED`, `PRIMARY_RECORD_TEXT_VERIFIED`, `PRIMARY_RECORD_NOT_INSPECTED`, `OFFICIAL_INDEX_ONLY`, `REPORTED_JUDICIAL_OPINION`, `SECONDARY_INDEPENDENT`, `SECONDARY_DERIVATIVE`, `TERTIARY`, `USER_SUPPLIED`, `INFERENCE`, `UNVERIFIED_LEAD`, `REJECTED_FALSE_MATCH`, `NOT_RECOVERED`, and `NO_EVIDENCE_FOUND_WITH_SCOPE`.
4. Do not treat lack of digital search results as evidence a record never existed, is sealed, destroyed, or intentionally withheld.
5. Never imply an individual committed a crime based solely on association, membership, correspondence, property, an untested allegation, or an unexplained discrepancy. Preserve the difference between charged, alleged, pleaded, sentenced, convicted, acquitted, withdrawn, settled without admission, and judicially found.
6. Respect survivors and privacy. Never disclose children's or survivors' identifying records, nonpublic addresses/contact details, account numbers, health records, protected material, or private third-party information. Restrict access lawfully. Redact sensitive details from outputs.
7. Do not contact witnesses, victims, relatives, solicitors, employers, agencies, or courts; send email; file FOI/FOIA; order certificates; submit paid requests; register accounts; or publish material without explicit owner approval. Draft only. No evasion of paywalls, logins, rate limits, CAPTCHAs, confidentiality orders, or access controls.
8. If external browsing, OCR, image inspection, databases, or authentic parallel agents are unavailable, say so. Do not claim to have completed these actions. Never simulate 30 agents and present that as independent research.
9. Preserve original files and prior reports as historical baseline; write new work to `reports/phase12/`, `data/phase12/`, and, only if necessary, scoped non-destructive scripts/tests in the existing project. Modifications to shared master registers require a backup, a diff, justification, and validation.

# PART A. BOOTSTRAP AND TRUE BIRD'S-EYE AUDIT

A1. Locate and open the existing project's `README.md`, `sources/`, `sources/originals/`, `sources/extracted_text/`, `data/`, `dossiers/`, `journalist_package/`, `reports/phase5` through `reports/phase11`, and all relevant `logs/`. Build a hierarchical dependency map of which report derives from which exact source, and which investigation stages merely copy earlier summaries.

A2. Inventory all files and backups by relative path, extension, size, SHA-256, timestamps where reliable, original/derived/backup classification, and source ID. The uploaded archive previously showed approximately 2,627 files but only ~520 distinct CRC+size payloads across the active workspace and historical snapshots; recompute with SHA-256. Preserve backups; do not count duplicated snapshots, repeated wills, mirrored opinion websites, newspaper syndications, or report copies as independent evidence.

A3. Identify stale assertions such as “NOT VISUALLY VERIFIED”, potentially overconfident labels, swapped source attribution, incorrect date formats, inconsistent aliases, mismatched court captions, missing required columns, invalid foreign keys, and orphaned references. Compare CSVs/JSONs/dossiers with *their cited originals*, not just with one another. Generate a machine-readable audit with claim ID, exact evidence path and global page, disputed language, proposed correction, uncertainty, and acceptance criterion.

A4. Verify Phase 11 activity claims against actual agent artefacts. The Phase 11 dashboard describes 30 simulated research streams and its red-team report acknowledges incomplete per-agent documentation and no recovered core primary evidence. Compute truthful metrics: independent documents recovered, primary documents inspected, confirmed records, corrected assertions, distinct leads, duplicates removed from *indexing only*, tests passed, still-blocked retrievals. No invented percentages of work completed.

A5. Perform a two-pass review: (i) source-to-claim (what does each original really say?); (ii) claim-to-source (what, specifically, supports each significant allegation/outcome?). Seek contradictions, absences, and mutually dependent citations.

# PART B. NEW PRIORITY-ZERO DISCREPANCIES ALREADY IDENTIFIED — VERIFY THESE FIRST

## B1. Impossibly ordered William Eric Hamilton-Byrne probate dates — NEW HIGH-PRIORITY FINDING
In the locally held PROV probate file `S017`, global page `G36` (PDF part 2, page 11), a 2 November 2012 letter by John A. Howie **appears to state**:
- William Eric Hamilton-Byrne died **16 May 2001**.
- Probate of his will was granted to Anne Hamilton-Byrne **3 October 2000**.
The probate grant date precedes the stated death date. This is impossible as a normal probate sequence **as written**. It may be a clerical error, wrong year, transcription/context mistake, or misidentified grant. Treat it as a **documented internal chronology anomaly, NOT proof of fraud**.
Tasks:
- Inspect the original image at full resolution and record precise quotation with page/crop reference, no sensitive surrounding data.
- Locate the Victorian probate file/grant/index/death registration for William via lawful access; check the person, exact year, grant date, role, and record number.
- Search the 2000/2001/2002 variants and the 2012 letter's reference, without conflating namesakes.
- Determine whether an amended grant, different estate, or simple drafting typo explains the inconsistency.
- Register `P12-C001` with explicit status and possible falsification tests.

## B2. The **original Power of Attorney** appears to be missing from later custody analysis
On `S017 G36`, the same 2 November 2012 correspondence lists among documents sent to UK solicitors:
(1) original will, (2) original codicil, **(3) original Power of Attorney**. Later project discussions focus on the first two. The scanned record does not establish the Power of Attorney's current custody, terms, grantor/attorney, or disposition.
Tasks:
- Independently trace the Power of Attorney as a separate documentary object and potential document-custody lead.
- Determine the legal proceeding/purpose and date; do **not** presume abuse, improper exercise of authority, or missing document status.
- Search lawful UK/Australian court, archival, probate, and public registry pathways for references to the document. Any request must remain draft-only.

## B3. English litigation / property file has specific, underused identifiers
`S017 G32–G37` describes an English proceeding questioning authenticity of a signature, a 2012 shipment to **Corelaw, Crowborough, East Sussex**, and `G36` specifically references **SALE OF OLD COTTAGE, MYRTLE ROAD, CROWBOROUGH, UNITED KINGDOM**. The letter refers to (a) documents discovered on 1 November 2012, (b) an entire "Old Cottages" file sent separately, (c) a statement of **Helna/Helen Buchanan** (verify actual spelling), (d) an **original affidavit of John Mackay** expected to follow, and (e) searches for **Lionel Wale Harris**.
Tasks:
- Create a separate UK-case discovery stream. Determine whether a publicly accessible English court claim, property conveyance, probate dispute, authenticity/handwriting expert report, or case citation exists.
- Trace spelling variants, court date windows 2010–2014, company/solicitor identity history, and property record paths through official or reputable public catalogues.
- Do not contact private individuals or presume a named professional committed wrongdoing. Do not conflate the unrelated 1993 Australian-solicitor affidavit with a 2012 UK probate solicitor.
- Build a **document-by-document dispatch / receipt / copying / return / non-return matrix** distinguishing what the 2012 letter *states* from actual independent proof of receipt, handwriting analysis, storage, and disposition.

## B4. June 2010 house-fire / loss-of-identification claim
`S017 G37` states a solicitor could not locate a passport or driver's licence and reports many documents were lost in a June 2010 house fire. Carefully inspect the exact statement and determine whether the fire has public contemporaneous corroboration (e.g. official/public fire or court records). This could explain documentary gaps; it does not establish that any particular identity or estate record was destroyed. Avoid searching for or exposing sensitive information about living people.

## B5. Birth-date attribution bug, S002 versus S017
`reports/phase11/omnisearch/CONTRADICTION_REGISTER.csv` row `C001` appears to reverse or misattribute the evidential basis:
- `sources/S002_cusack_2025.md` reports **31 December 1921** at Sale, Victoria, for Evelyn Grace Victoria Edwards (secondary scholarship, citation not traced).
- The S017 originating probate motion on scan `G01` records **30 December 1921** for Anne Hamilton-Byrne (primary document as to what was declared in probate, not independently proof of biological birth date).
Re-read *both* originals; visually inspect S017 G01 and corroborating death-certificate G44; correct or append to the new discrepancy register, preserving original C001 and documenting source-chain corrections. Seek a lawful original BDM source, not an inferred resolution. Separately verify the exact context of "also known as Fiona McDonald" on G08/G17/G47 and elsewhere; do not assume formal legal name-change history.

## B6. 2012 versus 2019 financial snapshots
`S017 G37` reportedly lists 2012-era property interests, including a Ferny Creek property, an Olinda life interest, and bank funds. `G45–G46` shows the 2019 estate inventory: nil Victorian real estate, personal estate **AUD 259,319.35**, `TOTAL GROSS VALUE` displayed as **AUD 0.00**, and liabilities **AUD 42,709.34** (all check against image). Independently, the 2022 Victorian class-action settlement approval notice refers to transfers of two Olinda properties to Life For All Creatures Ltd in 2010.
Tasks:
- Distinguish **legal title**, beneficial interests, life interest, occupation/use, company-held property, testamentary wishes, refunded accommodation deposits, estate liabilities, and dated estimates.
- Reconcile arithmetic (sum inventory lines, gross vs net) and form semantics; check revisions, corrections, accounting practice, stamped date and record type before suggesting an error.
- Build a 2000–2022 *dated property/interest and company-role timeline* using land titles, ASIC/ACNC/public filings, probate, and authentic judgments where lawfully available.
- Do not turn change over seven years or an empty form total into misconduct without evidence. Confirm whether names/addresses actually refer to the same parcel.
- Exclude bank account numbers, live people's addresses, personal contact details from reports.

## B7. Repeated exhibits may not be *identical*
S017 57 image pages include will and codicil sets apparently repeated at `G08–G12`, `G17–G21`, `G47–G51` and `G26/G53`. Use page-level side-by-side inspection, OCR where helpful but with human/vision checks, to identify differences in signatures, strike-throughs, stamps, marginalia, annexures, and certification. Separate scan artefacts from real content variants. Inspect clause 10 carefully. Create an annotated comparison log; do not accuse anyone of alteration from differing copy quality.

# PART C. INTERNATIONAL EXTRADITION: FIND THE ORIGINAL EVIDENCE, NOT NEW RETELLINGS

C1. Centre on *Matter of Extradition of Hamilton-Byrne*, 831 F. Supp. 287 (S.D.N.Y. 1993), **No. 93 Cr Misc 1 (VLB)**. A published opinion reports that on 9 July 1993 a US prosecutor **presented** approximately 400 pages provided by Australia, including one Australian police-officer affidavit, one Australian-solicitor affidavit and numerous exhibits.
- The underlying package, individual affiants, exhibit index and receipt/filing/custody are NOT verified or recovered in the archive. `presented` does NOT automatically mean publicly filed, docketed, certified or retained in the same case jacket.
- Search distinct possible locations: 1993 SDNY Clerk paper records; chambers/magistrate records and separately held evidence; historical PACER docket and non-ECF indices; transferred Federal Records Center or NARA **if identified by the clerk**; USAO-SDNY/DOJ OIA; Australian Attorney-General's Department extradition coordination; lawful Commonwealth and Victorian prosecution/court/Police archives.
- Track the reported timeline of **3 June complaint**, **4 June arrest**, **16 June Fox memorandum**, **23 June Broderick action**, **7 July release conditions**, **9 July submission/revocation**, **8 September opinion**. Record which are separately recoverable documents vs portions already reproduced within 831 F. Supp. 287.
- NARA lead `LTI-0021-2016-3415` is **UNVERIFIED** and might be unrelated. Verify official accession identity, scope, location, transfer agency, series, relevant date interval, and whether miscellaneous criminal matters are included before assigning relevance.
- Contrast 400 pages (specific judicial description) with any promotional 35,000-page investigation figure (different claim; do not equate).
- Preserve `NOT RECOVERED` until bytes, authoritative page scans, or authenticated records are truly obtained, hashed, documented and checked.

C2. Clarify **exactly what happened to the Australian case**:
- Obtain/report status of *Re Anne Hamilton-Byrne and Others* **[1995] 1 VR 129** (decision reportedly 16 August 1994; reporter year 1995). Full text remains missing in project.
- NEW CITATION-CHASE: *R v Catanzariti* **[1995] SASC 5298** discusses the Victorian judgment and reports the appellate court held the first common-law conspiracy count did not disclose an offence known to Victorian law. Verify that summary against the authoritative full Victorian judgment, identify both counts and legal grounds, and test whether it affected charging decisions or later outcomes. It alone does **not** prove why a prosecutor withdrew any allegation.
- Locate exact 1993–94 Magistrates’ Court/County Court presentments, case numbers, hearing listings, pleas, charge substitutions, sentencing orders, fines, discontinuances and appellate steps. Keep reported $5,000 fines, guilty pleas and dropped charges as **SECONDARY ONLY** until supported by court documents.
- Do not mistake an extradition probable-cause/detention ruling, procedural appeal, later civil vesting decision, or class-action settlement for a criminal conviction or misconduct finding.

C3. Map custodians & chain of transmission; capture only source-supported diplomatic/prosecutorial channels. Do not assume treaty practices equate to proof of a copy being held today. Note all access costs and restrictions; draft narrow questions for authorized requester.

# PART D. INSTITUTIONAL, CULTURAL AND PROPERTY CLAIMS — ANTI-CONSPIRACY / ANTI-CONFLATION AUDIT

D1. Cross-reference Operation Forest, Newhaven Hospital, adoption/child protection, property entities, welfare-fraud claims, journalist packages, survivor testimony, and institutional inquiries against *documented official conduct*. Build a dated matrix of: authority/jurisdiction, what officials knew, source, action, legal powers, actual record, gaps, alternative explanations, and what could falsify an institutional-failure theory. Never treat reporting/rumour as conclusive.

D2. Cross-check independent survivor accounts without mining private survivor identities. Consent and trauma-aware presentation are required. Preserve reported vs judicially established content.

D3. Audit all Freemasonry/mystical-network suggestions against direct evidence. In S017, **Royal Freemasons Ltd / Centennial Lodge** is an aged-care/accommodation financial context; it is not evidence of fraternal membership. "White Lodge", "Santiniketan Lodge" and "Great White Brotherhood" are not proof of Masonic ties. Search only for authenticated records; if absent, classify as unsupported. Do not amplify sensational accusations.

D4. Apply strict false-match testing to aliases, namesakes, shared surnames, international entities, and isolated archival hits (including unrelated persons named Hamilton-Byrne, Fiona McDonald, or Edwards). Require at least two independent stable links to join an external identity to an existing entity. Keep rejected matches with reasoning.

# PART E. MEASURABLE RESEARCH METHODS AND TOOLS

E1. Source-first search. Query official court and archive indexes, then reputable legal repositories and scholarship, then contemporary newspapers as leads. For each retrieved source store canonical URL/catalogue number, access date, file hash where lawful, publication/creation dates, quoted minimal extract, exact page/paragraph, source dependencies, access/license status, and whether the source was actually opened. Examples to verify (not guaranteed findings):
- PROV S017 archive: https://prov.vic.gov.au/archive/9BF05092-FB6C-11EC-82E6-BB1C24F89678
- SDNY opinion mirror: https://law.justia.com/cases/federal/district-courts/FSupp/831/287/1801987/
- CourtListener docket: https://www.courtlistener.com/docket/1376403/matter-of-extradition-of-hamilton-byrne/
- Victorian citation search: https://victorianreports.com.au/judgment/1995-1-VR-129
- *R v Catanzariti* citation search: https://casechat.au/cases/au/r-v-catanzariti-5
- Victoria Supreme Court 2022 class-action settlement documentation (confirm original judgment, notice and limitations).
- Official UK court and HM Land Registry pathways; NARA, FRC and DOJ historical record guides; PROV, NAA, SLV/Trove, BDM, Victorian court registry public access guides.

E2. Use real executable local tools as available, e.g. Python `pathlib`, `zipfile`, `hashlib`, `csv`, `pandas`, `sqlite3`/DuckDB, `networkx`, `rapidfuzz`, `pymupdf`/`pypdf`, image viewers, and Playwright for lawful public pages, but **do not add an unnecessary new application or GUI**. Only work within existing scripts/project. Use OCR sparingly and validate significant lines visually against scans. Document blocked sources instead of fabricating results.

E3. Analytical passes:
- Bi-temporal chronology: distinguish date of event, document creation, filing, attestation, reported date, access date, and later retrospective claim.
- Entity resolution: aliases, spellings, roles, company numbers, organization ownership, geographical relations, co-appearance, temporal overlap, hard conflicts.
- Provenance DAG: original → capture → OCR → derived report → master register; collapse dependent recitations for corroboration calculations.
- Document family clustering: exact SHA-256 duplicates plus near-duplicate scans; identify real annotation/stamp changes separately.
- Causal hypotheses: distinguish possible from probable from supported, list alternative explanations, negative controls and evidence needed to reject each.
- Legal outcome taxonomy and documentary custody chains.
- Gap prioritization: estimated information gain × feasibility × independent probative value ÷ effort, tempered by privacy/access restrictions; label estimates as subjective.
- Contradiction scan for impossible date order, reversed citations, mislabelled sources, entity merges, overlapping property names, money arithmetic, and false certainty.

E4. **No premature discovery declarations.** Claim “found” only when an identifiable new record or genuinely new verifiable relationship is located. A search plan, saved URL, duplicated text, article snippet, or summarization is not a recovered primary record.

# PART F. EXECUTION PLAN — WORK, DO NOT JUST SUGGEST

Pass 0: Hash/inventory and source schema; preserve old baselines; identify existing Phase 11 pending requests and no-send constraints.
Pass 1: Inspect S017 G01, G08, G17, G26, G32–G37, G44–G48, G53, G55–G56 at full resolution; create page-grounded, redacted verification register. Prioritize B1–B7.
Pass 2: Red-team audit all Phase 9–11 major conclusions, claim dependencies, false matches, and C001 attribution.
Pass 3: Execute feasible lawful free-source searches for 2012 UK litigation/property/POA and William probate dates; record results and authoritative gaps.
Pass 4: Pursue 1993 SDNY and AU court citation discovery, *R v Catanzariti*, full *Re Anne Hamilton-Byrne*, 1993–94 outcomes, possible US/AU custody.
Pass 5: Time-resolved property, estate and 2010/2019 company-interest comparison; separate ownership and usage.
Pass 6: Historical institutional and survivor-evidence crosschecks, without extrapolated guilt or protected access.
Pass 7: Independent reproducibility and QA; rate findings by novelty, evidence strength and research value.
If tasks exceed current access/capacity, finish the maximum credible subset, mark the rest not done, and give one actionable dependency-based queue. DO NOT imply future background execution.

# PART G. REQUIRED ARTIFACTS — IN EXISTING PROJECT ONLY

Create under `reports/phase12/`:
1. `PHASE12_EXECUTIVE_FINDINGS.md` — top 10 evidence-supported findings and top 10 unresolved high-value leads; precise citations, confidence, alternative explanations and why each differs from older reports.
2. `PRIMARY_SOURCE_PAGE_VERIFICATION.md` — pages actually inspected, what was read, exact page/crop references, OCR changes, notes on certified vs copied originals. Sensitive material redacted.
3. `NEW_2012_UK_DOCUMENT_TRAIL.md` — 2012 letter and litigation/property/correspondence/Power of Attorney/affidavit/handwriting-trail analysis, explicit recovered vs inferred.
4. `WILLIAM_PROBATE_DATE_ANOMALY.md` — G36 date discrepancy, expected chronology, matched/unmatched original records, potential clerical explanations, next document needed.
5. `AUSTRALIA_US_EXTRADITION_AND_COUNT_ONE_LEGAL_TRACE.md` — official court chronology, 400-page package status, 1995 Victorian judgment / South Australian citation-chase, legal outcome classes.
6. `ESTATE_PROPERTY_FINANCIAL_RECONCILIATION.md` — dated assets, legal title/interest, inventory calculations, 2010 transfers, limitations.
7. `INSTITUTIONAL_NETWORK_RED_TEAM.md` — document-backed institutional history, alternative hypotheses and unsupported sensational linkages.
8. `FULL_SOURCE_DEPENDENCY_AND_DUPLICATE_AUDIT.md` — dependency graph, repeated-source inflation, false QA, backup hashes, source precedence.
9. `PUBLICATION_SAFE_BRIEFING.md` — short neutral summary for journalist/legal/archival inquiry, with no unproven personal allegations or private identifiers.
10. `PHASE12_QA_AND_EXECUTION_LOG.md` — what genuinely ran, exact URLs/commands/tests as appropriate, passes/failures, accesses blocked, primary records actually recovered, outstanding items, record request status.

Create under `data/phase12/`:
- `source_manifest.csv`
- `claim_provenance.csv`
- `new_leads.csv`
- `contradiction_register.csv`
- `source_dependencies.csv`
- `record_custodian_matrix.csv`
- `uk_2012_document_dispatch_and_return.csv`
- `will_codicil_version_comparison.csv`
- `historical_legal_case_docket.csv`
- `property_interest_timeline.csv`
- `request_status.csv`
- `redacted_visual_verification_register.csv`
- `evidence_status.json`
- `qa_metrics.json`

Required CSV columns as applicable: stable_id, claim_or_document, source_id, original_relative_path, precise_page_or_paragraph, event_date, document_date, observed_date, evidence_class, independent_source_count, confidence, contradicting_source, privacy_level, current_status, next_action, blocking_dependency, URL_or_catalogue_id, retrieval_status, reviewed_by_or_method, sha256_if_real_file, notes. Do not fabricate field values; use `null` or `unknown`.

Generate minimal reusable scripts/tests if necessary to validate schema, hashes, source links, timelines, arithmetic, duplicates, and regression comparisons. Do NOT alter source originals. Any newly acquired public source must have verified origin and digest; retain third-party copyrights and access conditions.

# PART H. ACCEPTANCE CRITERIA AND STOP CONDITIONS

- All originally identified B1–B7 items are each classified `verified_in_image`, `verified_in_external_record`, `partially_verified`, `not_verified`, or `rejected`, with explicit evidence and next test.
- `C001` birth-date source attribution is rechecked; no silent changes to historical report.
- 2012 Power of Attorney, English court case, Old Cottages file, potential handwritten signature dispute, 2010 fire report, William probate inconsistency are tracked as **separate** document/lead objects.
- New claims have exact page and source identifiers, not just dossier/report citations. No backup or mirrored-page counts as independent corroboration.
- 1993 ~400-page materials are labelled unlocated until actually recovered; unspecified affiants stay unnamed. NARA accession remains unverified until official validation.
- Reporting clearly separates 1994 legal procedural rulings, alleged offences, verified pleas, and civil settlement.
- No external correspondence sent or paid action taken; pending PROV148202, NAA and SDNY request statuses preserved without duplicates.
- No sensitive identifier leaks into reports, search queries, charts, Git commits, or outputs.
- At least one automated QA check validates each generated register and identifies false-positive claims. Compare old/new before editing shared data; prefer append-only corrections.
- Every high-priority unresolved lead includes an exact record request/search question, lawful custodian, what answer would change, expected cost/access issues, and dependencies.
- If access is blocked, preserve honest status, the exact blocker, and the best lawful next step rather than claiming a breakthrough.
- Summarize at end with: “NEW PRIMARY RECORDS RECOVERED”, “EXISTING PRIMARY PAGES VISUALLY VERIFIED”, “NEW VERIFIABLE LEADS”, “CORRECTED SOURCE ERRORS”, “UNRESOLVED HIGH-PRIORITY GAPS”, and “ACTIONS REQUIRING OWNER APPROVAL”; use actual counts, including zero.

**GO NOW:** Start by opening and visually checking **S017 G36**, because a probate grant in October 2000 for someone reported to have died in May 2001 is a falsifiable contradiction, then inspect the 2012 original Power of Attorney listing and UK Old Cottage document trail. Continue into the wider forensic audit without losing source attribution or building a separate app.
