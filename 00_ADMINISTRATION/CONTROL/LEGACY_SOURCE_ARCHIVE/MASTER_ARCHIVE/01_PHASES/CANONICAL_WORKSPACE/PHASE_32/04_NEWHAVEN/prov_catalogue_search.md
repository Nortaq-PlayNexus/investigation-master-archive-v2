# Newhaven PROV Catalogue Search

Date of search: 2026-11-17

## Status

This is a read-only catalogue/API search record. The results are official PROV catalogue metadata (`E2`), not recovered files (`E1`). No access request or order was submitted.

## Method

The official API endpoint is `https://api.prov.vic.gov.au/search/query`.

Exact identifier searches used the field-qualified form:

```text
identifier.PROV_ACM.id:"VPRS 7591/P0005/5344"
```

An unscoped query containing a VPRS identifier returned approximately 10 million unrelated records. Identifier-scoped queries returned one exact catalogue record where noted below.

## Exact Catalogue Leads

| Identifier | PROV PID | Catalogue title or description | Dates | Access and format | Relevance and limitation |
|---|---|---|---|---|---|
| `VPRS 7591/P0005/5344` | `30E83072-F615-11E9-AE98-F3ABE4733B62` | `859/072 Marion Joan Vilimek: Will; Grant of probate`; residence Kew; occupation Gentlewoman | Death `1979-02-18`; grant `1979-06-28` | Open; access restriction No; physical; North Melbourne | Exact official name/date lead. It does not prove that this person owned Newhaven or resolve the reported 1969 account. |
| `VPRS 28/P0009/3615` | `769851B3-F29A-11E9-AE98-35E97D9904B9` | `859/072 Marion Joan Vilimek: Grant of probate` | Death `1979-02-18`; grant `1979-06-28` | Open; access restriction No; physical; North Melbourne | Duplicate probate-series catalogue lead for the same file number; underlying file not acquired. |
| `VPRS 267/P0002/194845` | `A5E38430-F35D-11E9-AE98-9F498F017C74` | `1955/1981 Salvatore Adamo v Robert Kiel and Newhaven Private Hospital Proprietary Limited: Civil Case File` | `1955` | Open; access restriction No; physical; North Melbourne | Confirms an official catalogue entry naming the corporate entity. It does not establish address, ownership, or the allegations in the case. |
| `VPRS 18582/P0001/2644` | `F0E4C867-FA7A-11E9-AE98-77CF7169627B` | `S CI 1990 12951`; `PENWILL JRB MEEHAN MJ AS TRUSTEES OF VILIMEK FAMILY TRUST` | `1990-1991` | Open; access restriction No; physical document; North Melbourne | Trust/court lead. It does not identify the trust instrument or connect the trust to Newhaven without the document. |
| `VPRS 17369/P0001/8037` | `193E5D28-F9F2-11E9-AE98-2347FF12866A` | `WORKS & SERVICES NEWHAVEN : PRIVATE : HOSPITALS : BUILDINGS : PLANS : APPROVALS :` | Circa `1985-1987` | Access restriction Yes; physical; North Melbourne | Direct Newhaven Health Department file lead for buildings, plans, and approvals. |
| `VPRS 17369/P0001/2990` | `6E0B4451-F9F0-11E9-AE98-8756CFF6F4BB` | `LEGISLATION NEWHAVEN : PRIVATE : HOSPITALS : REGISTRATIONS : CERTIFICATES : PROPRIETORS : TRANSFERS :` | Circa `1985-1995` | Access restriction Yes; physical; North Melbourne | Direct Newhaven registration/proprietor/transfer lead. |
| `VPRS 17369/P0001/6616` | `A19CE86B-F9F1-11E9-AE98-97E7C8035C3C` | `PRIVATE HOSPITALS NEWHAVEN : STAFFING : NURSES : DIRECTORS : MANAGERS : APPLICATIONS : APPROVALS :` | Circa `1986` | Access restriction Yes; physical; North Melbourne | Direct Newhaven staffing/director/manager lead. |
| `VPRS 17369/P0001/6676` | `A9FAEF07-F9F1-11E9-AE98-D99E355575AB` | `PRIVATE HOSPITALS ESTABLISHMENTS : ROYAL : COMMISSIONS : INVESTIGATIONS : ACTIVITIES : NEWHAVEN : HOSPITALS :` | Circa `1995` | Access restriction Yes; physical; North Melbourne | Direct Newhaven investigation/activities lead; the catalogue date is later than the series date range and needs record-level verification. |

