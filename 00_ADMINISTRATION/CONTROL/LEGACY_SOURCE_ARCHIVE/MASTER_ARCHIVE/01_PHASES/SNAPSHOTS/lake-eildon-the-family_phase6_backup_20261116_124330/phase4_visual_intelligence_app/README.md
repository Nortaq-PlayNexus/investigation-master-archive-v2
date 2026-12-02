# Investigation Dashboard (static)

Local, evidence-linked dashboard for the Lake Eildon / The Family workspace. Reads master registers and preserved source/visual-intelligence datasets from this folder (no server-side processing).

## Run
From this folder:
```powershell
python -m http.server 8000
```
Open: http://localhost:8000

## Sections (Phase 10)
1. Investigation statistics
2. Master timeline
3. Criminal accountability register
4. Person & organisation explorer
5. Survivor testimony index
6. Allegation-to-evidence matrix
7. Police investigation timeline
8. Institutional network graph
9. Legal proceedings explorer
10. Geographic map of relevant historical locations
11. Source provenance explorer
12. Contradiction & uncertainty tracker
13. Outstanding records & research queue

## Evidence rules
- Distinguishes **allegation/testimony**, **reported outcomes**, and **established findings** as recorded in workspace sources/registers.
- Visual categories (Convicted, Charged, Investigated, Alleged, Witness, Survivor, Organisation, Government institution, Unverified lead) are status labels from available records and **do not imply guilt**.
- Items link to source IDs / provenance fields; missing records remain explicitly marked. No speculative private locations or non-public identities added.
