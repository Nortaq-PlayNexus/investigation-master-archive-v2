# Source Quality and Verification Report

**Generated:** 2026-11-15

## Source hierarchy applied
1. Court judgments/orders and official legal documents (highest where primary). 2. Government/parliamentary records. 3. Contemporary reporting. 4. Survivor testimony/memoirs. 5. Academic research. 6. Later secondary reporting.

## Source register snapshot
| ID | Type | Status | Key notes |
|---|---|---|---|
| S001 | news_article | verified_text | First-person account as reported. See sources/S001_bbc_2019.md. |
| S002 | academic_article | partial_text_extracted_from_search_excerpts | PDF downloaded but local text extraction unavailable; abstract/intro/key claims captured from web search excerpts of PDF |
| S003 | news_article | verified_text | Vic Supreme Court statement of claim reported; defence not filed at time. See sources/S003_abc_2004.md. |
| S004 | archive_website | verified_access_partial | Specific The Family holdings not yet indexed. |
| S005 | parliamentary_inquiry | verified_structure_partial | Transcript: https://www.parliament.vic.gov.au/4a4602/contentassets/68de10c40b454f14b7ed14544af65524/2025_10_20_final-tra |
| S006 | press_kit | partial_text_extracted_from_search_excerpts_secondary | PDF downloaded but local text extraction unavailable; timeline/participant excerpts captured from web search results. Se |
| S007 | collection | to_collect | Index individually. |
| S008 | reference_compilation | secondary_leads | Citation-chase only. See sources/S008_wikipedia.md. |
| S009 | court_opinion | verified_text_captured_secondary_host | Opinion text captured from vLex mirror (secondary host) with key excerpts/points saved. See sources/S009_extradition_199 |
| S010 | news_article | verified_text_secondary_host | Interview/testimony reported in media; hosted on secondary site (reprint). |
| S011 | parliamentary_transcript | partial_text_extracted_from_search_excerpts | Parliamentary evidence (testimony). Key excerpts captured from web search of transcript text; full PDF not locally text- |
| S012 | news_broadcast | verified_access_partial | Journalism/secondary reporting (tier-3 per S014). Useful for leads. |
| S013 | news_article_archive | secondary_reproduction | Reproduction on blog; original articles to locate for verification. |
| S014 | research_compilation | primary_court_documents_retrieved_and_extracted_partial_secondary_context | Full PDFs saved in sources/originals (VSC_2022_153_Creese_v_Life_For_All_Creatures.pdf, Creese_Notice_of_Proposed_Settle |
| S015 | article | secondary_leads | Secondary historical narrative with some citations; treat claims as leads/allegations unless corroborated. |
| S016 | court_judgment | verified_primary_judgment_text_captured | Full judgment text provided by user from AustLII and saved as source note; RTF copy stored. Relevant to Santiniketan/pro |

## Significant claims and corroboration
- See `data/master_claim_source_crossref.csv` and `data/allegation_corroboration_matrix.csv`. CL014/CL015 supported by retrieved primary court texts/notices; many criminal-outcome claims remain reported-unverified (PDR-dependent).

## Repetition vs independent corroboration
- Multiple secondary accounts repeat reported outcomes (e.g. $5,000 fines, welfare-fraud figures); treated as corroborative reporting but **not** a substitute for primary AU court records.

## OCR/extraction notes
- PDF text extracted via pypdf for S002/S006/S011/S014 (see `sources/extracted_text/`); visual/render verification not performed. RTF/user-supplied captures used for S016/153 context as recorded.