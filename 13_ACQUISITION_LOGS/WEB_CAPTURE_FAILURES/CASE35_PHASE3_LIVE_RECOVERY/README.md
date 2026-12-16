# Phase 3 HTTP 202 challenge-pattern captures

This folder contains 19 HTML response files, each recorded as HTTP 202, `text/html`, and 2,424 bytes.

Three response bodies were inspected and confirmed to be AWS WAF / JavaScript verification challenge pages rather than the requested catalogue records. The other 16 share the same response status and byte-count pattern and remain suspected challenge responses pending individual body review.

The original verification JSONs incorrectly label these 19 responses `AUTHENTICATED_OFFICIAL`. Preserve those originals unchanged; the effective review disposition is recorded in `14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_PHASE3_LIVE_RECOVERY/PHASE3_AUTHENTICATION_REVIEW_2026-12-16.csv`.

Do not cite these HTML files as evidence that the requested PROV catalogue record was retrieved.
