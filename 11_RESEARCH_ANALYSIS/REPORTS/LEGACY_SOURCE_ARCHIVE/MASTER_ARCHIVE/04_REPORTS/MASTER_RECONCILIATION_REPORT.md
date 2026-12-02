# Master Reconciliation Report

Date: 19 November 2026
Scope: additive reconciliation of the private master archive with the Newhaven, Lake Eildon/The Family, personnel, property, financial, F12/0316 and cross-archive workspaces.

## Decision

The master archive remains the preservation and navigation layer for the Lake Eildon investigation. Newhaven and the other external workspaces remain at their original paths. This pass adds a recovery manifest and bounded reconciliation reports; it does not copy, rewrite, delete or silently rename original evidence.

The existing source registers remain authoritative for the material already migrated into `MASTER_ARCHIVE`. Newhaven identifiers (`NH-SRC-*`, `NH-EVD-*`, `NH-CLM-*`, `NH-ENT-*`) and Agent 04/Master Integration identifiers are preserved as external namespaces. They are cross-referenced, not merged into `SRC-*`, `EVID-*` or inherited `CL-*` identifiers.

## Inventory baseline

The dated dossier inventory generated at `2026-11-19T01:48:50Z` records:

| Workspace | Files | Bytes | Treatment |
|---|---:|---:|---|
| `NEWHAVEN_MISSING_ARCHIVE` | 142 | 27,238,398 | Source-only; original path preserved |
| `investigation-master-archive` | 6,760 | 4,429,675,368 | Existing archive and generated dossier material |
| `investigations\lake-eildon-the-family` | 1,832 | 466,103,229 | Canonical source with an existing archive copy |
| **Dated inventory total** | **8,734** | 4,923,016,995 | 4,912 coverage rows; 18 ZIP containers |

`MASTER_ARCHIVE/03_REGISTERS/RESEARCH_RECOVERY_MANIFEST.csv` extends this baseline with the 26 files in `CROSS_ARCHIVE_INVESTIGATION_2026-11-19_NH_LE`. It records source paths, sizes, modification times, hash state, namespace and integration disposition. Most cross-archive named deliverables are five-byte placeholders; only `WORKSPACE_INVENTORY.csv` and `S017_term_scan.txt` are substantive in the inspected set.

The generated research audit contains 4,080 source rows, 4,029 evidence rows, 120 claim rows, 74 gap/contradiction rows and 38 chronology rows. These are audit indexes and do not constitute independent corroboration.

## Reconciled findings

### Newhaven chronology

Contemporary publications support Newhaven Private Hospital references in Kew/East Kew by 20 December 1952. This establishes a publication-level operation and locality finding. It does not establish opening date, registration, proprietor, exact street address, first admission or closure.

The 1958 Sands & McDougall entry is a source-reported lead. The directory page has not been read. Later municipal, local-history and thesis accounts remain source-attributed and chronologically conflicted.

### Goldthorns and Normanby Road

The strongest candidate site is the Goldthorns chain at 86 Normanby Road, based on the City of Kew study and related material. A separate Boroondara thematic history reports 85 Normanby Road. The records do not justify normalising 85 to 86. The 15 June 1953 Trove item `279821701` remains a page-level verification lead, not a resolved address record.

The 1890 versus 1892 construction dates, Wondong versus Wodonga naming, 1940 versus late-1950s sale timing and 1992 use/closure accounts remain competing assertions. Underlying plans, rate books, title records, directory pages and cited Rogers pages remain outstanding.

### Crossley

The recovered 1951 article is *Queensland Times*, 26 July 1951, "MISSING MAN SEEN AT WOODEND", issue 20343, page 2, Trove `118227978`. The 1954 Newhaven reporting cluster concerns a separate later event with conflicting February dates. DVA RAAF record `441717` is strongly concordant with the 1954 subject. The 1951 subject is probably different, but no identity resolution is promoted. The 1954 page images and primary identity records remain outstanding.

### Personnel and relationships

The integration preserves distinct reports about R. Kiel/Robert Kiel, Marion/Joan/Joy/Marion Joan Vilimek, Henry/Harry Bethune, Dr Christie, Whitaker, Hamilton-Byrne and other practitioners. CPE-010, concerning Whitaker membership or conversion, remains source-reported testimony and is not verified. Repeated narrative treatment is not independent corroboration.

Newhaven/Hamilton-Byrne relationships remain classified as reported association, testimony or allegation unless supported by a primary record. The Family control language in the 1987 newspaper reproduction is not treated as a legal ownership or clinical finding.

### Financial and property evidence

The existing Phase 40 overlay remains bounded. The TCC `AUD 1,456,797` 2025-26 sale cash-flow disclosure and LFAC disclosures are separate entity and transaction tracks. Neither establishes the original approximately `$1.4 million` reference, title, purchaser, settlement destination, bank allocation or a bridge between TCC and LFAC.

### Archival and regulatory leads

PROV identifiers `VPRS 17369/P0001/2990`, `6616`, `8037`, `6676` and `VPRS 267/P0002/194845` remain catalogue-level leads. No contents were inspected. The F12/0316 material is a 1,009-page scanned PDF with no embedded text; pages 1-10 are based on supplied OCR only. The 1967 statutory-rule chronology remains bounded by the thesis facsimile, Gazette publication and secondary legal commentary.

The Watts, Clark & Munday material is Mayday Hills context. It must not be used as Newhaven corroboration. Phillip Island/St Paul's "Newhaven" material is also kept separate from the Kew institution.

## Integration controls

- Original source paths remain recorded in the recovery manifest.
- Placeholder and empty outputs are recorded as incomplete recovery, not as negative evidence.
- Identical transcript copies are dependency/repetition nodes, not independent sources.
- Gazette geographical-name false positives remain excluded from Newhaven hospital corroboration.
- Claims retain their source class: verified metadata, direct publication, testimony, media report, inference, unresolved contradiction or access boundary.
- No contacts were made, no restricted records were accessed and no access controls were bypassed.

## Remaining reconciliation work

The cross-archive ID crosswalk is partial, not complete. The next pass must resolve only verified mappings for remaining Newhaven personnel/property terms and Lake Eildon overlaps. It must not regenerate or delete the placeholder reports without preserving their current status.
