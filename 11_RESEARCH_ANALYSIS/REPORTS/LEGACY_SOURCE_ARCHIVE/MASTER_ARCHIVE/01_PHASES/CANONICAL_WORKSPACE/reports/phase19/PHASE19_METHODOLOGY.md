# Phase 19 Methodology

Date of work: 2026-11-16

## Scope

Phase 19 is a primary-record recovery and authentication phase for the Lake Eildon / The Family investigation. It separates original records, official catalogue metadata, procedural guidance, testimony, secondary captures, and search-engine snippets. A catalogue hit is not treated as recovery of the described physical record.

## Control Baseline

- The workspace was inventoried before Phase 19 evidence capture.
- `data/phase19/PHASE19_BASELINE_FILE_HASHES.csv` contains 1,198 pre-existing files and SHA-256 hashes.
- No Git repository exists; the hash inventory is the change-control reference.
- New work is confined to `reports/phase19/`, `data/phase19/`, `evidence/phase19/`, and `logs/phase19/`.

## Evidence Tiers

- `E1`: original record bytes or an official certified record copy.
- `E2`: official archival/court catalogue or API metadata identifying a record.
- `E3`: official custodian guidance or access procedure.
- `E4`: direct testimony, captured judgment text, or a secondary source describing a record.
- `E5`: search-engine snippet or unverified lead.

Phase 19 acquired no new `E1` target record. It captured `E2` PROV API responses and `E3` procedural pages. Existing `E4` material remains bounded by the Phase 18 provenance register. `E5` material is logged only as a lead.

## PROV API Method

The official query builder at `https://prov.vic.gov.au/prov-collection-api` identifies the API base as `https://api.prov.vic.gov.au/` and the query route as `/search/query`. Exact phrase searches were made with `wt=json`, `rows=100`, and `start=0`. Raw responses were saved under `evidence/phase19/prov_api/` and hashed in `data/phase19/PROV_API_CAPTURE_MANIFEST.csv`.

The API returned the following target-related metadata:

- `VPRS 18582/C5/178`, `S CI 1994 04660`, the physical published volume naming Anne Hamilton-Byrne, William Eric Hamilton-Byrne, and Elizabeth Jean Whitaker.
- `VPRS 17379/P0008/7133`, `S PRB 2015 07149 Peter Kibby`, a physical published probate file.
- Four `VPRS 267` civil-case catalogue leads naming Anne Hamilton-Byrne and related parties.

The API did not return a Santiniketan Park Association or Kai Lama exact phrase result. `Operation Forest` and `Extradition` returned unrelated or adjacent records and are logged as false positives.

## Search and Access Rules

- Exact URL, query, method, result, and limitation are recorded in `PHASE19_SEARCH_LOG.csv`.
- HTTP errors, authentication pages, transport errors, and zero-result searches are access outcomes, not proof of nonexistence.
- Official guidance is not proof that a custodian holds a case-specific record.
- No external request, email, phone call, payment, login, or submission was made.
- No private survivor data was collected or reproduced.

## Status Vocabulary

- `CATALOGUE_ENTRY_LOCATED_NOT_RECORD_RECOVERED`: official metadata identifies a possible record; the record itself was not acquired.
- `HOLDING_UNCONFIRMED`: a source describes a record or pathway, but custody was not authenticated.
- `SEARCHED_NOT_LOCATED`: the defined search did not produce the target record.
- `REFERENCED_EXHIBIT_NOT_RECOVERED`: a judgment or testimony references an exhibit, but the exhibit is absent.
- `SEARCH_FALSE_POSITIVE`: a search returned a record matching generic words but not the target matter.

## Limitations

The PROV API `access_restriction` field is metadata, not a guarantee that a physical item can be ordered or viewed. The captured record page did not expose the underlying file and its order/access language requires official clarification. The SDNY and NARA pages establish a procedure, not a case-file holding. Existing S009, S011, and S016 materials remain source-bounded and are not upgraded by Phase 19.
