# Phase 19 Executive Summary

Date: 2026-11-16

## Result

Phase 19 is evidence-bounded and remains open. No reported target primary record was recovered. The principal new result is official PROV catalogue metadata identifying `VPRS 18582/C5/178`, citation `S CI 1994 04660`, titled `In the matter of Anne Hamilton-Byrne, William Eric Hamilton-Byrne & Elizabeth Jean Whitaker Volume 1`.

The entry is a physical, published North Melbourne file with no access restriction shown in the API. It is not the underlying court file, an exhibit, or a recovered extradition package. The associated record page did not provide file bytes or establish orderability.

## Other New Leads

- `VPRS 17379/P0008/7133`, `S PRB 2015 07149 Peter Kibby`, is a catalogue entry for a probate file. It is not evidence of the reported 365-page handwritten statement.
- Four `VPRS 267` civil-case catalogue entries name Anne Hamilton-Byrne and related parties. Their relationship to the investigation remains unverified.
- PROV exact phrase searches for `Santiniketan Park Association` and `Kai Lama` returned zero records.
- PROV `Operation Forest` results were unrelated forestry records. PROV `Extradition` results were older or unrelated records.

## Priority Status

| Workstream | Status | Evidence position |
|---|---|---|
| A Extradition package and SDNY file | Open | Secondary case capture and official access guidance only |
| B Kibby statement | Open | Testimony lead and unrelated/adjacent probate catalogue lead |
| C Exhibit 10 | Open | Judgment reference only; exhibit not recovered |
| D Operation Forest | Open | Testimony lead; no original file or inventory |
| E Raid records | Open | Secondary/testimony leads only |
| F New Zealand records | Open | Full cited judgment and primary records not retrieved |
| G Financial/property records | Open | No primary accounting or title file recovered |
| H International records | Open | No primary records investigated or acquired |
| I Public testimony | Partially preserved | Existing local official transcript and extraction; testimony is not underlying evidence |

## Controls

- Baseline: `data/phase19/PHASE19_BASELINE_FILE_HASHES.csv`.
- Raw official captures: `evidence/phase19/prov_api/`.
- Search and provenance controls: `PHASE19_SEARCH_LOG.csv`, `PHASE19_SOURCE_REGISTER.csv`, and `PROV_API_CAPTURE_MANIFEST.csv`.
- No external requests or contacts were made. Existing NAA, PROV, SDNY, and Victoria Police statuses were preserved without duplication.

## Conclusion

Phase 19 has converted a previously unverified archival avenue into a specific PROV/SCV catalogue lead, but it has not converted that lead into a recovered primary record. All substantive claims remain bounded by the source tier and recovery statuses in the registers.

## Post-Phase-19 Newhaven Follow-up (2026-11-17)

Read-only identifier-scoped PROV searches located additional Newhaven-specific catalogue metadata. `VPRS 7591/P0005/5344` and `VPRS 28/P0009/3615` identify Marion Joan Vilimek probate metadata with a 1979 death date and Kew residence. `VPRS 267/P0002/194845` names Newhaven Private Hospital Proprietary Limited, `VPRS 18582/P0001/2644` names trustees of Vilimek Family Trust, and four restricted `VPRS 17369` files concern Newhaven buildings, registrations, staffing, and investigations. None of these physical records was acquired.

The exact 1992 coronial result is `VPRS 24/P0010`, a closed consignment of 565 items with control symbols `920001`-`920563`; no target item was identified. The Coroners Court Form 45 pathway was confirmed, but no request or contact was made. The detailed search and limitation record is `PHASE_32/04_NEWHAVEN/prov_catalogue_search.md`.
