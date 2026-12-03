# NXIVM/EFTA page-level comparison

## Method

The controlled comparison covers the five records in the EFTA01660880 API-related image group: EFTA00129111, EFTA01681961, EFTA01660880, EFTA00155104, and EFTA01660885. Each PDF page was rendered locally to grayscale at a common 256 x 340 pixel size. The comparison records Pearson pixel correlation, Canny-edge intersection-over-union, an 8 x 8 DCT perceptual-hash distance, and normalized OCR 5-gram/token overlap. Bates/page mapping remains in the page register; raw page images and text remain restricted. These are screening metrics, not authentication.

## Result

- EFTA00155104, EFTA01660880, and EFTA01660885 show multiple high-overlap pages and remain a **SAME_UNDERLYING_LETTER_PACKAGE_CANDIDATE**. Their repeated material is one non-independent source stream, not three corroborating witnesses.
- EFTA00129111 and EFTA01681961 are retained because the API identified them as related image records. The page-level comparison did **not** establish common content between either record and the mailed-letter package, or between the two external records. Their API relation is therefore not upgraded to a content-duplicate finding.
- No page comparison allocates a relationship, claim, event, evidence-item, or case ID.

The structured summary is `01_MASTER_INDEX/REGISTERS/COLLECTIONS/NXIVM_EFTA/NXIVM_EFTA_PAGE_COMPARISON.csv`; the top five page-pair metrics for each record pair are in `12_EVIDENCE_CROSS_REFERENCES/DOCUMENT_LINKS/NXIVM_EFTA_PAGE_COMPARISON_DETAIL.csv`.
