# PROV route observation - VPRS 24 `/records`

- **Target:** reported `VPRS 24/71/827A` Newhaven inquest lead
- **Route:** <https://prov.vic.gov.au/archive/VPRS24/records>
- **v7 preflight:** `P4-GATE-PROV-VPRS-24-71-827A`

An ordinary public GET was preserved as `P4-DOC-prov-vprs24-records`. It returned HTTP 202, zero body bytes, and `x-amzn-waf-action: challenge`. Under the Phase 4 boundary this is an unavailable WAF response, not catalogue evidence.

A separate public rendering fetch exposed the route structure: the page identifies a PROV `Series` with entity id `24`, identifier `VPRS`, and `records` tab, and links to `/about`, `/records`, `/record_groupings`, `/related_record_series`, and `/related_functions`. The visible table is client-rendered and showed only loading/placeholder state, not item rows. This is an interface observation, not item-level metadata.

No challenge token, cookie, browser automation, or access-control bypass was used. The item identity, custody, and relation to Kevin Joseph Storey/Story remain unresolved.
