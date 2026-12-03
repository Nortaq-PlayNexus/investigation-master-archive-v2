# STOREY_CORONIAL_RESEARCH

**Status:** Working research note - public catalogue/reported-source pass  
**Date:** 2026-12-03  
**Scope:** Reported 1975 death of Kevin Joseph Storey and reported 1992 coronial reopening/review related to Newhaven.  
**Hard rule:** Do not identify Kevin Joseph Storey as the 1992 Newhaven inquest patient until original reporting or coronial record confirms it.

## 1. What is confirmed (catalogue FACTS)

- PROV catalogues **VPRS 24/P0000/37478, 1942/105, Joseph Storey: Inquest**, 1942-01-22, suicide, Melbourne Morgue. (FACT - catalogue metadata)
- PROV catalogues **no Kevin Joseph Storey** inquest in VPRS 24 under Storey/Story/Kevin/Williamstown/Newhaven searches (public API, 2026-12-03). (FACT - search observation; not proof of absence)
- PROV **VPRS 10010** contains no Kevin Joseph Storey body card among 13 Storey body cards (1961-1979). (FACT - search observation)
- VPRS 24 1975 inquests are indexed in **P0001** (1,925 records for 1975). Date-window search 1975-02-24 to 1975-03-15 (143 records) found no Storey/Story/Williamstown/Newhaven match. (FACT - search observation)

## 2. What is reported / unverified

| Item | Status | Source | Verification needed |
|---|---|---|---|
| Kevin Joseph Storey died 28 Feb 1975 | REPORTED | User-supplied lead | Confirm via death registration/probate/will/coroner record; do not treat as fact until primary record seen |
| Death location Williamstown / Newhaven Private Hospital, East Kew | REPORTED | User-supplied lead | Confirm via death certificate/coroner file/probate; distinguish Newhaven Private Hospital (East Kew) from Newhaven (Phillip Island) |
| 1992 coronial finding/reopening/review concerning Kevin's death | REPORTED | User-supplied lead | Confirm via Coroners Court records; identify whether finding, reopening, inquest, review, or other action |
| Age 13 Mar 1992 "Inquest on death in cult hospital" | REPORTED | Secondary citations (Wikipedia etc.) | Obtain original article; confirm deceased identity, court, coroner, witnesses |
| Age 25 Aug 1992 "No sleep therapy – coroner" | REPORTED | Secondary citations (Wikipedia etc.) | Obtain original article; confirm same proceeding/patient; confirm actual finding text |
| 1975 Newhaven patient death due to deep sleep therapy claims | REPORTED | Secondary citations | Original reporting/coroner finding required; do not attribute to Kevin without confirmation |

## 3. Coroners Court Victoria - lawful pathway (for human action)

**Contact (user-supplied, verify before use):** Coroners Court Victoria, `coronerscourt.records@coronerscourt.vic.gov.au`, 1300 309 519.

**Before submitting any request, establish:**
- Is the 1992 record a finding, review, reopening, inquest, or another coronial action?
- Was the 1975 death originally investigated? What was the original file/reference?
- Does a later investigation reconsider the original circumstances?
- Does the relevant file survive, and is it restricted?
- Can an independent historical researcher request access? Is family relationship/interest required?
- Can a finding, summary, or redacted version be supplied if full file is restricted?

**Form 45 / interested-party caution:** Do not submit a Form 45 or represent the researcher as an interested party without explicit authorisation and a genuine legal basis. Prepare a draft request for human review only.

## 4. Draft records request (DRAFT - DO NOT SUBMIT WITHOUT AUTHORISATION)

> Subject: Historical records enquiry - reported 1992 coronial proceeding concerning 1975 death at Newhaven Private Hospital, East Kew
> 
> Dear Coroners Court Records,
> 
> I am making a lawful historical records enquiry on behalf of [AUTHORISED REQUESTER - INSERT NAME/ROLE]. I am seeking information about whether a coronial finding, inquest, reopening, review, or other coronial record exists concerning a death reported as occurring on 28 February 1975, reportedly associated with Newhaven Private Hospital, East Kew / Williamstown, Victoria. Secondary sources cite The Age articles dated 13 March 1992 ("Inquest on death in cult hospital") and 25 August 1992 ("No sleep therapy – coroner") as reporting a 1992 coronial proceeding concerning a Newhaven patient who died in 1975.
> 
> I request guidance on: (1) whether the relevant 1975 and/or 1992 record can be identified; (2) the record type and reference; (3) access conditions/restrictions; (4) whether an independent historical researcher may request access; (5) any Form 45/interested-party or other documentation required; and (6) whether a finding, summary, or redacted version is available if the full file is restricted.
> 
> I do not assert interested-party status. Please advise the lawful process.
> 
> Regards, [NAME / ORGANISATION / CONTACT - TO BE COMPLETED BY AUTHORISED HUMAN]

## 5. Alternative lawful sources if restricted

- Published coronial findings/summaries (if any).
- Original newspaper reports (Age 13 Mar 1992, 25 Aug 1992) via SLV/ProQuest.
- Court references in secondary legal/academic sources (verify against primary).
- PROV VPRS 24/VPRS 10010/VPRS 2638/other coroner series metadata (no WAF bypass).
- Parliamentary/hospital records only where lawfully accessible.

## 6. VPRS 24 search observations (FACTS - public API, 2026-12-03)

- `series_id:24 AND Storey` = 65 results (all fetched in prior pass). No Kevin Joseph Storey.
- `series_id:24 AND Story` = 14. No Kevin.
- `series_id:24 AND Kevin` in 1975 = 15. No Storey/Story.
- `series_id:24 AND 1975 AND Williamstown` = 0. `Newhaven` = 0. `Storey` = 1 false positive.
- `series_id:24 AND consignment_id:P0001 AND start_dt:[1975-02-24..1975-03-15]` = 143, no match.
- `series_id:24 AND 1992` = 37, no Storey/Story. `series_id:24 AND 1992 AND Storey/Story` = 0.
- **Interpretation:** The 1975 death may not have generated a VPRS 24 public inquest file under the same name; or file may be under different name/spelling/series; or 1992 proceeding may be in a different series or restricted. Not proof of absence.
