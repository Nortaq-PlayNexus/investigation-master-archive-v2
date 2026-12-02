# Phase 21 Forensic Findings Review

Date: 2026-11-17  
Scope: all 28 files listed in `phase21/PHASE21_HASH_MANIFEST.csv`

## Result

Every Phase 21 file was enumerated and reviewed for provenance, evidentiary scope, access limitations, identity or citation conflation, and carry-forward risk. No Phase 21 file was edited. The Phase 21 completion matrix reports 1,229 protected baseline files checked with zero missing and zero changed.

## Source-Capture Findings

| source | forensic finding | Phase 22 disposition |
|---|---|---|
| `SC21-001` publisher record | Official publisher metadata identifies `[1995] 1 VR 129`, but the public response is truncated and its flags say full view/download are unavailable. | `P3/C2`; citation and access limitation only; no reconstructed judgment. |
| `SC21-002` Crossref | DOI, title, volume, pages, publisher and year corroborate the bibliographic identity. | `P3/C2`; independent metadata, not full text. |
| `SC21-003` NLA print catalogue | `N 346.945 VIC` and the 1957-1999 holding provide a lawful library lead. | `P3/L1`; no copy viewed or requested. |
| `SC21-004` NLA Westlaw catalogue | The record describes authorised reports and facsimile access onsite, not delivery of this target. | `P3/L1`; approval-gated access route only. |
| `SC21-005` AustLII registry | The dataset exists as a catalogue/registry description; direct target access returned HTTP 403. | `P3/C2`; access failure is not absence. |
| `SC21-006` Trove | The work and version records are discovery leads behind a dynamic page; no free full text was exposed. | `P3/L1`; no content claim. |
| `SC21-007` PROV court-file lead | `VPRS 18582/C5/178`, `S CI 1994 04660`, and the PID identify a physical Hamilton-Byrne-related court record. | `P3/C2`; strong catalogue lead, no content linkage to the published report. |
| `SC21-008` 10 February index entry | `[1995] 1 VR 1` is *Farrow Mortgage Services v Mendall Properties*, not the Hamilton-Byrne report. | `P3/D3`; resolved false target and permanent anti-conflation control. |
| `SC21-009` Kibby capture | The local 21-page judgment capture supports the caption, dates, proceeding and civil vesting findings. Provenance is user-provided and live official access was previously blocked. | `P1/C2`; primary capture with provenance caveat; no criminal extrapolation. |
| `SC21-010` S011 transcript | Local PDF and extraction preserve official parliamentary testimony. It is not the police file, the 365-page statement, or an archive inventory. | `P3/C2`; testimony and archival lead only. |
| `SC21-011` S009 provenance note | The reported opinion supports the procedural chronology and approximate package composition, but not the package contents, authors, or certified docket. | `S2/L/C2`; reported text only; no identity inference. |

## Control and Register Findings

| file | forensic finding | Phase 22 disposition |
|---|---|---|
| `PHASE21_CITATION_ANALYSIS.csv` | Correctly separates metadata, reported opinion, local capture, referenced exhibit and settlement limitations. | Carry forward citation/status controls. |
| `PHASE21_COMPLETION_MATRIX.csv` | Records completed source capture and QA work while leaving unrecovered documents incomplete. | Use as the authoritative Phase 21 completion record. |
| `PHASE21_CONTRADICTION_REGISTER.csv` | Resolves the Farrow date collision, Operation Forest phrase collision and settlement-versus-allegation issue; leaves affidavit authorship and raid-count questions unresolved. | Carry forward all unresolved entries. |
| `PHASE21_COURT_CASE_REGISTER.csv` | Keeps the Victorian report, Farrow, Kibby, Creese and S009 proceedings distinct. | Do not merge cases by names or subject matter. |
| `PHASE21_CROSS_CASE_MATRIX.csv` | Finds metadata and subject-matter overlap but no direct evidentiary identity between the report, extradition package and transcript. | Use as the baseline for Phase 22 cross-case analysis. |
| `PHASE21_CUSTODIAN_REGISTER.csv` | Identifies publisher, NLA, PROV, SDNY/FRC, Victoria Police and court pathways without submitting requests. | Preserve approval gates and no-contact status. |
| `PHASE21_DOCUMENT_RECOVERY_REGISTER.csv` | Separates metadata-confirmed, reported-component, local-capture, testimony-only and lead-only documents. | Extend priorities without upgrading existence claims. |
| `PHASE21_EXECUTIVE_SUMMARY.md` | Summarises public access limits, local captures and safety controls. | Retain as historical phase summary; do not overwrite with Phase 22 findings. |
| `PHASE21_NEXT_ACTIONS.md` | Lists lawful, approval-gated routes and identifier-first research. | Reconcile with the more detailed Phase 22 priorities. |
| `PHASE21_REQUEST_DRAFTS.md` | Contains drafts only; no request was sent. | Keep unsent and outside any automated action. |
| `PHASE21_RESEARCH_REPORT.md` | Correctly treats the report and PROV item as leads, Kibby as a local capture, S011 as testimony, and S009 as reported text. | Use as the factual baseline for the executive report. |
| `PHASE21_SEARCH_LOG.csv` | Records public GETs, catalogue reviews, local comparisons and HTTP 403/500 failures without absence claims. | Carry forward as historical search evidence. |
| `PHASE21_SOURCE_INTEGRITY_AUDIT.md` | Records local hash and source-integrity controls and the protected baseline result. | Use with the Phase 22 final check. |
| `PHASE21_SOURCE_REGISTER.csv` | Provides source IDs, evidence classes, limitations and uses for 11 captures plus two carried-forward PROV controls. | Use source IDs in every Phase 22 register. |
| `PHASE21_STARTING_STATE.md` | Freezes the Phase 20 baseline and no-external-action boundary. | Superseded only by the additional Phase 22 starting-state record; not edited. |
| `PHASE21_UNRESOLVED_QUESTIONS.md` | Preserves open questions about full judgment, package, statement, archives, Exhibit 10 and PROV content. | Expand into the Phase 22 unresolved-questions report. |
| `PHASE21_HASH_MANIFEST.csv` | Covers 27 non-manifest Phase 21 files and is the integrity reference for the 28-file directory. | Verify unchanged; never rewrite. |

## Forensic Conclusions

1. The strongest local primary captures are the Kibby judgment and official S011 transcript, each with different provenance and scope limits.
2. The complete Victorian Reports judgment remains unavailable. Metadata and a truncated view cannot support reconstructed reasons, orders, or detailed factual findings.
3. The S009 opinion establishes reported procedural use of the approximately 400-page package, not the package's detailed contents or authorship.
4. The S011 testimony is a strong archival lead but not an archive catalogue record. The three exact-phrase PROV results are unrelated forestry records.
5. The prior date conflict is resolved as two different Victorian Reports cases. It must remain a negative relevance finding.
6. Peter Kibby's civil identity and the transcript's testimony create a candidate identity comparison only. They do not prove authorship of the anonymous 1993 solicitor affidavit.
7. The Creese materials establish a settlement approval context and no admission of liability; they do not adjudicate the pleaded abuse or fraud allegations.

## Integrity Boundary

The SHA-256 manifest is an integrity control for local files. It cannot authenticate a user-provided PDF, a reported opinion, a prompt statement, an external URL, a historical archive, or an individual's authorship. Any future upgrade must cite a new source capture and preserve the earlier status.
