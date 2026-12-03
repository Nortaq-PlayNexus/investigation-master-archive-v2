# BATCH_I_WHOLE_PC_PUBLIC_POLICY sensitivity and disposition review

- **Review scope:** one bounded Phase 1 Downloads path, `DL-PREP-002`
- **Source handling:** the source file was read and hashed only before migration; no source file was modified, moved, renamed, or deleted
- **Publication result:** one public-policy PDF selected for additive source-only copy
- **Report handling:** source contents and contact values are not reproduced here
- **Acquisition record:** `13_ACQUISITION_LOGS/RETRIEVAL_LOGS/BATCH_I_WHOLE_PC_PUBLIC_POLICY_ACQUISITION.csv`

## Decision

The selected file is a 10-page public Australian Parliament Easy English
Senate inquiry document. The preserved local download has a matching SHA-256
record and a Windows Zone.Identifier containing the official static Parliament
URL. The PDF has no Microsoft Information Protection label keys, encryption,
attachments, or JavaScript. Text extraction found one public contact-email
pattern on the `aph.gov.au` domain and one public URL on the
`humanrights.gov.au` domain; no private contact value is reproduced in this
review. No phone, street-address, or date-of-birth pattern was detected.

The document discusses violence, abuse, neglect, and disability in a public
policy context. That topic sensitivity is recorded, but it is not a reason to
alter or redact the source bytes. The file is copied unchanged to the tracked
source-or-evidence originals layer after destination hash verification.

| Disposition | Files | Bytes | Handling |
|---|---:|---:|---|
| Reviewed public-policy source selected for copy | 1 | 832,317 | copy after source/destination SHA-256 verification |
| Deferred within this bounded path | 0 | 0 | none |
| **Total** | **1** | **832,317** | **SHA-256 recorded before copy** |

## Provenance and privacy gate

- Source URL: recorded exactly in the acquisition CSV from the preserved local download's `Zone.Identifier` metadata.
- Source hash and size: match the prepared map before copy.
- Exact-hash duplicate review: no canonical match; no source or destination was collapsed.
- The source path is in the preserved Phase 1 Downloads scope; newer Downloads entries remain outside scope and were not touched.
- No person, organisation, location, relationship, event, claim, evidence-item, or case IDs were allocated from this review.
