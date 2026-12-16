# PROV VPRS 24 series-route follow-up

**Target:** reported `VPRS 24/71/827A` Newhaven inquest lead

Two additional ordinary public routes passed the v7 gate because they repeat the exact archival identifier in the target-specific candidate context:

- `GET https://prov.vic.gov.au/archive/VPRS24/about` - `P4-DOC-prov-vprs24-about.html`
- `GET https://prov.vic.gov.au/archive/VPRS24/record_groupings` - `P4-DOC-prov-vprs24-record-groupings.html`

Both returned HTTP 202, `x-amzn-waf-action: challenge`, and a WAF shell rather than catalogue content. With the previously tested `/records` route, this establishes only that the ordinary public VPRS 24 route family was transport-blocked during this pass. It does **not** establish that the item is absent or identify the item.

No challenge token, cookie, browser automation, or access-control bypass was used. The rejected `Kevin Storey` and `Kevin Story` Coroners Court search variants were not fetched because v7 classified the visible candidates as insufficiently target-linked for acquisition.
