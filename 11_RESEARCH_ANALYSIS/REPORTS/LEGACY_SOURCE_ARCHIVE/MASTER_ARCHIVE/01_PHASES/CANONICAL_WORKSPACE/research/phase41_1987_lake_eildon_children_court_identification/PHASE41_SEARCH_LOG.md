# Phase 41 Search Log

| Date | Type | Query/Action | Purpose | Key Results | Limits/Exclusions | Notes |
|---|---|---|---|---|---|---|
| 2026-11-30 | filesystem | Enumerate investigations and key archive structures | Identify relevant local archives | Found lake-eildon-the-family, NEWHAVEN_MISSING_ARCHIVE, Hamilton_Byrne_Childrens_Court_2009, backups, master archive | Inventory noise in master archive | Mapped Phase 14/17/35 and CS35 locations |
| 2026-11-30 | content-search | Targeted Select-String for raid terms (14 August 1987, six/seven children removed, Kai Lama, Community Welfare Services Act, Children’s Court, Fogarty J, Peter Kibby, VPRS refs) | Locate raid/care/court evidence | Key hits: S001/S006/S008/S011, Age EVIDENCE-NEWS-002, Cusack EVIDENCE-SEC-001, Creese VSC 153, Phase 17/35 registers | Master inventory CSVs noisy | Read key files directly |
| 2026-11-30 | file-read | Age 17 Aug 1987 (EVIDENCE-NEWS-002 transcription/extraction/metadata) | Establish contemporary report | Six children aged 12-17 removed; to be taken to Children’s Court 17 Aug 1987 for care/protection under Community Welfare Services Act; identities being established; Nunawading CPS + FedPol; AFP/FHIC separate investigations | Original print not independently verified in this run | Core contemporary source |
| 2026-11-30 | file-read | S006/S001/S011/S008/Cusack/Creese VSC153/Phase17/Phase35 | Cross-reference identities, counts, agencies, court mentions | Count discrepancy 6 vs 7; Ben Shenton publicly self-identified as present/freed in raid; Sarah/Leeanne escapees/triggers; no 1987 care proceeding number found | Secondary/testimony limits noted | See registers |
| 2026-11-30 | content-search | Python search across all investigations for VPRS 10071/16749/16205/State Ward Litigation Files/SCIS | Check archival references named in directive | No raid-specific references found in lake-eildon-the-family/NEWHAVEN_MISSING_ARCHIVE; generic wardship series references exist in other investigations | Broad background search; results reviewed by tail | Recorded as unresolved archival lead |
| 2026-11-30 | file-read | Hamilton_Byrne_Childrens_Court_2009 overview | Assess relevance | DOHS v Ms K & Mr L [2009] VChC 3 is unrelated to 1987 raid | Different matter | Excluded |

## Key observations
- Contemporary Age report (17 Aug 1987, EVIDENCE-NEWS-002) is the strongest local source for the removal count, age range, and intended Children’s Court care/protection application under the Community Welfare Services Act.
- No local primary child-protection file, Children’s Court register entry, case number, or care order for the 1987 removal was located.
- The six removed children are not individually identified in local primary records; public survivor accounts name some individuals but do not definitively reconcile to the six-person 12-17 cohort reported by The Age.
