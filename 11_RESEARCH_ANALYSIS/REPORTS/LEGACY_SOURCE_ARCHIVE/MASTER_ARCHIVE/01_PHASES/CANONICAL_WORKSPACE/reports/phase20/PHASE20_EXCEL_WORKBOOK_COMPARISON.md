# Phase 20 Excel Workbook Comparison

## Scope

- Inputs: 27 workbooks supplied from `C:\Users\PlayNexus\Downloads`.
- The Downloads folder was read only. No workbook was modified, moved, renamed, or deleted.
- Workbook inventory and SHA-256 values: `data/phase20/PHASE20_EXCEL_WORKBOOK_INVENTORY.csv`.
- Normalized record comparison: `data/phase20/PHASE20_EXCEL_RECORD_COMPARISON.csv`.
- Parsing method: read the XLSX ZIP/XML package, resolve shared strings, read sheet rows, and normalize the final path component of each State Library permalink as a record key.

## Results

- 26 workbooks are one-record exports with one `Sheet0` sheet.
- `Export_All_18979267550007636.xlsx` contains 9 data rows on `Sheet1`.
- Total data rows: 35.
- Exact permalink-key groups: 16.
- All 27 workbook hashes are distinct. Distinct file hashes do not mean distinct catalogue records.
- The worksheet dimension is reported as `A1` in all files despite populated rows; row counts were obtained from the worksheet XML.

## Exact Repeats

- Seven Alma catalogue records are repeated across two or three one-record exports: the Johnston and Jones book, `The blue records`, Sarah Hamilton-Byrne's memoir, the 2016 Johnston and Jones ebook record, `The Seeker and the Master`, `The blue book`, and `The bearcat`.
- Eight CDI provider records each appear once in an individual workbook and once in `Export_All`: three Cusack 2020 article provider records, one Gale derivative item, three `Dark Enlightenment` provider records, and one Johnston and Jones ProQuest ebook record.
- `Export_All` adds one record not present in the individual workbooks: the Askewsholts provider record for `The family`.

## Same-Work Clusters

- Cusack 2020: RG20-008, RG20-009, RG20-010, and RG20-011 refer to the same article or derivative indexing item. The DOI `10.1525/nr.2020.24.1.31` links the direct article records. RG20-010 is a derivative item and is not independent corroboration.
- `Dark Enlightenment`: RG20-012, RG20-013, and RG20-015 appear to be provider records for the same 2019 article or issue, based on matching title, author, ISSN, and page range.
- Johnston and Jones: RG20-001, RG20-004, RG20-014, and RG20-016 are related publication or edition records for `The Family`, but they have different identifiers and must not be collapsed into one exact catalogue record.

## Project Relevance

- Sarah Hamilton-Byrne's 1995 memoir is a duplicate bibliographic lead already represented by the Phase 17 survivor-literature registers. The workbook does not provide the book text.
- Johnston and Jones records reinforce the existing LIT-004/LIT-012 bibliographic lead but do not provide the book.
- Cusack 2020 reinforces the existing academic lead A01 and supplies multiple provider identifiers for citation chasing. It is still secondary metadata; the full article was not acquired through these workbooks.
- `The blue records`, `The blue book`, and `The Seeker and the Master` are new catalogue leads only. No contents were acquired or verified.
- `The bearcat` is catalogued as fiction or biographical fiction and is not evidence.
- The `Dark Enlightenment` records concern documentary criticism or media coverage. They are not Operation Forest records and not primary court or police evidence.

## Evidence Classification

- These files are bibliographic catalogue exports, not recovered books, articles, judgments, affidavits, police files, or exhibits.
- Repeated metadata is useful for record identification and lawful library research, but it does not upgrade any Phase 20 evidence level.
- No external request, account, fee, or contact was used to perform this comparison.
