# Phase 3 live recovery — content-authentication review

**Review date:** 16 December 2026  
**Scope:** 42 candidate-level JSON verification records under `10_PHASE3_LIVE_RECOVERY/05_VERIFICATION/`.

## Result

<badge color="warning">19 apparent false-positive authentication statuses</badge>

All 42 verification records were reviewed at the metadata/status level:

| Record group | Count | Existing status | Review result |
|---|---:|---|---|
| HTTP 202 / 2,424-byte HTML responses | 19 | `AUTHENTICATED_OFFICIAL` | Suspected challenge/interstitial responses; do not treat as authenticated source content. |
| HTTP 200 responses | 19 | `AUTHENTICATED_OFFICIAL` | Capture succeeded at HTTP level; content-specific authentication and relevance review still required. |
| HTTP 403 responses | 3 | `ACCESS_BLOCKED` | Correctly treated as blocked; no source content acquired. |
| HTTP 400 response | 1 | `SEARCH_PROVIDER_ERROR` | Correctly treated as provider error; not source content. |
| **Total** | **42** | | |

## Challenge-response finding

The 19 HTTP 202 records all report HTML responses of 2,424 bytes, yet their verification JSON marks them `AUTHENTICATED_OFFICIAL`. Three corresponding downloaded HTML bodies were opened directly. They contained AWS WAF / JavaScript verification challenge content rather than the requested catalogue page:

- `P3-DOC-07088fcdcc5e1ca0.html` — JavaScript/robot verification page.
- `P3-DOC-f110c818cd53313a.html` — AWS WAF challenge page.
- `P3-DOC-ccce92a7d159b191.html` — AWS WAF challenge page.

For these three sampled records, the `gate.visible_text` in the verification JSON describes a catalogue item, but that text is not the actual captured HTML body. It appears to have been supplied from candidate metadata or an upstream description rather than extracted from the downloaded response. The recorded response hash and byte count point to the challenge HTML, not the catalogue record.

The other 16 records share the same HTTP status and response-byte pattern. Their bodies have not all been individually opened in this review, so they are marked `SUSPECT_CHALLENGE_RESPONSE` pending individual body checks rather than being asserted as confirmed challenge pages.

## Candidate IDs requiring downgrade/review

The 19 candidate IDs are listed in [the machine-readable review register](PHASE3_AUTHENTICATION_REVIEW_2026-12-16.csv). The three body-sampled IDs are:

- `P3-A04-10264642a3bf`
- `P3-A34-7ff2296ff65e`
- `P3-A35-5afa43ede1ed`

The remaining 16 HTTP 202 records should not retain an authenticated status until their captured response bodies are checked.

## Consequence for the completion report

The existing `phase3_completion_audit_20261203.json` reports 30 verified captures and zero document hash/size mismatches. That summary must be revalidated against the candidate-level results above. A successful HTTP response, an official-domain URL, or a candidate description is not proof that the body contains the requested official record.

The three HTTP 403 entries and the HTTP 400 provider error remain blocked/error outcomes. The 19 HTTP 200 entries are retained as captured responses but still require source-specific content review; HTTP 200 alone is not authentication.

## Required correction

1. Preserve all original verification JSON files unchanged.
2. Add this review register as a versioned correction layer.
3. Change the effective review disposition of the 19 HTTP 202 records to `SUSPECT_CHALLENGE_RESPONSE` pending body-by-body inspection.
4. Re-run the Phase 3 completion audit with actual response-body checks and a corrected denominator.
5. Keep the HTTP 200 captures as source candidates until their content and relevance are reviewed.
6. Do not cite a challenge page as evidence of a PROV catalogue record or as proof that the underlying physical record was accessed.

This review does not establish the contents of any unexamined physical archival record. It identifies a mismatch between the recorded verification status and the actual HTTP response body for the sampled cases.
