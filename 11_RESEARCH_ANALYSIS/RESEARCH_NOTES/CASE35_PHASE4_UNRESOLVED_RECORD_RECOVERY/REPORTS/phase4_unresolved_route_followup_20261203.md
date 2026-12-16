# Phase 4 unresolved-route follow-up - 2026-12-03

## PROV route family

The accepted v7 gates for the VPRS 24 `/records`, `/about`, and `/record_groupings` routes were tested through ordinary public GET requests. All returned AWS WAF challenge shells rather than admitted catalogue content:

- `/records`: HTTP 202, zero bytes, `x-amzn-waf-action: challenge`.
- `/about`: HTTP 202, 2,424-byte WAF shell, `x-amzn-waf-action: challenge`.
- `/record_groupings`: HTTP 202, 2,424-byte WAF shell, `x-amzn-waf-action: challenge`.

These results establish only a transport boundary. They do not establish that VPRS 24/71/827A is absent, nor do they establish an item title, PID, custody, grouping, inquest number, finding, or relation to Kevin Joseph Storey/Story.

## Coroners Court variants

The exact-name variants `Kevin Storey` and `Kevin Story` were evaluated under v7 but rejected as insufficiently target-linked visible candidates. Neither route was fetched. The spelling conflict remains open and is not normalised.

## Lawful next route

Three unsent metadata-only enquiry drafts were created:

- `08_LAWFUL_ENQUIRIES/p4-req-001_vprs24_storey.json` and `.md`: PROV/Coroners metadata request anchored to the immutable 1992 newspaper record (Kevin Joseph Storey, death 25 February 1975, Newhaven Private Hospital Kew, Melbourne Coroners Court, Deputy State Coroner Wendy Wilmoth).
- `08_LAWFUL_ENQUIRIES/p4-req-002_f12_0316.json` and `.md`: Department of Health/PROV custody and FOI-linkage metadata request for F12/0316.
- `08_LAWFUL_ENQUIRIES/p4-req-003_foi_00071607.json` and `.md`: originating-agency and disclosure-log metadata request for FOI-00071607.

No enquiry was sent, no restricted contents were requested, and no Phase 2/3 register was modified.
