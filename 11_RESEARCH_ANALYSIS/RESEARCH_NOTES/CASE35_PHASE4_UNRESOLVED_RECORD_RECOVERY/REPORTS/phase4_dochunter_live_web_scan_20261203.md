# Phase 4 DocHunter live web-source scan — 2026-12-03

## Scope and method

DocHunter was run against its live default connector set and its configured
`australia` site group (68 federal/state domains). The searches were metadata
and search-snippet only:

- no `--offline` mode;
- no connector restriction for the default pass;
- `--verify 0`;
- no document/PDF download, source sweep, WAF handling, or access-control
  bypass.

The `australia` group is a site-targeting list, not a direct PROV connector.
DocHunter did not directly acquire a PROV catalogue page. Its PROV-specific
returns came from the Arquivo.pt historical index.

## Queries and result counts

### Default live connector fan-out

| Query | Returned |
|---|---:|
| `"VPRS 24/71/827A"` | 0 |
| `"Kevin Joseph Storey"` | 2 |
| `"Kevin Storey"` | 100 returned, result cap reached |
| `"Kevin Story"` | 100 returned, result cap reached |
| `"Newhaven Private Hospital"` | 8 |

### Australian site-group pass

| Query | Returned |
|---|---:|
| `"Kevin Joseph Storey"` | 2 |
| `"Newhaven Private Hospital"` | 8 |
| `"VPRS 24"` | 25 |
| `"VPRS 24" "827A"` | 0 |

These are search observations, not proof of absence. Several individual
connectors were empty, blocked, rate-limited, or errored during the fan-out,
including Google, DuckDuckGo, Brave, Mojeek, Yahoo, Library of Congress,
NBER, IndianKanoon, Wikisource, Wikimedia Commons, OpenAIRE and CORE.

## Target-relevant returns

### 1. Exact-name secondary-source lead — priority for lawful review

DocHunter's exact `"Kevin Joseph Storey"` search returned:

- **Return to the badlands: 12 chilling true crime cases of crooks, cults and
  crackpots**, Liam Houlihan, Victory Books, Carlton, Victoria, 2012:
  [Internet Archive record](https://archive.org/details/returntobadlands0000houl)
- indexed snippet: “Kevin Joseph Storey was a gentle, quiet man in his
  forties who ...”
- DocHunter class: Internet Archive full-text search hit, medium confidence.

The Internet Archive metadata describes the work as Australian crime,
identifies the 2012 publication and states that the item is access-restricted.
Only the public catalogue/search snippet was observed. The book was not
downloaded, and the snippet does not by itself establish Newhaven, East Kew,
the date of death, the inquest, or the identity link. It is a secondary-source
lead, not primary evidence.

The other exact-name result was a UK Companies House officer born July 1964,
with a UK address and 2014–2019 company appointment. It is a name collision and
is excluded from the Newhaven target.

### 2. Newhaven contextual source

The strongest Newhaven return was Megan Kristine Lomax's open-access PhD thesis:

- [Beyond the aetiology debate: the “great LSD scandal” at Newhaven Private
  Hospital & the social foundations of mental health legislation in Victoria,
  Australia](https://hdl.handle.net/11343/208997)
- Minerva Access, University of Melbourne, 2017.

Its public abstract supplies historical and legislative context for Newhaven
Private Hospital, including the therapeutic-LSD controversy and the Victorian
regulatory setting. The abstract does not mention Kevin Joseph Storey or
identify the VPRS 24 target item. It remains contextual research, not Storey
inquest evidence.

Other Newhaven hits were secondary discussions, an archived newspaper result,
or general references to the hospital. None supplied the Storey inquest
identifier or a stable PROV PID.

### 3. VPRS 24 catalogue-context returns

The Australian-group `"VPRS 24"` search returned secondary works citing
Victorian inquest files and two Arquivo.pt-indexed PROV pages:

- [PROV Family history](https://arquivo.pt/noFrame/replay/20220428115644/https://prov.vic.gov.au/explore-collection/explore-topic/family-history)
  — describes VPRS 24 as inquest deposition files for deaths 1840–1985.
- [PROV Everything Changes](https://arquivo.pt/noFrame/replay/20241111011432/https://prov.vic.gov.au/explore-collection/provenance-journal/provenance-2010/everything-changes)
  — shows a public citation using series/unit/file notation.

These pages are series/notation context only. No result named Storey/Story,
Newhaven, 1975, or `827A`; the exact `"VPRS 24" "827A"` search returned zero.
The displayed unit/file conventions do not resolve the reported `71/827A`
reference.

## Disposition

The live DocHunter scan produced one priority secondary-source lead (the
Australian crime book) and one useful Newhaven contextual source (the
University of Melbourne thesis). It did **not** resolve:

- the reported `VPRS 24/71/827A` item;
- an item PID or stable PROV permalink;
- the Storey inquest number, custody, viewing location, or finding; or
- a direct link between the book snippet and the Newhaven inquest.

No target disposition is changed. Kew/East Kew Newhaven remains separate from
St Pauls/Newhaven, Phillip Island. The existing PROV WAF observations remain
unavailable acquisition attempts, and no restricted-record, mass-acquisition,
or bypass route was used.

