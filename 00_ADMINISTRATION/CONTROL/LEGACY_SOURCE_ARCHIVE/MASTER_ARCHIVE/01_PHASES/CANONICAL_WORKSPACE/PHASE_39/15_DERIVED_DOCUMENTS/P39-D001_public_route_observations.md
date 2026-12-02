# PHASE 39 PUBLIC ROUTE OBSERVATIONS

Retrieval date for the Phase 39 public route checks: 2026-11-18.

## LASSI

- `https://lassi.land.vic.gov.au/api/core/search/lot/by_plan?plan=TP827991` returned HTTP 200 and two results: Lot 1 PFI `172985973` and Lot 2 PFI `1620587`.
- `https://lassi.land.vic.gov.au/api/core/search/address/property?road_name=BELGRAVE-FERNY%20CREEK&road_type=ROAD&road_number=35&locality=FERNY%20CREEK` returned HTTP 200 and PFI `209660358` with an EPSG:7899 geometry. The raw responses are `P39-R001` and `P39-R002`.

## ABR and ACNC

The public ABR routes rechecked the current identifiers and entity forms:

- Tibet Cultural Centre Limited: ABN `40 133 541 330`; ACN `133 541 330`; active ABN from 2 October 2008; Australian public company; ACNC charity registration from 3 December 2012.
- Life For All Creatures Ltd: ABN `16 096 549 003`; ACN `096 549 003`; active ABN from 18 April 2001; Australian public company; ACNC charity registration from 3 December 2012.

The ACNC current endpoints identify no other names for either charity in the returned public records. Tibet's current public endpoint lists the 2025 financial report as received on 6 August 2026 and the 2026 filing as pending or not yet submitted. This does not create a title or entity-continuity bridge.

No personal contact fields or responsible-person details were copied into Phase 39.

## LANDATA and Land.Vic

The LANDATA property-search page exposes Address, Volume/Folio and Lot on Plan search modes followed by product selection and payment. No reliable price or title result was exposed. The title products remain approval-dependent.

The Land.Vic public site exposes general land-registration, title-information, plans-of-subdivision and fee guidance. It does not expose the requested title history without the relevant product route.

## CAV

The Consumer Affairs Victoria incorporated-association route is publicly accessible and exposes name or registration-number search fields. A public POST attempt using `Santiniketan Park Association Inc` returned HTTP 200 but did not expose a verified association result; the response remained a form or validation state. This is not evidence that the association does not exist.

## SPEAR

The current SPEAR home and public-user guidance are accessible. The guidance says the public search lists current applications and status. The endpoint `https://www.spear.land.vic.gov.au/spear/publicSearch/Search.do` returned only a minimal SPEAR response without a parcel-specific record. The guessed legacy path `/spear/pages/public/publicSearch.jsp` returned HTTP 404. SPEAR therefore did not provide a title history or verified TP827991 instrument in this phase.

## Outcome

No free public route located a certified title, transfer instrument, purchaser, registered proprietor or consideration. The absence reflects route and product limits only.
