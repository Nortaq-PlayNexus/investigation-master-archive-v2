# NXIVM intake protocol

This protocol maps the requested operation to the archive's existing
preservation and review gates.

| Operation | Intake treatment |
|---|---|
| Preserve complete AI response | Copy exact input bytes into `01_RAW_RESEARCH_BATCHES`; hash and record the batch |
| Extract URLs | Store every normalized URL and original line numbers in `urls` |
| Extract people and organisations | Store conservative candidate mentions and stable local candidate keys; no identity resolution |
| Extract dates and document identifiers | Store raw values, source lines, and extraction status |
| Check availability | Record public URL status, redirects, content type, errors, and retrieval time |
| Check authenticity | Keep `NOT_ESTABLISHED` or a conservative provenance status; URL reachability is not authenticity |
| Download public documents | Retrieve only public HTTP(S) endpoints into `03_VERIFICATION`; never bypass controls |
| Preserve filename and metadata | Retain the response filename in SQLite and record the safe local path, URL, type, time, size, and hash |
| Hash and deduplicate | SHA-256 every downloaded item; exact hashes are linked without overwriting existing files |
| Extract searchable text | Use available local text/PDF extraction and retain a separate derived sidecar |
| Record page references | Store page number, Bates/identifier signals, text hash, and character count |
| Independently verify claims | Human-controlled review only; the intake script makes no substantive finding |
| Update document/source register | Operational SQLite/CSV snapshots first; global canonical registers only through reviewed additive migration |
| Update entities/relationships | Candidate rows only until an explicit identity/relationship review |
| Update timeline and financial/corporate records | Tables exist in SQLite and exports; only sourced, reviewed rows may be promoted |
| Missing records | Failed, restricted, and referenced-but-not-obtained records enter `missing_documents` |
| Cross-department comparison | Use shared local keys and exact source/document references; do not equate name matches |
| Contradictions | Record candidate contradiction lines as `UNREVIEWED` until both attributable statements are compared |
| Research leads | Record open questions with evidentiary value, novelty, recoverability, relevance, and priority fields |
| Department feedback | Generate four prompts containing only department-relevant outstanding questions |

## Status rules

- `UNREVIEWED` and `UNKNOWN` are not verified findings.
- `REPORTED`, `INVESTIGATIVE LEAD`, `HYPOTHESIS`, `NOT ESTABLISHED`, and
  `CONTRADICTED` retain their controlled meanings.
- New working-layer documents have no global `D` ID until the archive's
  canonical source/document and migration policies are satisfied.
- Existing `NXIVM_EFTA` records remain separate from unrelated Hamilton-Byrne,
  The Family, Lake Eildon, Newhaven, Whitaker, and other workstreams.
