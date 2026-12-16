# Phase 4 findings - 2026-12-03

## Scope

Phase 4 is a separate documentary-recovery workspace after the Phase 3 `75/75` checkpoint. Phase 3 remains closed and is referenced through `00_CONTROL/phase3_immutable_evidence_manifest.csv`. No Phase 2, baseline, original, protected database, or restricted-record boundary was changed.

## Findings

1. **Victorian Reports legal identity is corroborated.** Official publisher metadata and independent Crossref metadata identify *Re ANNE HAMILTON-BYRNE and Others*, `[1995] 1 VR 129`, decision date 16 August 1994, pages 129-149, DOI `10.25291/VR/1995-1-VR-129`, and catchwords concerning conspiracy matters.
2. **A truncated official procedural summary was recovered.** The documented client component issued an ordinary empty-body POST to `/judgment/view/1995-1-VR-129`. The HTTP 200 JSON response contains XML marked `truncated="true"` and reports a two-count presentment, the Crown case as described by the publisher, and a reservation of jurisdiction questions to the Full Court. These are reported allegations and procedural facts, not a final finding or proof of the allegations.
3. **Complete legal outcome remains unresolved.** The response does not provide complete reasons, final orders, conviction, sentence, or later disposition. The separate `/judgment/report/...` response supplies citation, legislation, and incoming-citation metadata. The Phase 3 litigation-history response remains an empty HTML container and does not establish absence of later litigation.
4. **PROV alternative route was tested without bypass.** `/archive/VPRS24/records`, `/about`, and `/record_groupings` are legitimate PROV series routes, but all ordinary GET attempts returned AWS WAF challenge shells. They are unavailable route observations, not catalogue evidence.
5. **Unresolved catalogue targets remain unresolved.** VPRS 24 item 71 827A, F12/0316, and FOI-00071607 have no new item-level metadata. The Storey/Story, inquest chronology, F12 regulatory chronology, and agency identity conflicts remain open.
6. **Site separation is preserved.** Nothing acquired or observed in Phase 4 merges Kew/East Kew Newhaven Private Hospital with St Paul's/Newhaven, Phillip Island.

## Relevance and acquisition boundary

The v7 preflight is recorded in `04_ACQUISITION_LEDGER/phase4_v7_preflight_20261203.json` (17 gates; 8 accepted routes fetched), and each capture is linked to its accepted gate in `phase4_capture_ledger_20261203.json`. Two Coroners name variants were rejected by v7 and not fetched. Only narrow, accepted public routes were attempted. No WAF challenge was solved, no physical/restricted file was requested, and no mass discovery or document-byte acquisition was performed.

## Documentary priorities

- Resolve the complete-text/court-registry route for `[1995] 1 VR 129` without treating the summary as final outcome evidence.
- Seek a lawful PROV/Coroners custody or stable item-PID route for the reported VPRS 24 inquest lead.
- Review the unsent metadata-only enquiry drafts in `08_LAWFUL_ENQUIRIES/` before any authorized submission.
- Obtain separate approval before any physical or restricted-record inspection of Newhaven Kew files.
