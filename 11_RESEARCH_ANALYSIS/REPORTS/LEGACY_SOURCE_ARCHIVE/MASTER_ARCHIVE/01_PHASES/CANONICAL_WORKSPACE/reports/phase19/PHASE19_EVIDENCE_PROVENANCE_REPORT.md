# Phase 19 Evidence Provenance Report

## Acquisition Chain

1. Existing workspace contents were hashed before Phase 19 outputs were written. See `data/phase19/PHASE19_BASELINE_FILE_HASHES.csv`.
2. The official PROV API query builder was fetched from `https://prov.vic.gov.au/prov-collection-api`.
3. Exact API query URLs and raw JSON responses were captured under `evidence/phase19/prov_api/`.
4. The capture manifest records retrieval time, URL, local path, content type, SHA-256, and classification.
5. The relevant catalogue fields were transcribed into `PHASE19_ARCHIVAL_HOLDINGS_REGISTER.csv` without claiming that any physical file was acquired.
6. The direct PROV record page was separately captured to preserve the access/orderability limitation.
7. `data/phase19/PHASE19_OUTPUT_HASHES.csv` hashes the final Phase 19 reports, data, logs, and evidence set. It excludes itself by design.

## Captured Official Artifacts

| Artifact | Classification | Hash control |
|---|---|---|
| `PROV_API_QUERY_BUILDER_20261116.html` | Official API guidance | `PROV_API_CAPTURE_MANIFEST.csv` |
| `PROV_API_20261116_01_operation-forest.json` | Official catalogue response | `PROV_API_CAPTURE_MANIFEST.csv` |
| `PROV_API_20261116_02_peter-kibby.json` | Official catalogue response | `PROV_API_CAPTURE_MANIFEST.csv` |
| `PROV_API_20261116_03_anne-hamilton-byrne.json` | Official catalogue response | `PROV_API_CAPTURE_MANIFEST.csv` |
| `PROV_API_20261116_04_william-eric-hamilton-byrne.json` | Official catalogue response | `PROV_API_CAPTURE_MANIFEST.csv` |
| `PROV_API_20261116_05_s-ci-1994-04660.json` | Official catalogue response | `PROV_API_CAPTURE_MANIFEST.csv` |
| `PROV_API_20261116_06_santiniketan-park-association.json` | Official zero-result response | `PROV_API_CAPTURE_MANIFEST.csv` |
| `PROV_API_20261116_07_kai-lama.json` | Official zero-result response | `PROV_API_CAPTURE_MANIFEST.csv` |
| `PROV_API_20261116_08_extradition.json` | Official catalogue response | `PROV_API_CAPTURE_MANIFEST.csv` |
| `PROV_RECORD_20261116_SCI_1994_04660.html` | Official record page | `PHASE19_SOURCE_REGISTER.csv` |

## Existing Evidence Boundaries

- `sources/S009_extradition_1993.md` remains a secondary capture and is not PACER-certified.
- `data/phase17/S011_transcript_extracted.json` and the local S011 PDF remain direct testimony materials, not the records described in testimony.
- `sources/S016_kibby_v_registrar_of_titles_1998.md` remains a captured judgment text; its Exhibit 10 reference is not the exhibit itself.
- The user-provided full reported SDNY text is a provenance cross-check of S009, not an independent official copy. Its appended vLex links, unrelated search results, and AI-generated summaries were excluded.
- Existing request/status records are administrative evidence only.

## Integrity and Limitations

The raw API captures are the authoritative Phase 19 record of what the official endpoint returned at retrieval time. They are not certified copies of the physical records. The API and record-page access fields do not establish that a file was viewed, copied, or ordered. No new survivor or private-person data was collected.
