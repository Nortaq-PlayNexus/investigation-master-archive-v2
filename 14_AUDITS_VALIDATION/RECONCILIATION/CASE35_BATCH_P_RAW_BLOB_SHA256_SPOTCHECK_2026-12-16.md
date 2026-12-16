# Case Study 35 Batch P — raw Git blob SHA-256 spot-check

**Audit date:** 16 December 2026  
**Branch:** `upgrade/integrated-archive-2026-12-16`  
**Scope:** four sample files from four different Batch P destination collections.

## Result

<badge color="warning">FAIL — recorded SHA-256 not reproduced</badge>

The Batch P manifests are internally consistent: for each of the 7,094 rows, the recorded source and destination Git blob IDs are equal, and the recorded source and destination SHA-256 fields are equal. That establishes consistency between the two manifest columns and the relocation mapping.

It does **not** establish that the recorded SHA-256 equals the bytes currently stored in Git.

Four representative files were fetched as base64 so the hash was calculated from the raw stored Git blob bytes, rather than a text-rendered response. All four differed from the recorded SHA-256:

| Collection | File | Recorded SHA-256 | SHA-256 of current raw Git blob |
|---|---|---|---|
| EFTA research | `EFTA00129247.pdf.extracted.json` | `e5f30d3b69b972e073e10839efe66bea7c7a4f0b3cdf2c80495032d1a9e597e7` | `5c637da5fd3c8e26b119c9c7c96c3e2cacaecdc387f27762ca19c246209f7899` |
| Forensic sidecar | `001cda82705d2f69dedd4913f2f985bdf6acd5bfda1a9edc56c8f054bf78562c.v001.json` | `15e86ea0f1ac07abb0a12ebe53d14e5cc2290e9144d91b8d675616318afe7676` | `5dac0f721002446013c2a091086e17c8afa7dc84e8dddf16fe9e58c02276422b` |
| OCR derivative | `06e9f746339b8f30b5a948dc10f6ab69b18874a6775681270800c432e5a31399.ocr.txt` | `a0af71907134c0f6cae8a7821678531f1984bbd6c3e4f50a2ad448453177b530` | `670bbab13a325b03ca94757d6779051d7e79831c93e00fc229d1dcda67efe4ce` |
| Validation report | `consolidated_readiness_20261202.json` | `c716e0d5ccf6a7f3b7ea4167350e0d74326471a83f7de1ef573b99a89434f397` | `345cd5d39fba0fc1bcfe817a27f1bfe351a79764df397515410757b392e143a9` |

The raw blob byte counts equal the sizes recorded in the corresponding Batch P rows. The discrepancy is therefore not explained by the GitHub text-rendering layer alone.

## What this means

- The five Batch P manifests still show matching source/destination Git blob IDs. The source and destination entries therefore point to the same Git object in each recorded relocation.
- The SHA-256 fields in the manifests match each other, but the four sampled values do not match the actual current raw Git blob bytes.
- The cause is not established. Possible explanations include an inaccurate source hash, a prior transformation/version mismatch, or an error in the earlier manifest-generation process. Do not choose among these explanations without the original source bytes.
- The 7,094 records must not be described as independently content-hash-verified until the full set is rehashed and compared with the original D-drive source files or another trusted byte-identical source.

## Required remediation

1. Preserve the current Git blobs and all existing manifests; do not overwrite them.
2. Rehash the full set of 7,094 current Git blobs from raw bytes and append a separate actual-blob SHA-256 register.
3. Compare those hashes with the original D-drive source files, where available.
4. If a mismatch remains, retain both versions and record a version/conflict disposition. Never reconstruct content from a guessed line-ending conversion.
5. Update the archive's hash-validation status only after the comparison is complete.

## Preservation configuration

The repository `.gitattributes` now disables Git text/EOL conversion for acquired and derived archive paths, preventing future line-ending normalization in these layers. This is a forward-looking control; it does not retroactively repair or prove the bytes of existing blobs.
