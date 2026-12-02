# Phase 8 — Agent 02 Report: Victorian Criminal Proceedings (PDR001)
**Agent:** 02 — Victorian Criminal Proceedings Specialist  
**Project:** `C:\Users\PlayNexus\investigations\lake-eildon-the-family`  
**Date:** 2026-11-16  
**Output scope (write-only):** `reports/phase8/agents/agent_02/` (`REPORT.md`, `acquisition_matrix.csv`, `search_log.csv`)  
**Shared registers/sources modified:** none

## 1. Assigned task (PDR001)
Investigate reported 1993–1994 Australian criminal proceedings involving **Anne Hamilton-Byrne (E002)** and **William Hamilton-Byrne (E006)**. Seek original/primary evidence for: exact court & jurisdiction, case numbers, original charges, applicable statutory provisions, pleas, court orders, sentencing remarks, penalties, withdrawn/discontinued charges, appeals. Trace earliest source of reported **26 Sep 1994 / $5,000 fine** claims.

## 2. Methods and searches performed
- **In-repo review (2026-11-16):** Phase 7 master/status reports, PDR001 request, legal/master criminal registers, phase5 legal outcome crossref, source registry, S009 extradition note, S011/S005 transcript excerpts, Phase 6 Hamilton-Byrne proceedings report, Phase 5/7 archival search logs, notes.
- **Targeted web searches (2026-11-16):** queries covering case number/sentencing date/fine/plea wording, Trove/Age leads, alternate name *Evelyn Grace Victoria Edwards*, and terms "false declaration", "statutory declaration", "perjury", "conspiracy", "triplets", "birth registration", Magistrates'/County Court Victoria, 1993–1995. Results: secondary compilations, encyclopedic mirrors, press-kit/reporting repeats; no AU primary court record retrieved.
- **Procedural sources consulted (existing):** MCV documents/register guidance and PROV criminal court/summary case guidance (S022/S023 in registry) for access routes.
- **Document recovery attempt:** none successful; no lawfully accessible original court document saveable in-session was located.

Detailed query/URL/result/failure log: `search_log.csv`.

## 3. Sources inspected (key)
| ID/Ref | Type | Accessed | Relevance | Classification (for AU 1993–94 elements) |
|---|---|---|---|---|
| S009 `sources/S009_extradition_1993.md` | US court opinion text (secondary-host capture) | 2026-11-15/16 (in-repo) | States charges sought by Australia: conspiracy to commit perjury involving false documents and common law conspiracy to defraud; alleged falsification of birth certificates to retain children fraudulently brought into a cult; extradition/bail chronology/findings. | **VERIFIED_PRIMARY (text captured, secondary host)** for US extradition opinion content; **not** evidence of AU conviction/outcome. |
| S001,S006,S008,S010,S011,S014,S018,S019,S021 (registry/web summaries) | News, press kit, testimony excerpts, compilations | in-repo/web 2026-11-16 | Report AU charges context, 31 Aug 1993 appearance, plea to false declaration/falsifying papers, $5,000 fine each, conspiracy/perjury counts dropped, 26 Sep 1994 date in some accounts. | **REPORTED_SECONDARY** (multiple repeats, not independent primary corroboration). |
| `data/legal_proceedings.csv`, `data/master_criminal_proceedings.csv` (LP003, LP004) | Internal registers | in-repo | Baseline recorded outcomes/status. | **REPORTED_SECONDARY / reported_unverified_primary** per register. |
| S022,S023,S024 | Procedural guidance (MCV/PROV/VLSB+C) | registry/in-repo refs | Lawful access routes and custodians. | Procedural (not evidentiary of case facts). |

