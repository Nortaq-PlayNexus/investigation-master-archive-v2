# 00_EXECUTIVE_INVESTIGATION_STATUS

**Priority:** P0 / CRITICAL / NUMBER ONE  
**Checkpoint:** `00_CONTROL/checkpoint_006.json`  
**Date:** 2026-12-03  
**Status:** Australian EFTA cluster analyzed and checkpoint-006 validated; prior Hamilton-Byrne materials preserved; DOJ endpoint remains blocked from this runtime

## Command authority / constraints observed

- Preserved existing investigations (Newhaven/Kew/Storey/Phase 4). No deletions/overwrites of protected baselines.
- No emails, FOI, witness contact, public allegations, GitHub commit/push, or access-control bypass.
- All claims treated as investigative testimony to be pursued; no claim silently removed. Evidence classifications used: CONFIRMED / STRONGLY SUPPORTED / REPORTED / UNVERIFIED / CONTRADICTED / NOT ESTABLISHED.

## What was done (this batch)

| Action | Result | Evidence |
|---|---|---|
| Locate supplied PDFs | Found in `C:\Users\PlayNexus\Downloads` | `EFTA00129247.pdf` (1,324,097 bytes), `EFTA00129253 (1).pdf` (1,319,089 bytes) |
| SHA-256 | Calculated | `EFTA00129247.pdf`: `1D640FFD81A401FFAD0A8425D6785C181E2EA1A77C47B9989A894EA7B2349335`; `EFTA00129253_1.pdf`: `37051C2E9C7CF22EC32E33F7FAC21437A4D2DFD99FACD7B8F03B58CB6` |
| Preserve originals | Copied to `01_PRIMARY_SOURCES/`; originals untouched | Manifest in `05_REGISTERS/14_SOURCE_PROVENANCE_AND_SHA256_MANIFEST.csv` |
| Duplicate assessment | **Not byte-identical or render-identical**; page-level visual review confirms the same six-page substantive submission with redaction/footer/scan differences | `05_REGISTERS/15_DUPLICATE_AND_DOCUMENT_RELATIONSHIP_REGISTER.csv`; `EFTA_00253_PAGE_COMPARISON_REPORT.md` |
| Text extraction | pypdf + tesseract OCR extracted; handwriting OCR is garbled/partial | `01_PRIMARY_SOURCES/*.extracted.json`, `04_TRANSCRIPTS/*.ocr.json` |
| DOJ endpoint verification | **BLOCKED** - HTTP 403 from this environment for `https://www.justice.gov/multimedia-search?keys=Hamilton-Byrne&page=0` | `05_REGISTERS/10_DOJ_LIBRARY_COMPLETE_QUERY_REGISTER.csv`, `07_LOGS/execution_log.md` |

## What is not verified

- Any allegation in the EFTA submission. The submission is **Tier 3**: primary source for what the author reported, not proof the reported events occurred.
- The user-reported DOJ hits for Hamilton-Byrne (EFTA00129253.pdf, EFTA00129247.pdf, DataSet 9) could not be independently verified from this runtime due to 403. Recorded as **REPORTED/USER-SUPPLIED**.
- Identity of author, recipients, named individuals, and all named claims remain **UNVERIFIED** pending corroboration. The duplicate comparison does not change this status.

## Critical blockers

1. **DOJ endpoint 403 in this runtime** - cannot paginate/query/download from here. Need raw JSON exports from an allowed session/browser.
2. **Handwritten OCR quality poor** - pages 3/5 especially garbled; manual transcription required before claim extraction can be considered complete.

## Immediate next actions

1. Human/manual transcription of both PDFs into `03_FULL_SUBMISSION_TRANSCRIPTION.md` with `[UNCLEAR]` markers and page/line references.
2. Run DOJ query set from allowed network; save raw JSON per query+page; record stopping condition.
3. Acquire any relevant EFTA PDFs returned; hash, register, dedupe, assess authentication tier.
4. Complete `04_CLAIM_AND_ALLEGATION_REGISTER.csv` with every assertion, including the 24 addendum items.
5. Investigate NXIVM founding chronology and O'Neill/estate leads using lawful public records; do not guess identities.

## Checkpoint 006 addendum — Australian EFTA substantive analysis

- Preserved provenance controls and continued substantive analysis of all eight working PDFs.
- Compared Saffin Bates `EFTA00265258`, `EFTA00262394`, and `EFTA00262317` field by field. The core printed letter is one substantive family; annotations, redactions, recipient visibility and compilation layers differ. Annotation authorship and source sequence remain **NOT ESTABLISHED**.
- Reconstructed the 2020 MADEC/NEIS/investor/research email chains and corrected the chain register: `EFTA00264395` is NEIS page 1; `EFTA00264396` is a separate Angel Investment Network item.
- Appended Australian names to `05_REGISTERS/05_NAMED_INDIVIDUALS_REGISTER.csv` without changing existing IDs. Preserved a pre-006 backup beside the comparison logs.
- Appended the eight working PDFs to `05_REGISTERS/02_EFTA_DOCUMENT_REGISTER.csv`; created organization, institution, chronology, relationship, contradiction, research-gap and source-dependency append registers in the comparison outputs.
- Added legitimate-source search results for exact public mirror copies, the South Australian Hansard GP Plus committee record, SA Health service pages and YNLHN public reports. Direct access limitations remain recorded; no access-control bypass was attempted.
- No Hamilton-Byrne, Newhaven or relevant Kew relationship was established in the reviewed Australian cluster. This is a corpus-limited negative result, not a universal absence finding.



## Checkpoint 006 QC/finalization

- Corrected the NEIS duplicate notation: `EFTA00264395` is page 1 only; `EFTA00264396` is a separate Angel Investment Network item.
- Added the missing first-ten Australian entity rows to the master person register under new IDs `P051–P060`; existing `P001–P010` records were not changed.
- Added the eight Australian working PDFs to the SQLite `documents` table and preserved a pre-QC database copy.
- Published `06_LOGS/page_comparison_metrics.json`, the completeness audit, consolidated report, checkpoint control JSON and validation report.
