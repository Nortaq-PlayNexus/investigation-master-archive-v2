# Operation NXIVM — Central Intelligence Command

This is the additive NXIVM research-intake workstream inside the existing
private `investigation-master-archive-v2` repository. It is **not** a separate
application or repository.

## Existing NXIVM evidence used as the baseline

- Collection registers:
  `../../01_MASTER_INDEX/REGISTERS/COLLECTIONS/NXIVM_EFTA/`
- Canonical originals:
  `../../07_DOCUMENT_ARCHIVE/01_ORIGINALS/NXIVM_EFTA/`
- Existing analysis:
  `../REPORTS/NXIVM_EFTA_ANALYSIS.md`,
  `../UNRESOLVED/NXIVM_EFTA_UNRESOLVED_QUESTIONS.md`
- Existing acquisition and validation records:
  `../../13_ACQUISITION_LOGS/RETRIEVAL_LOGS/NXIVM_EFTA_ACQUISITION.csv` and
  `../../14_AUDITS_VALIDATION/VALIDATION_REPORTS/NXIVM_EFTA_VALIDATION.md`

The existing bounded collection contains 15 hash-verified EFTA PDFs. Its
collection-specific `S`/`D` identifiers and the global archive registers remain
authoritative. This workstream does not broaden the `NXIVM_EFTA` classification
merely because a report contains the word “NXIVM”.

## Intake workflow

1. Save the complete pasted AI response byte-for-byte as a UTF-8 file. Do not
   add commentary, remove citations, or silently correct spelling.
2. Identify the department as `NX-01`, `NX-02`, `NX-03`, or `NX-04`.
3. Run the preservation-first intake tool from the archive root:

   ```powershell
   py -3 00_ADMINISTRATION\TOOLS\nxivm_research_intake.py init
   py -3 00_ADMINISTRATION\TOOLS\nxivm_research_intake.py ingest `
     --department NX-01 `
     --batch-file "C:\path\to\complete-report.md" `
     --download-public
   ```

   Omit `--download-public` when retrieval should be reviewed first. Use
   `--skip-url-check` only when the network is unavailable; the URLs will then
   remain `NOT_CHECKED`.
4. Review the generated ingestion report, URL statuses, hashes, extracted
   candidate metadata, recovery queue, and all four department prompts.
5. Independently verify substantive claims. Only a reviewed, additive
   migration may promote a new source/document into the canonical archive.

The tool creates no person, organisation, relationship, event, claim,
evidence-item, case, or global `S`/`D` ID. Candidate rows receive stable local
keys and remain explicitly unresolved until reviewed.

## Folder contract

| Folder | Purpose |
|---|---|
| `00_CONTROL` | Audit, protocol, scope, and initialization records |
| `01_RAW_RESEARCH_BATCHES` | Complete original AI responses, never replaced by summaries |
| `02_EXTRACTED_METADATA` | Reserved for non-authoritative extraction support |
| `03_VERIFICATION` | Public URL retrieval candidates, hashes, text, and page aids |
| `04_VERIFIED_FINDINGS` | Human-reviewed findings only; no automatic promotion |
| `05_DEPARTMENT_FEEDBACK` | Four department-specific outstanding-question prompts |
| `06_INGESTION_REPORTS` | Concise per-batch ingestion/intelligence reports |
| `07_RECOVERY_QUEUE` | Human-readable recovery notes for unavailable records |
| `09_REGISTERS` | Timestamped CSV/JSON operational snapshots |
| `nxivm_intelligence.sqlite3` | Searchable operational cross-index; canonical registers remain authoritative |

Raw responses, downloaded files, and derived text are kept in separate layers.
Downloaded material is never silently copied over an existing original and is
not canonical merely because a URL returned HTTP 200.

## Safety boundary

Do not bypass authentication, sealed-record restrictions, access controls, or
private repositories. A reachable URL does not establish authenticity. A shared
name, officer, organisation, date, or association does not establish
wrongdoing. Preserve allegations, hypotheses, reported statements,
contradictions, and missing records as such.

Sensitive material and credentials must remain outside ordinary publication
paths. Before any export, perform a privacy review and do not publish private
addresses, phone numbers, dates of birth, or alleged survivor/witness
identities.
