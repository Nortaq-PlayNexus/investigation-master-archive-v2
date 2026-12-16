# Case Study 35 ? final non-destructive gate validation

**Status: BLOCKED ? do not resume acquisition.** Production worker and queue were not touched. Classifier: `case35-relevance-gate-2026-12-02.v7`.

## Final batch

- Candidate results evaluated: **590** (retained anchor plus explicit negative-control queries).
- Candidate document downloads: **0**; raw document-fetch calls: **0**; candidate URL matches: **0**.
- Search errors: **0**.

| Class | Count |
|---|---:|
| DIRECT | 6 |
| INDIRECT | 2 |
| CONTEXTUAL | 0 |
| WEAK | 0 |
| IRRELEVANT | 443 |
| AMBIGUOUS | 139 |

## Manual review

- Accepted candidates manually inspected: **8 / 8**.
- Rejected or ambiguous candidates manually inspected: **20**.
- Final-sample false positives: **0**.
- Confirmed unresolved final-sample false negatives: **0**.
- Two earlier classifier misses were corrected before this final v7 pass: Raynor C. Johnson middle-initial matching and exact Family article metadata.

### Accepted evidence

- **INDIRECT** ? `Beyond the aetiology debate: the “great LSD scandal” at Newhaven Private Hospital & the social foundations of mental health legislation in Victoria, Australia` ? The title explicitly names Newhaven Private Hospital, the great LSD scandal, and Victorian mental-health legislation; this is a documentary lead requiring later authentication, not proof from the source domain alone. URL: `http://hdl.handle.net/11343/208997`
- **DIRECT** ? `Anne Hamilton-Byrne and the Family` ? The title explicitly names Anne Hamilton-Byrne and/or The Family; the visible article, review, chapter, DOI, or university metadata provides documentary context. URL: `https://online.ucpress.edu/nr/article-pdf/24/1/31/406838/nr.2020.24.1.31.pdf`
- **DIRECT** ? `Re ANNE HAMILTON-BYRNE and Others` ? The title explicitly names Anne Hamilton-Byrne and the VR/1995/129 result URL is a legal-report identifier; this is a direct legal control. URL: `https://doi.org/10.25291/vr/1995-1-vr-129`
- **DIRECT** ? `Anne Hamilton-Byrne and the Family` ? The title explicitly names Anne Hamilton-Byrne and/or The Family; the visible article, review, chapter, DOI, or university metadata provides documentary context. URL: `https://doi.org/10.1525/nr.2020.24.1.31`
- **DIRECT** ? `Review of The Family` ? The title explicitly names Anne Hamilton-Byrne and/or The Family; the visible article, review, chapter, DOI, or university metadata provides documentary context. URL: `https://scholarworks.gvsu.edu/cgi/viewcontent.cgi?article=1196&context=communalsocieties`
- **DIRECT** ? `The Family (founded by Anne Hamilton-Byrne)` ? The title explicitly names Anne Hamilton-Byrne and/or The Family; the visible article, review, chapter, DOI, or university metadata provides documentary context. URL: `https://doi.org/10.5281/zenodo.24093650`
- **DIRECT** ? `Documenting the Unheard: The Poetics of Listening and Empathy in The Family` ? The title explicitly names Anne Hamilton-Byrne and/or The Family; the visible article, review, chapter, DOI, or university metadata provides documentary context. URL: `http://dx.doi.org/10.1017/9789048552832.008`
- **INDIRECT** ? `Nurslings of Immortality . Raynor C. Johnson` ? The title explicitly names Raynor C. Johnson, an established historical network person, and the DOI/journal metadata identifies a documentary record; Family linkage remains an investigative lead. URL: `https://doi.org/10.1086/485207`

## Gate enforcement

- Production interception test: **PASS** using `RecursiveDiscovery._acquire_candidate`.
- Direct and indirect controls reached the mocked fetch path.
- Irrelevant and ambiguous controls were recorded as `relevance_skipped` before fetch, created no downloaded manifestation or local file, and retained candidate-visible evidence in the audit payload.
- The gate is not satisfied by a government, court, Royal Commission or archival domain alone.

## Call path

- `RecursiveDiscovery.search_and_acquire()` (`govdoc/discovery.py:3400`) evaluates the query before `_search_query()` (`3437?3458`, through `evaluate_relevance()` ? `query_relevance_gate()`).
- Results are persisted, then `_acquire_candidate()` (`govdoc/discovery.py:2866`) checks the candidate with `candidate_relevance_gate()` (`2903`) and records the independent `search_result` decision (`2908`).
- Rejected/ambiguous candidates exit at `2921?2986`; the first candidate-document fetch is only `_ensure_fetcher()`/`_fetch_public_bytes()` at `2988?3001`.
- Candidate-visible evidence is assembled by `_candidate_text()` (`govdoc/relevance.py:470?510`); source provenance is not included in that text. Decisions carry classifier version, fingerprint, subject ID, gate evidence and timestamp through `RelevanceStore.record()` (`govdoc/relevance.py:1337?1409`).

## Deletion audit

- Proposed manifest: `proposed_irrelevant_acquisition_deletion_20261202.json`.
- **93** unique documents / **96** manifestations / **3** duplicate manifestations.
- All 96 paths resolve inside `03_ACQUIRED_DOCUMENTS`; all are currently absent; all retain database/provenance/audit rows.
- No deletion was performed in this stage. Fresh content reaudit is incomplete because **75** forensic sidecars are unavailable; no further deletion is authorized.

## Blockers

- No official police/FOI candidate with a visible Family-network connection appeared; the accepted article only mentions police investigations in its snippet.
- No genuine Kedesh-plus-Family/Case-35 positive result appeared; Kedesh hits were unrelated or ambiguous.
- No CCI/CTJH/VPRS/VPOL/PROV/NAA/TNA identifier appeared in candidate-visible metadata.
- No genuine positive St Gabriel's, St Paul's/Phillip Island, or Santiniketan property/institution result appeared.
- This stage intentionally performed no document-content download, so accepted leads remain metadata-level leads pending separately authorized acquisition and independent content authentication.

- The earlier `validation_batch_20261202.json` is explicitly excluded: it fetched five files into a validation-only directory. It did not modify `03_ACQUIRED_DOCUMENTS`, but it was not a compliant no-download validation.
- **Resume: NO. Acquisition authorization: NO.**