The parent series `VPRS 17369`, `Central Correspondence Files, RMS System`, is dated `1986-1992` and describes Health Department Victoria RMS file controls. The item dates and restriction flags above are copied from the individual catalogue responses, not inferred from the series description.

## Coronial Holdings

The exact identifier search for `VPRS 24/P0010` returned:

- Title: `Consignment 24/P0010`
- Series: `VPRS 24`, `Inquest Deposition Files`
- Date: `1992`
- Status: `Closed`
- Quantity: `565`
- Control symbols: `920001` through `920563`
- Format/location: physical, North Melbourne
- PROV PID: `9B50B86E-F1AF-11E9-AE98-ADB9AC84FA6B`

This is a consignment-level result, not an identified item for the reported death or inquest. Searches for Newhaven, Kew, Normanby, hospital, deep sleep, and related terms within the 1992 consignment did not identify a target item. `series_id:24 AND start_dt:[1992 TO 1992]` also returned no item-level target. A text search for `1992` returned older records whose control symbols or titles contain the year and is not evidence of a 1992 inquest.

The only exact Newhaven matches in `series_id:24 AND text:"Newhaven"` were older records:

- `VPRS 24/P0000/46994`, `1947/29 Owen Francis Roberts: Inquest`, hearing location Newhaven.
- `VPRS 24/P0000/21686`, `1933/1325 Arthur Farley: Inquest`, hearing location Newhaven.
- `VPRS 24/P0000/8844`, `1926/770 Ernest Alfred Smith: Inquest`, hearing location Newhaven.

They do not identify the reported 1975 death or a 1992 inquest. `series_id:24 AND text:"Vilimek"` returned zero records. Exact item forms `VPRS 24/P0010/920001` and `VPRS 24/P0010/920563` returned zero; `control_symbol_values:920001` also returned zero. Free-text `920001` returned unrelated records from other series. The PROV `/records` page for the consignment exposed only a JavaScript loading shell and no item identifiers.

PROV describes `VPRS 11901` as the coronial investigation database/index (`1988-3000`) and `VPRS 10010` as Body Cards (`1959-2007`). Searches for `Newhaven` and `Vilimek` in those series, and searches in `VPRS 5524` and `VPRS 7658`, returned no target result. A zero-result catalogue search is not proof that a record does not exist.

## Public Coronial Access Check

The Coroners Court of Victoria states that non-public coronial documents may be requested using Form 45, including briefs, witness statements, inquest transcripts, and non-public findings. The investigating coroner must be satisfied that the applicant has sufficient interest, and the coroner may impose release conditions. No request was submitted.

- Request page: `https://www.coronerscourt.vic.gov.au/forms-resources/request-coronial-documents`
- Form 45: `https://www.coronerscourt.vic.gov.au/sites/default/files/2022-11/Form%2045.pdf`
- Findings search for `Newhaven`: `https://www.coronerscourt.vic.gov.au/inquests-findings/findings?combine=Newhaven` - no results found.

## Interpretation

- The 1979 probate metadata is a strong documentary lead, but it does not establish that Marion Joan Vilimek was the reported 1969 Newhaven owner or that the two accounts refer to the same person.
- The civil, trust, and Health Department entries identify specific lawful primary-record targets but do not prove their contents.
- The closed 1992 consignment narrows the coronial search to control symbols `920001-920563`, but no target item has been identified.
- The exact address `86 Normanby Road` and the name `Goldthorns` remain secondary leads. Public property/heritage searches produced no reliable primary confirmation.
