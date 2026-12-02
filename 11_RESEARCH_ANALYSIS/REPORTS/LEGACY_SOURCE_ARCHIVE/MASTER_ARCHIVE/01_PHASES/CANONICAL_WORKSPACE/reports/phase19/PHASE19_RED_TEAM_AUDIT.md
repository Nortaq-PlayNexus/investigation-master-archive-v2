# Phase 19 Red-Team Audit

Audit date: 2026-11-16

## Findings

### Critical: No Target Primary Record Recovered

The extradition package, SDNY file, Kibby statement, Exhibit 10, Operation Forest originals, raid records, and other priority targets remain unrecovered. The executive summary and document register state this directly.

### High: Catalogue Metadata Was Not Inflated

The new PROV hits are labelled `CATALOGUE_METADATA_ONLY` or `CATALOGUE_ENTRY_LOCATED_NOT_RECORD_RECOVERED`. No catalogue title is presented as proof of file contents, custody beyond the catalogue, or access.

### High: PROV Access Fields Need Caution

The API says `access_restriction: No` for the strongest lead, while the captured record page does not expose content or establish separate ordering. The contradiction is recorded in `PHASE19_CONTRADICTION_REGISTER.csv`; no open-access claim is made.

### High: Generic Searches Produced False Positives

`Operation Forest` returned forestry records and `Extradition` returned unrelated/adjacent records. These are marked false positives or adjacent records and are not used to corroborate the investigation.

### Medium: Person-Name Matches Are Not Identity Proof

The Peter Kibby probate entry and several Anne Hamilton-Byrne civil/probate entries are treated as leads only. No identity, contents, or relevance is inferred from a name match.

### Medium: Existing Statuses Were Not Duplicated

NAA, PROV148202, Victoria Police FOI, SDNY PDR002, William/UK drafts, and other prior statuses are carried forward. No external contact or submission occurred.

### Medium: Search Failures Are Not Absence Findings

HTTP 403, 404, sign-in, transport errors, and zero-result responses are recorded with limitations. None is described as proof that a record does not exist.

### High: User-Pasted Source Contains Contamination

The pasted material includes a clean reported opinion followed by vLex links, unrelated search results, and AI-generated summaries. Only the judicial text matching S009 was used. The appended material is excluded from the source and contradiction registers as evidence.

## Privacy and Safety

- No private survivor data was collected or reproduced.
- No external communication, fee, account, login, or request was initiated.
- Sensitive probate and personal-name catalogue leads are limited to official identifiers and metadata.

## Control Checks

- Baseline inventory present and hashed.
- Raw official captures present and hashed.
- Final Phase 19 output set present and hashed in `data/phase19/PHASE19_OUTPUT_HASHES.csv`.
- Search URLs and query strings logged.
- Source tiers and limitations documented.
- Negative searches and contradictions registered.
- No Git repository available; SHA-256 inventory is the control reference.

## Audit Result

PASS WITH OPEN GAPS. Phase 19 produces a reproducible official catalogue lead and bounded negative-search record, but it does not close any priority recovery target.
