# Phase 3 continuation audit ? batch 03

- Run: `case35-phase3-live-20261202-01`
- Batch: `case35-phase3-continuation-20261203-03`
- Audited: `2026-12-02T13:39:24+00:00`
- Checkpoint: **74/74**
- Classifier: `case35-relevance-gate-2026-12-02.v7`

## Result

- v7-accepted candidates: **5** (`2` DIRECT, `3` INDIRECT)
- Transport captures: **4**
- Usable structured metadata captures: **1**
- Preserved AWS WAF challenge shells: **3**
- Route/provider failure: **1** (Victorian Reports litigation-history GET, HTTP 400)
- Duplicate captures: **0**
- Access-control bypasses: **0**

### Documentary assessment

- `P3-A32` ? Victorian Reports JSON returned structured metadata for **Re ANNE HAMILTON-BYRNE and Others**, citation `[1995] 1 VR 129`, decision date `16/08/1994`, DOI `10.25291/VR/1995-1-VR-129`, and handle `1707/24102`. It did not return the judgment text.
- `P3-A33` ? the GET attempt returned HTTP 400 with no body. The acquired parent HTML defines `litigationHistoryAjax` as `POST`; no POST was attempted in this batch.
- `P3-A34`?`P3-A36` ? PROV returned 2,424-byte AWS WAF verification shells. They do not establish the existence, identity, contents, or access status of the searched records.

## Integrity

- Phase 3 manifest entries checked: **37**; mismatches: **0**
- Protected Phase 2 manifest entries checked: **16**; mismatches: **0**
- Protected baseline inputs checked: **19**; mismatches: **0**

Phase 1 remains paused. Phase 2 outputs, databases, manifests, and protected inputs were not modified.
