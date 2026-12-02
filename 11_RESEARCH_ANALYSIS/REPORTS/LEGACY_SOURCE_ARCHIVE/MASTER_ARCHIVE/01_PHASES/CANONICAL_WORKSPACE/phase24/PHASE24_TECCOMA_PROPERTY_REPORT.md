# Phase 24 Tecoma Property Report

Date: 2026-11-17

## Executive result

The new Jade search is a high-priority property-identification lead, but the local workspace does not contain a complete copy of the seven priority judgments, a title search for Volume 10702 Folio 115, a plan, a transfer instrument or an official fire record. No verified connection has been established between 132 Belgrave-Ferny Creek Road, Tecoma and Anne Hamilton-Byrne's estate, The Family, the will property, the Victoria Grove reference or Kibby's Volume 4668 Folio 495 land.

The evidence currently supports keeping four references separate:

1. The 2005 will's extracted reference to a Belgrave-Ferny Creek Road property and a life tenancy for Di Sutherland.
2. The 2012 Howie letter's extracted reference to property at Victoria Grove, Ferny Creek.
3. The property in *Kibby v Registrar of Titles and Santiniketan Park Association Inc* [1998] VSC 148, identified as Volume 4668 Folio 495.
4. The new prompt-supplied address, 132 Belgrave-Ferny Creek Road, Tecoma, reportedly Volume 10702 Folio 115.

The first three are not proven to be the fourth. The two reported fire dates are also not combined.

## 1. Local inventory result

The local filename search found no copies of the following new proceeding captions or title references:

- *Yarra Ranges Shire Council v Matsoukatidou* [2008] VCAT 1993.
- *Matsoukatidou v Yarra Ranges Shire Council* [2013] VCAT 299.
- *Matsoukatidou v Yarra Ranges Shire Council* [2013] VSC 299.
- *Matsoukatidou v Commonwealth Bank of Australia* [2014] VSCA 229.
- *Matsoukatidou v Yarra Ranges Council* [2017] VSC 61.
- *Blue Cube Developments Pty Ltd v Von Risefer* [2022] FCA 1193.
- *Gehlert v Minister for Immigration and Multicultural Affairs* [2024] FCAFC 12.
- `132 Belgrave-Ferny Creek Road` or `Volume 10702 Folio 115`.

The supplemental search results involving *Vonidis* and *Mainfreight* were also not found locally. They remain possible caption/address collisions until complete judgments are read.

The prompt is recorded as `P24-PROMPT-001`. It is not treated as a recovered judgment or title source.

## 2. Existing local evidence

### 2.1 Anne's will

The S017 extracted archive text records the following at G18 / global page 18:

> A life tenancy of the Belgrave-Ferny Creek Road property to Di Sutherland; after her death the property was to be sold, proceeds invested, interest paid for Anthony Ashcroft's lifetime, and capital eventually given to Life for all Creatures Limited.

The relevant extraction is `sources/extracted_text/PROV_9BF05092_Complete_Archive_Text.txt`, lines 713-717. The scan was not visually inspected in-session. The extraction does not provide a street number, title volume or folio sufficient to identify the property.

This is a `DOCUMENTARY FACT` about what the transcription records, not proof that the property was 132 Belgrave-Ferny Creek Road or either identified folio.

The current identity register records Di Sutherland as `N014`, with the name and will context not visually verified.

### 2.2 2012 Howie correspondence

The S017 extraction records a separate statement at G37 / global page 37:

> Property at Victoria Grove, Ferny Creek. This property is run down and the estimated value is approximately $350,000.

The relevant extraction is lines 1376-1378. This is a `DOCUMENTARY FACT` about the extracted correspondence, subject to visual verification. It does not establish that Victoria Grove is 132 Belgrave-Ferny Creek Road, Volume 10702 Folio 115, Volume 4668 Folio 495 or the will property.

### 2.3 Kibby property

The locally captured *Kibby* judgment identifies the land in its paragraph 1 as:

- Belgrave-Ferny Creek Road, Ferny Creek.
- Certificate of Title Volume 4668 Folio 495.
- Seven joint proprietors in the proceeding.

The extracted judgment text is `sources/extracted_text/S016_VSC148_pdf_extracted.txt`, lines 67-73. Paragraph 7 discusses the 1968 purchase/registration history as reported in a 1996 statutory declaration and identifies several named persons. This is a proceeding-limited `COURT FINDING` or court-recorded fact about Folio 4668/495. It is not evidence that the land was 132 Belgrave-Ferny Creek Road, Tecoma or Volume 10702 Folio 115.

The existing record is `PR001` in `data/phase5_property_records.csv`. It remains separate from `PROPERTY-NEW-05` through `PROPERTY-NEW-07`.

### 2.4 June 2010 fire statement

The same S017 correspondence extraction states:

> Many documents were lost in June 2010 when Helen McCoy's house was destroyed by fire.

The relevant extraction is `sources/extracted_text/PROV_9BF05092_Complete_Archive_Text.txt`, lines 1383-1384. The existing provenance record is `P12-B4-FIRE` and the existing lead is `P12-L005`.

This is a transcription-based `DOCUMENTARY FACT` about a statement in the correspondence, not a verified fire report. It does not establish the address, cause, insurance result, destroyed documents or relationship to the 2012 Tecoma fire.

