# Phase 9 — Agent 05: Victorian Prosecution and Court-File Research (1993–1995)
**Project:** `C:\Users\PlayNexus\investigations\lake-eildon-the-family`  
**Agent:** 05 — Victorian prosecution and court-file researcher  
**Date:** 2026-11-16  
**Scope (PDR001 follow-on):** Victorian prosecution/court records 1993–1995 related to Hamilton-Byrne extradition follow-on — case numbers, court (Magistrates'/County), charges/presentments, pleas, sentencing remarks, penalties, discontinuances, appeals, and any link to extradition evidentiary package. Lead included: *Re Anne Hamilton-Byrne* [1995] 1 VR 129.  
**Write boundary:** Outputs only under `reports/phase9/agents/agent_05/` (`REPORT.md`, `case_leads.csv`). No master/shared registers edited.

## 1. Inputs reviewed (in-repo)
| Source | Key takeaways for this task |
|---|---|
| `reports/phase7/HAMILTON_BYRNE_RECORDS_STATUS.md` | No original AU criminal records recovered (Phase 7); all sought elements unresolved/unverified; likely holders MCV, County Court, PROV; Age leads 17 Aug 1993, 16 Nov 1993, 23 Sep 1994, 27 Sep 1994. |
| `reports/phase8/agents/agent_02/REPORT.md` | Exhaustive PDR001 pass: no primary AU court document recovered; findings by element classified REPORTED_SECONDARY/UNRESOLVED; traced $5k/26 Sep 1994 to secondary repeats with earliest media leads (Age 23 & 27 Sep 1994, unretrieved); acquisition routes and limitations documented. |
| `reports/phase8/agents/agent_13/claim_origin_tracing.csv` | COT001/COT002 flag [1995] 1 VR 129 as accessed judicial summary/signpost (decision summary date noted 1994-08-16 in that log) indicating proceedings context; full text not retrieved and not a sentencing/plea/order record. |
| `data/legal_proceedings.csv` (LP003/LP004) | Baseline: AU criminal proceedings 1993-08-31 to 1994 reported; MCV/County Court (reported), case numbers not located; reported false declaration plea, ~$5,000 fine each, other charges dropped; `reported_unverified_primary`. Extradition LP001/LP002 (US) verified text captured (secondary host). |
| `data/primary_document_requests.csv` (PDR001) | PDR001 priority 1, status `unsourced`, custodian County Court/Magistrates/PROV; unverified elements listed. |
| `data/phase5_archival_search_log.csv` | Prior PROV/MCV/AustLII/Trove search attempts logged with constraints (JS/403/access limits); no AU primary recovered. |
| `sources/source_registry.csv` | S009 extradition opinion (verified primary text captured, secondary host) — charges sought by Australia; S001/S006/S008/S010/S014 etc. secondary; S022/S023 procedural guidance (MCV/PROV). |

## 2. Lawful searches conducted (2026-11-16)
| Target / query focus | Method | Outcome | Access/limits |
|---|---|---|---|
| AustLII — *Re Anne Hamilton-Byrne* [1995] 1 VR 129, "1 VR 129" | `websearch` + `webfetch` (AustLII sinosrch) | **No retrievable full text or authoritative AustLII record located in-session.** Search/fetch constrained (AustLII search endpoint returned 403 on fetch; results did not surface the VR case). | Automated access limited/blocked; Victorian Reports often in print/subscription databases; AustLII coverage/indexing not confirmed via this pass. |
| Victorian Reports / County-Magistrates Court info | `websearch` (VR 129, VSC summaries, County Court sentencing remarks pages) | Located general court guidance (County Court sentencing info; Sentencing Council remarks guidance) but **no case-specific judgment, remarks, or file for Hamilton-Byrne**. | Court records/remarks not publicly published for this matter in located sources. |
| Anne Hamilton-Byrne false declaration 1994 County Court case number / sentencing remarks | `websearch` | Secondary repeats (Wikipedia, compilations, press kit) consistently report 1994 guilty plea to false declaration and ~$5,000 fine each; some give 26 Sep 1994/Melbourne County Court (e.g. Bound by Fear). **No case number, statute, remarks, or primary order found.** | No AU primary court database hit in open web. |
| Trove/newspaper court reports — Age 23 & 27 Sep 1994 leads | `websearch` (Trove/Age titles/dates) | **Leads corroborated by citation trail** (secondary sources cite *The Age* 23 Sep 1994 "Sect leader registered three babies as her own" and 27 Sep 1994 "Family group founder, husband fined") but **article text not retrieved/inspected** in-session. | Trove/newspaper full-text retrieval not completed; SLV/microfilm/archive access not exercised. |
| Extradition evidentiary package link | In-repo S009; `websearch` | S009 (US extradition opinion, 831 F. Supp. 287) records charges sought by Australia (conspiracy to commit perjury involving false documents; common law conspiracy to defraud) — relevant **context** for what AU follow-on may have encompassed; does not evidence AU charging instrument, plea, or sentence. | Official reporter/PACER not obtained; in-repo text used. |

## 3. Findings by requested element (evidence-classified)
**Overall status:** No original Victorian prosecution/court record (1993–1995) recovered in this phase. Elements below remain **reported/secondary or unresolved** unless noted.

| Element | Finding | Classification | Notes |
|---|---|---|---|
| **Case numbers** | Not located. | **UNRESOLVED** | No register extract, file reference, or primary citation with AU case number found. |
| **Court (Magistrates'/County)** | Reported: Magistrates' Court of Victoria (first appearance/early 1993 proceedings) and County Court of Victoria, Melbourne (reported plea/sentence 1994). | **REPORTED_SECONDARY / UNRESOLVED** | Venue, division, and judicial officer unconfirmed by primary record. |
| **Charges / presentments** | Reported: initially conspiracy to defraud and to commit perjury by falsely registering births of (three) unrelated children/triplets; later reduced in reporting. US extradition (S009) sought conspiracy to commit perjury involving false documents and common law conspiracy to defraud. | **REPORTED_SECONDARY / UNRESOLVED** for AU-laid charges & counts; **VERIFIED_PRIMARY_TEXT_CAPTURED_SECONDARY_HOST** for S009 (extradition framing only). | Actual AU presentment/indictment/charge sheet not recovered. |
| **Pleas** | Reported guilty plea to making a false declaration / falsifying a statutory declaration (wording varies) concerning three children. | **REPORTED_SECONDARY / UNRESOLVED** | Exact plea, count(s), and statutory basis unverified. |
| **Sentencing remarks** | Not located. | **UNRESOLVED** | No transcript/remarks record found; not identified in public court sentencing publications in this search. |
| **Penalties** | Reported fine **AUD $5,000 each** (Anne and William Hamilton-Byrne); no custodial sentence reported. | **REPORTED_SECONDARY / UNRESOLVED** | Widely repeated across secondary sources (and Age 27 Sep 1994 lead) but not verified by primary penalty order/remarks. Repetition not treated as independent corroboration. |
| **Discontinuances** | Reported conspiracy/perjury (initial) counts dropped/withdrawn; reasons not documented in recovered sources. | **REPORTED_SECONDARY / UNRESOLVED** | No discontinuance record or reasons recovered. |
| **Appeals** | None identified in open searches. | **UNRESOLVED / NO RECORD IDENTIFIED** | Absence not proven; targeted registry/AustLII/court-index check needed. |
| **Link to extradition evidentiary package** | **Contextual link only (documented):** S009 shows Australia sought extradition on conspiracy to commit perjury (false documents) and common law conspiracy to defraud re false birth certificates — consistent in theme with reported AU birth-registration/false-declaration matters, but **no primary record recovered here maps the extradition evidence package to specific AU charges, presentment, discontinuance decisions, or plea**. | **CONTEXT_SUPPORTED_BY_PRIMARY_TEXT (US) / AU LINK UNVERIFIED** | Requires AU prosecution/court files to establish evidentiary linkage. |

## 4. Lead: *Re Anne Hamilton-Byrne* [1995] 1 VR 129
- **What is known (from prior tracing, not re-recovered as full text):** Cited in Phase 8 claim-origin tracing as a Victorian Reports case summary/signpost accessed in that context (metadata/summary; decision date noted 1994-08-16 in that log) indicating presentment/counts/procedural context including conspiracy and false statutory declaration matters — treated as a **judicial signpost**, not a full sentencing outcome record.
- **This phase:** Full text/authoritative report **not retrieved** (AustLII/web access constraints; automated fetch 403). **Outcome relevance not fully recovered**: cannot confirm from this pass what it shows about pleas, penalties, discontinuances, or file identifiers without inspecting the report.
- **Value if obtained:** May identify charges/questions reserved, procedural posture, and pointers to lower-court files/case references useful for PDR001 retrieval. **Classification:** judicial lead — **REPORTED_SECONDARY_LEAD pending inspection of primary/authoritative report text**.

## 5. Case leads
Structured leads recorded in: `reports/phase9/agents/agent_05/case_leads.csv` (11 leads: VR 129, reported County/Magistrates proceedings, Age 23/27 Sep 1994 articles, PROV/MCV/County access routes, extradition opinion context, discontinuance, appeals).

## 6. Access limits and blocked/restricted paths (recorded)
- **AustLII / automated fetch:** Sinorsearch endpoint returned 403 on fetch; no confirmed hit for [1995] 1 VR 129 via this pass. JS-heavy or restricted endpoints limit automated recovery (consistent with `phase5_archival_search_log.csv`).
- **Victorian Reports / case law databases:** [1995] 1 VR 129 likely in subscription/print/report series; not openly retrievable here.
- **Court files/registers (MCV, County Court):** Non-party access discretionary/fee-based; historical files may be transferred/archived (PROV). No registry enquiry performed.
- **PROV:** Series/item-level identification not completed in-session; access subject to conditions/closures.
- **Newspapers (Trove/SLV/microfilm):** Cited *Age* items not retrieved as full text; treated as leads only.
- **Official US reporter/PACER:** Not accessed; S009 used as in-repo captured text (secondary host).

## 7. Contradictions, uncertainties, and handling
- **Date/wording variance:** "26 Sep 1994" vs "1994" vs Age 23/27 Sep 1994 leads; "false declaration" vs "falsifying statutory declaration/papers"; stage/venue descriptions vary — unresolved without primary records.
- **Charge evolution:** Initial conspiracy/perjury vs final false-declaration outcome widely reported but unverified in detail (counts, statutes, reasons for discontinuance).
- **Evidence handling:** No outcome treated as verified without a primary record. Multiple secondary repetitions not counted as independent corroboration. No documents fabricated or implied recovered.

## 8. Recommended next lawful retrieval steps (PDR001)
1. **Obtain and inspect *Re Anne Hamilton-Byrne* [1995] 1 VR 129** via law library/Victorian Reports/subscription or official source; extract case references, counts, and procedural history.
2. **County Court of Victoria registry enquiry** (concluded criminal file, ~Sep 1994; names/aliases Anne/William Hamilton-Byrne): request file number, orders, sentencing remarks/transcript, presentment/plea, discontinuance endorsements.
3. **Magistrates' Court of Victoria register/certified extract search** (~31 Aug 1993 onward): identify case number, charges, committal/transfer.
4. **PROV catalogue** (criminal court case/summary series for MCV/County Court, 1993–1995, both names/aliases) to locate transferred files and request access.
5. **Retrieve contemporaneous press leads** (*The Age* 23 & 27 Sep 1994; also 17 Aug & 16 Nov 1993) via Trove/SLV/library to harvest case identifiers (leads only, not proof).
6. **Cross-check extradition package linkage** by comparing any recovered AU file material to S009-described charges/materials.

## 9. Deliverables
- `reports/phase9/agents/agent_05/REPORT.md` — this report
- `reports/phase9/agents/agent_05/case_leads.csv` — structured case leads

*End of Agent 05 report.*