## 4. Newly discovered sources (this pass)
No new original/primary source recovered. Web search newly surfaced/confirmed access to:
- **Bound by Fear case page** — *Australia: Hamilton-Byrne's 'The Family' — children acquired by fraud for a woman who told them she was Christ*; Bound by Fear; 2026-07-20; https://boundbyfear.com/case/1994-anne-hamilton-byrne-the-family-victoria-australia (accessed 2026-11-16 via websearch excerpts); status: accessible secondary compilation; classification: **REPORTED_SECONDARY**. States "1994-09-26 · guilty plea to making a false declaration; fined County Court of Victoria, Melbourne..." and $5,000 each, conspiracy/perjury dropped, no child-abuse charge. Cites VicSC settlement notice and 831 F. Supp. 287 and CBS (not an AU criminal file/case number). **Not** counted as independent corroboration of other secondary repeats; no primary AU record attached.

Newspaper title leads cited in secondary sources (not retrieved as full primary articles in-session): *The Age* 17 Aug 1993 "Sect couple face court in Melbourne", 16 Nov 1993 "Three face charges of conspiracy", 23 Sep 1994 "Sect leader registered three babies as her own", 27 Sep 1994 "Family group founder, husband fined" (per Wikipedia/Sarah Hamilton-Byrne refs surfaced in search). Status: **UNRESOLVED/lead only**; classification of content if later obtained would depend on inspection (contemporaneous reporting, still not court record).

## 5. Documents recovered
**Explicitly none.** No charge sheet, indictment, plea record, court order, sentencing remarks/transcript, penalty notice, discontinuance record, or appeal record was lawfully recovered or saved in-session. Catalogue/snippet/guidance/secondary pages were not treated as recovered primary documents.

## 6. Findings per sought element (evidence-classified)
| Element | Finding | Classification | Notes / basis |
|---|---|---|---|
| Exact court & jurisdiction | Reported as Victorian proceedings; Magistrates' Court of Victoria (first appearance context) and County Court of Victoria, Melbourne (plea/sentence context) in secondary accounts. | **REPORTED_SECONDARY / UNRESOLVED** | No case file/register extract; venue/judge unconfirmed. S021 states "County Court of Victoria, Melbourne" (secondary). |
| Case numbers | **Not located.** | **UNRESOLVED** | No primary source or retrievable register entry found. |
| Original charges | Reported initially charged with conspiracy to defraud and to commit perjury by falsely registering births of triplets / false birth registration-related documents (wording varies). US extradition opinion (S009) records Australia sought extradition on conspiracy to commit perjury involving false documents and common law conspiracy to defraud. | **REPORTED_SECONDARY / UNRESOLVED** for AU-laid charges and counts; **VERIFIED_PRIMARY (text captured, secondary host)** for extradition framing only. | AU statutory charge sheet/indictment not recovered. |
| Applicable statutory provisions | **Not identified.** | **UNRESOLVED** | No primary record; secondary sources do not reliably state Vic statutes/sections. |
| Pleas | Reported guilty plea to making a false declaration / falsifying a statutory declaration / "falsifying papers" concerning three children/triplets (wording varies by source). | **REPORTED_SECONDARY / UNRESOLVED** | Exact plea terms and offence label require primary record. |
| Court orders | **Not located.** | **UNRESOLVED** | No conviction/sentencing order recovered. |
| Sentencing remarks | **Not located.** | **UNRESOLVED** | Transcript/remarks not found. |
| Penalties | Reported fine **AUD $5,000 each**; no custodial sentence reported. | **REPORTED_SECONDARY / UNRESOLVED** | Widely repeated (S001,S006,S008,S010,S014,S019,S021 etc.) but not verified by primary penalty order/remarks. Multiple repeats ≠ independent corroboration. |
| Withdrawn/discontinued charges | Reported conspiracy/perjury (or other initial) counts dropped/withdrawn; reasons not documented. | **REPORTED_SECONDARY / UNRESOLVED** | No discontinuance record or reasons recovered. |
| Appeals | **Not identified.** | **UNRESOLVED** | No primary appellate record located; absence unproven. |

