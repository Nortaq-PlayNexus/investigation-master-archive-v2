# Newsbot Validation Report

- **Run ID:** validation_20261115_183515
- **Timestamp:** 20261115_183515
- **Source type:** unknown
- **Overall status:** **FAIL**

## Summary

- Total records: 1
- Valid records: 0
- Invalid records: 1
- Errors: 3
- Warnings: 0
- Duplicates: 0
- Missing field entries: 2
- Unexpected nulls: 0

## URL Validation

- syntactic_valid: 1
- syntactic_invalid: 0
- missing: 0
- malformed_or_invalid: 0
- exact_duplicates: 0
- normalized_duplicates: 0

## Quality Scores

- **schema_completeness**: 50.0 — Percentage of required schema fields present and non-null per record (description gets 0.5 if present but empty).
- **url_validity**: 100.0 — Percentage of records with syntactically valid http/https URLs and valid domains (no live reachability checks).
- **record_integrity**: 0.0 — Percentage of records with no ERROR-level structural findings.
- **duplicate_rate**: 100.0 — 100 - (main duplicate detections / total records * 100), using exact URL, normalized URL, duplicate title, and duplicate repo detections.
  - main_duplicate_count: 0
- **metadata_quality**: 100.0 — 100 - (unexpected null/empty/type issues per record * 8), clamped; expected LLM nulls when disabled are not penalized.
- **report_consistency**: 25.0 — 100 if consistency checks pass (or not evaluated); -25 per detected consistency issue when evaluated.
  - status: evaluated
- **Average score (informational):** 62.5
- **Critical errors (independent):** 3
- Note: Average/component scores are informational only; critical errors are reported independently and must not be concealed by averages.

## Report Consistency

- Checked: True
- Consistent: False
- Issue: `record_count_mismatch`
- Issue: `titles_not_found_in_report`
- Issue: `urls_not_found_in_report`
- reported_relevant_count: 0
- actual_relevant_count: 1
- sample_missing_titles: 1
- sample_missing_urls: 1

## Duplicate Reports

- None

## Critical Errors

- [unknown_source_type] rec=0 field=source: Unexpected or missing source identifier: None
- [missing_required_field] rec=0 field=description: Missing required field 'description'
- [missing_required_field] rec=0 field=source: Missing required field 'source'

## Findings (first 300)

- **ERROR** `unknown_source_type` rec=0 field=source: Unexpected or missing source identifier: None
- **ERROR** `missing_required_field` rec=0 field=description: Missing required field 'description'
- **ERROR** `missing_required_field` rec=0 field=source: Missing required field 'source'