## 3. New Tecoma lead

The prompt reports that Jade search results identify 132 Belgrave-Ferny Creek Road, Tecoma, Victoria 3160 and, in one result, Volume 10702 Folio 115. It also reports that later proceedings refer to a fire on 26 August 2012 and that a snippet describes the house as burned by arsonists.

At the current evidence level these are `SECONDARY REPORT` and `INVESTIGATIVE LEAD` propositions with `U0` status. They establish only that a search result has been reported to the investigation. They do not establish:

- The registered proprietor at any date.
- The historical title chain or parent title.
- The existence or terms of a trust, company interest, mortgage or caveat.
- The official cause of the fire.
- The identity of any person responsible for the fire.
- A criminal proceeding or criminal finding.
- Any connection to Anne Hamilton-Byrne, The Family, Michael Helmer, D.I. Sutherland or Helen McCoy.

## 4. Title separation and reconstruction plan

### Volume 10702 Folio 115

No local title, plan, transfer, mortgage, caveat or proprietor record was found. The title is retained as `PROPERTY-NEW-06` and `P24-TITLE-001`, status `U0`.

Required ownership table fields are recorded in `PHASE24_TITLE_HISTORY_REGISTER.csv`: proprietor, acquisition date, transfer date, instrument number, mortgage/caveat, company or trust involvement, subdivision/title change and source locator.

### Volume 4668 Folio 495

The local *Kibby* judgment is a source for the proceeding's description of the Ferny Creek land and its title reference. It is not a substitute for a historical title search. The existing evidence includes a 1996 caveat and a 1996 vesting application, but the complete pre-2008 instrument chain has not been recovered locally.

### Relationship test

The two titles must remain separate until original records answer:

1. Whether Folio 10702/115 was created from, or replaced, Folio 4668/495.
2. Whether a subdivision, consolidation, renumbering or transfer connects them.
3. Whether their legal descriptions, plans and addresses overlap.
4. Whether either title matches the exact legal description in Anne's 2005 will.
5. Whether any owner, trustee, company or mortgagee is common to both chains.

Different folio numbers and the shared phrase `Belgrave-Ferny Creek Road` are not enough to make the connection.

## 5. Fire investigation boundary

The current fire record contains two separate propositions:

| Event | Current source | Classification | Current status |
| --- | --- | --- | --- |
| Helen McCoy's house destroyed in June 2010 | S017 G37 transcription | `DOCUMENTARY FACT` about a statement | `X`; not visually verified |
| 132 Belgrave-Ferny Creek Road fire on 26 August 2012 | Prompt-supplied Jade snippets | `SECONDARY REPORT` | `U0`; no local judgment |

The later snippet's use of the term `arsonists` must be extracted from the complete judgment with its attribution. It could be a party allegation, witness evidence, a quotation, a submission or a judicial finding. Until that is known, arson is not an established fact.

The resolution sequence is:

1. Read the complete judgments and record the exact paragraph and attribution for every fire statement.
2. Identify whether the judgment cites a fire authority, police, insurer, witness, affidavit or prior proceeding.
3. Determine the address and owner/occupier for each fire reference.
4. Compare dates only after the source addresses are established.
5. Do not infer a common event, common cause or common person from the dates alone.

## 6. Required judgment retrieval

The seven proceedings specified by the user are listed as high priority in `PHASE24_JUDGMENT_RETRIEVAL_PRIORITY.csv`. The three additional search results are recorded as supplemental because their captions may be unrelated or may be address/name collisions.

For each complete judgment, the extraction queue requires:

- Parties and procedural posture.
- Property address and exact title particulars.
- Registered proprietors, owners, occupiers and secured creditors.
- Transfers, mortgages, caveats, subdivision and planning history.
- Fire date, source, cause evidence and any criminal-proceeding reference.
- Any mention of Anne Hamilton-Byrne, The Family, Life for All Creatures, Michael Helmer, D.I. Sutherland or Helen McCoy.
- Separate labels for judicial findings, documentary facts, witness evidence, allegations, submissions and procedural facts.

No automated external retrieval was performed in this phase. The queue records lawful approved public retrieval as the next action.

## 7. Priority next actions

1. Retrieve and read the seven priority judgments, beginning with the Matsoukatidou sequence and the two later fire-reference judgments.
2. Obtain historical title searches, plans and instruments for Volume 10702 Folio 115, including the parent title and records before 2008.
3. Obtain the equivalent historical chain for Volume 4668 Folio 495 and compare the two chains without merging them.
4. Visually verify S017 G18 and G37, especially the exact will property description, Di Sutherland's name and the Victoria Grove/fire passages.
5. Identify D.I. Sutherland and the precise interest granted under the will from the original testamentary documents, not name similarity.
6. Locate official fire, police, insurance and criminal records only through lawful approved public pathways and only after the address is confirmed.
7. Update the investigation only if an exact title, instrument, address or judicial locator establishes a connection. If the chains remain distinct, record the property as unrelated and stop expanding this lead.

## Current conclusion

The accurate current conclusion is unresolved distinctness, not connection and not disconnection. The Tecoma property is a legitimate high-priority retrieval lead because its address resembles the will and Ferny Creek references, but no local evidence presently proves that it is any property in Anne's estate or the property litigated in *Kibby*.
