# EFTA_00253_PAGE_COMPARISON_REPORT

**Checkpoint:** `checkpoint_005`  
**Date:** 2026-12-03  
**Scope:** `EFTA00129247.pdf` versus `EFTA00129253_1.pdf`  
**Classification:** **SUBSTANTIVE DUPLICATE CONFIRMED PAGE-LEVEL**

## Conclusion

The six pages of `EFTA00129253_1.pdf` correspond page-by-page to the six pages of `EFTA00129247.pdf`: one envelope followed by the same five-page handwritten letter. Human visual review found the same handwriting, page sequence, layout, postal marks, and substantive unredacted wording. No new substantive sentence, person, event, or claim was observed in the second file.

The files are **not byte-identical** and their rendered pages are not all pixel-identical. The differences are attributable to different EFTA footer identifiers, scan/render variation, and different placement or extent of black redactions. The second file is therefore treated as a repeated/substantive duplicate of the same submission - not as a second witness or independent corroborating source. The comparison does **not** authenticate the allegations and does not imply DOJ endorsement.

## Source integrity and page mapping

| File | Local path | SHA-256 | Bytes | Pages | Page geometry |
|---|---|---|---:|---:|---|
| `EFTA00129247.pdf` | `01_PRIMARY_SOURCES/EFTA00129247.pdf` | `1D640FFD81A401FFAD0A8425D6785C181E2EA1A77C47B9989A894EA7B2349335` | 1,324,097 | 6 | 612 x 810 pt; rotation 0 |
| `EFTA00129253_1.pdf` | `01_PRIMARY_SOURCES/EFTA00129253_1.pdf` | `37051C2E9C7CF22EC32E33F7AC21437A4D2DFD99FACD7B5A8715B8F03B58CB6` | 1,319,089 | 6 | 612 x 810 pt; rotation 0 |

The source PDFs have blank/absent author, creator, producer, and date metadata in the preserved local copies. The source PDFs were not modified.

| Letter/envelope content | First file page / EFTA footer | Second file page / EFTA footer |
|---|---|---|
| Envelope | 1 / `EFTA00129247` | 1 / `EFTA00129253` |
| Letter p1 | 2 / `EFTA00129248` | 2 / `EFTA00129254` |
| Letter p2 | 3 / `EFTA00129249` | 3 / `EFTA00129255` |
| Letter p3 | 4 / `EFTA00129250` | 4 / `EFTA00129256` |
| Letter p4 | 5 / `EFTA00129251` | 5 / `EFTA00129257` |
| Letter p5 | 6 / `EFTA00129252` | 6 / `EFTA00129258` |

## Page-by-page findings

| Page pair | Visual finding | Difference classification | Claim handling |
|---|---|---|---|
| 1 / 1 | Same envelope, orientation, fold/edge, blue handwriting, certified-mail label, red `X-RAYED` mark, postal markings, and overall layout. | Redaction geometry and visible coverage differ; the first file leaves `Wooster, OH 44691` visible while the corresponding area in the second file is covered. The scan/crop/background also differs. | Envelope/provenance remains C025 only. No new claim. |
| 2 / 2 | Same handwriting and substantive text from the WPTV/Tim Malloy heading through the end of the page. | Raw render difference is confined to the footer EFTA ID plus negligible rasterization noise. | Same C001-C003 and C026 references; no duplicate claims. |
| 3 / 3 | Same handwriting and substantive text, including the `Nexium`, `Keith Ranee`, and O'Neill passages. | Raw render difference is confined to the footer EFTA ID plus negligible rasterization noise. | Same C004-C008; source spellings remain unchanged and are not normalized into facts. |
| 4 / 4 | Same handwriting and substantive text, including the Assange passage and the redacted sentence ending. | Footer ID and a shifted/resized black redaction block at the bottom differ; no unredacted wording difference observed. | Same C009-C014 and C027; no new claim or corroboration. |
| 5 / 5 | Same handwriting and substantive text, including the Wooster dentist, Palm Beach, Daytona Beach, and Pennsylvania passages. | Footer ID and the size/position of the black redaction near the opening line differ; concealed text is not reconstructed. | Same C015-C020; the Pennsylvania passage remains author speculation, not evidence of abduction, trafficking, or death. |
| 6 / 6 | Same handwriting and substantive text, including the forwarding/request language and sports/music note. | Footer ID and signature/personal-details redaction differ. The second file covers a larger continuous area; no hidden text is inferred. | Same C021-C024 and the page-6 portion of C025; no duplicate claims. |

## Programmatic diagnostics

The preserved machine-readable metrics are in `04_TRANSCRIPTS/checkpoint_005/EFTA00129253_PAGE_COMPARISON_METRICS_C005.json`. Existing rendered-page hashes and the initial pixel comparison remain in `04_TRANSCRIPTS/checkpoint_002/forensic_comparison.json`.

The following are diagnostics, not authenticity scores:

| Page pair | Affine ECC | Correlation outside detected redactions/edges/footer | Interpretation |
|---|---:|---:|---|
| 1 / 1 | 0.877369 | 0.972388 | Same envelope/layout with different redaction coverage and scan variation |
| 2 / 2 | 0.999195 | 0.9999997 | Same page image apart from footer/rasterization |
| 3 / 3 | 0.999440 | 0.9999994 | Same page image apart from footer/rasterization |
| 4 / 4 | 0.942185 | 0.998311 | Same writing; redaction placement and footer differ |
| 5 / 5 | 0.956837 | 0.999992 | Same writing; redaction placement and footer differ |
| 6 / 6 | 0.884659 | 0.999701 | Same writing; larger signature/personal-details redaction differs |

The black-component boxes used only for the diagnostic comparison are not evidence of the concealed wording. Their exact pixel coordinates are preserved in the metrics JSON.

## Transcription disposition

A second six-page verbatim transcription was not created because the page-level comparison formally establishes identity of the visible substantive text to the user-provided verified transcription of `EFTA00129247`. The companion note `04_TRANSCRIPTS/checkpoint_005/EFTA00129253_1_TRANSCRIPTION_AND_IDENTITY_NOTE_C005.md` records the mapping, page differences, and limitations. It does not create new claim IDs.

All C001-C028 remain claims about what one author reported. They remain unverified unless independent evidence is later obtained. The duplicate relationship must not be counted as corroboration.

## Limitations and safeguards

- Different redaction composites do not permit reconstruction of redacted names, addresses, signature details, or other personal information.
- The comparison is not handwriting-authorship analysis and does not identify the author or recipients.
- The result does not establish that any alleged event occurred, that any named person was involved in wrongdoing, or that DOJ adopted the submission's assertions.
- Original PDFs and their recorded hashes remain preserved and untouched.