## 7. Trace: earliest source of reported 26 Sep 1994 / $5,000 fine claims
- **In reviewed secondary chain (workspace + 2026-11-16 web):** Wikipedia (S008) cites *The Age* items **23 Sep 1994** "Sect leader registered three babies as her own" and **27 Sep 1994** "Family group founder, husband fined" (refs surfaced in searches) — these are the **earliest specific contemporaneous publication leads identified** for plea/registration and fine reporting respectively, but the actual articles were **not retrieved/saved in-session** (lead only). Sarah Hamilton-Byrne (1995b, p.172–173) is also cited by Wikipedia as a source for member convictions context (not inspected as primary text here).
- MIFF press kit (S006, 2016/hosted 2021, secondary/promotional) states "1994 In the County Court, Anne & Bill avoid prison and are fined $5000 each" (no day). Bound by Fear (S021, 2026-07-20, secondary compilation) states **26 Sep 1994** date and Melbourne/County Court framing but provides no AU court case number and relies on compiled sources; treated as a **later secondary synthesis**, not an origin primary.
- **Conclusion:** The precise **26 Sep 1994** date and "$5,000 each" figure appear consistently in secondary sources but **cannot be traced to a recovered primary court document in this investigation**; earliest likely contemporaneous media leads point to *The Age* 23 & 27 Sep 1994 (unretrieved here). **No element of the reported AU outcome is verified to primary-record standard.**

## 8. Likely custodians, collections, series, and access routes (acquisition)
See `acquisition_matrix.csv` (detailed). Summary:
- **Magistrates' Court of Victoria:** committal/first-appearance registers/files (reported 31 Aug 1993). Route: MCV court register/certified extract processes (S022), name/alias/date search; non-party access discretionary.
- **County Court of Victoria:** criminal file, plea/sentencing orders, remarks/transcript (reported 26 Sep 1994). Route: County Court registry enquiry/file access for concluded matters; historical files may be transferred.
- **Public Record Office Victoria (PROV):** transferred court criminal records/summary registers (series to be identified). Route: PROV catalogue search using criminal court case/summary-case-details guidance (S023), then access request per series conditions.
- **State Library Victoria / NLA Trove / newspaper archives:** contemporaneous reports (Age leads) as investigative leads only, not primary court records.
- **Office of Public Prosecutions/court file endorsements:** discontinuance reasons may appear on file (access via court record pathway).

## 9. Blocked searches and access limitations
- Justia 403 in-session previously noted (S009 official host); PACER/official reporter not accessed.
- AustLII/registry/catalogue depth and JS-rendered pages limited in automated context (per prior logs); no direct court register query executed.
- Trove/newspaper full-text retrieval not completed in-session; cited *Age* articles not captured.
- No AU primary court database/case index with confirmed hit located via open web search; County/Magistrates files likely require registry/archival request and may be restricted.

## 10. Contradictions and uncertainties
- **Date/venue/wording variance:** "26 Sep 1994" (secondary compilations) vs "1994" (S006) vs *Age* 23/27 Sep 1994 citation leads; "false declaration" vs "falsifying statutory declaration/papers"; County vs Magistrates role across stages — all unresolved without primary record (aligns with C004).
- **Charge scope:** secondary sources report initial conspiracy to defraud/perjury re triplets/birth registration then reduction; exact AU counts/statutes and discontinuance reasons unknown.
- **No child-abuse criminal conviction identified** in reviewed materials (consistent with prior findings); must not be inferred from reported document-offence outcome.

## 11. Unresolved questions
1. What are the AU case number(s), exact court venue(s), and presiding judicial officer(s)?
2. What were the precise charges, counts, and statutory provisions as laid/amended?
3. What were the exact plea terms and on which count(s)?
4. What orders were made and what are the verbatim/recorded sentencing remarks and penalty terms?
5. Which counts were withdrawn/discontinued, when, and for what recorded reasons?
6. Were there any appeals or subsequent variations?
7. Can contemporaneous *Age* articles (23/27 Sep 1994 etc.) be retrieved to provide leads (not proof) toward file identification?

## 12. Evidence-handling statement
No reported fine/outcome has been treated as verified without a primary record. Repetition across secondary sources was not treated as independent corroboration. No original documents were fabricated or implied as recovered.
