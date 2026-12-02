# Search Methods and Dead Ends (Phase 11 Omnisearch)

**Date:** 2026-11-16  
**Principle:** Record what was searched, how, what failed, why (if known), and alternative lawful routes.

## 1. Methods used in-session
| Method | Targets | Examples/terms | Outcome |
|---|---|---|---|
| Project corpus review | Phases 9-11 reports, affidavit addendum, registers, requests, S009, legal entities/proceedings | Read key files under `reports/phase9`, `reports/phase10`, `reports/phase11`, `sources/S009_extradition_1993.md`, `data/*` | Consolidated known facts, gaps, request statuses (NAA sent, PROV148202 submitted, SDNY draft not posted) |
| Protected baseline hashing | Sources/originals, extracted_text, source docs, registries, master registers, phase 9/10, affidavit recovery | PowerShell `Get-ChildItem` + `Get-FileHash -Algorithm SHA256` | `PROTECTED_BASELINE_INVENTORY.csv` (206 records) |
| Public web search (tool) | Accession, VR 129, SDNY case identifiers, OIG/OIA | `"NARA" accession "LTI-0021-2016-3415" ...`; `"[1995] 1 VR 129" Re Anne Hamilton-Byrne ...`; `"93 Cr. Misc. 1" Hamilton-Byrne June 23 1993 ...`; `DOJ OIG OIA extradition records ...` | No primary document recovered; found citation refs, general OIG report, opinion reproductions |
| Public web fetch (prior Phase 11 steps) | CourtListener docket, treaty text, NARA/archives guidance; SDNY records page attempt | CourtListener docket metadata; legislation.gov.au treaty/protocol; archives/uscourts guidance; SDNY records URL fetch failed | Metadata/guidance obtained; no docket entries/docs; SDNY page not fully retrieved in-session |
| Public web search (affidavit addendum) | Affiant/affidavit mentions | `"Hamilton-Byrne" extradition 1993 "Australian police officer" affidavit "Australian solicitor" 400 pages July 9 Attorney-General Department Australia DOJ` | Opinion reproductions/secondary summaries only |

## 2. Dead ends and access barriers
| Target | What was tried | Result | Likely reason / limitation | Alternative lawful route |
|---|---|---|---|---|
| PACER docket/images for 93 Cr Misc 1 (VLB) | Not attempted with login | Unverified electronically | No credentials; must not bypass; 1993 likely paper/pre-ECF | SDNY Records Management paper-file request; FRC if transferred |
| CourtListener/RECAP docket entries | Reviewed metadata page | No public entries/docs observed | RECAP coverage gap; non-docketed/chambers/paper materials possible | Official SDNY docket; not proof of absence |
| SDNY records program page content | Direct fetch earlier | Transport error in-session | Network/page access issue in environment | Use official contact channels/alternate official pages; human requester to confirm procedure |
| NARA accession LTI-0021-2016-3415 details/inclusion | Web search by exact accession/case terms | No confirming record or Hamilton-Byrne hit found | Accession may not be indexed in searched web sources, may be described differently, or lead may be inaccurate | Verify in NARA catalogue/transfer documentation; request SDNY transfer/accession records; obtain container list if real |
| [1995] 1 VR 129 full judgment text | Web search for full text/AustLII | Citation/summary refs found; full text not retrieved | Likely paywall/library/registry access (Victorian Reports/Jade) | Victorian Reports subscription/library, court registry, law library access |
| 23 June 1993 Broderick separate memorandum text | Web search and opinion review | Affirmation/supplementation directive described in S009; separate memo text not located | May be in court file only or not separately published | Request specific order/memo from SDNY case file |
| AU police/solicitor affidavits & 400-page package | Project/public web/custodian analysis | No text, no identities, no copy | Documents not publicly available/recovered; likely restricted/archived | SDNY/FRC, DOJ/USAO, AGD, AU archives/courts (draft requests, authorized) |
| Contemporary 1992-1996 newspaper articles (Trove etc.) | Prior phases noted unretrieved; limited web search this session | No article text recovered | DB access/paywalls/JS limits; not fully searched | Targeted Trove/state library/newspaper DB searches with exact dates/case numbers |
| DOJ OIA Hamilton-Byrne-specific file info | Web search incl. OIG terms | OIG I-2002-008 general only; no case-specific mention found | Records not public; OIG scope general | Draft FOIA/inquiry (approved) with narrow identifiers; expect exemptions |

## 3. Ineffective patterns to avoid
- Treating repeated secondary opinion reproductions as new independent sources.
- Treating absence in RECAP/web search as proof records do not exist.
- Assuming accession/container descriptions include a specific case without index evidence.

## 4. Escalation strategy (per lead)
1. Exact case number/alternate formatting (`93 Cr Misc 1`, `93-cr-misc-1`, `93 Cr. Misc. No. 1`)
2. Party/judge/date-specific queries
3. Custodian/transfer/accession terminology
4. Related proceedings/citations (831 F. Supp. 287, [1995] 1 VR 129)
5. Offline/authorized requests (draft-only) and human-executed retrieval
