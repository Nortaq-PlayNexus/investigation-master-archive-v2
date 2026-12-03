# BATCH_E sensitivity review

- **Review scope:** all 38 files in the named Assange/Hamilton-Byrne session workspace
- **Review result:** six files withdrawn from tracked publication and retained local-only
- **Source handling:** source files were not modified, moved, renamed, or deleted
- **Report handling:** token/password values are intentionally not reproduced

## Decision

The initial source-path selection was 13 files. A content-level sensitivity check
identified Wayback replay token metadata in five HTML captures and password strings
in one full-text source. Those six originals remain represented by their source hash,
size, inventory ID, and final deferred disposition, but are not retained under the
tracked archive originals layer. Any local review copy is confined to the ignored
`99_QUARANTINE/SENSITIVE_LOCAL_ONLY/` area.

| Inventory ID | Source-relative path | SHA-256 | Bytes | Prior copy status | Prior tracked destination | Prior destination SHA-256 | Final disposition |
|---|---|---|---:|---|---|---|---|
| `WPC-ASSANGE-000024` | `sources/guardian_2010-07-25_profile_wayback.html` | `1aaa0462a956521f03c8ca36d65641b3fc811ec5e991a8555f4823c94abba6ed` | 323137 | `copied-and-hash-verified` | `07_DOCUMENT_ARCHIVE/01_ORIGINALS/WHOLE_PC/ASSANGE_HAMILTON_BYRNE_SESSION/sources/guardian_2010-07-25_profile_wayback.html` | `1aaa0462a956521f03c8ca36d65641b3fc811ec5e991a8555f4823c94abba6ed` | local-only - Wayback replay token metadata |
| `WPC-ASSANGE-000025` | `sources/guardian_2011-01-30_profile_wayback.html` | `54d8358165e78ad08104e014637d2bab79359102a6ef5a33fc299f167d6b05cf` | 456030 | `copied-and-hash-verified` | `07_DOCUMENT_ARCHIVE/01_ORIGINALS/WHOLE_PC/ASSANGE_HAMILTON_BYRNE_SESSION/sources/guardian_2011-01-30_profile_wayback.html` | `54d8358165e78ad08104e014637d2bab79359102a6ef5a33fc299f167d6b05cf` | local-only - Wayback replay token metadata |
| `WPC-ASSANGE-000026` | `sources/guardian_2011-02-05_reveal-everything_wayback.html` | `82c8153bc1a98ea4d385da3a11eb872debebac3ee7ef6b60f65141192e2a4a62` | 404847 | `copied-and-hash-verified` | `07_DOCUMENT_ARCHIVE/01_ORIGINALS/WHOLE_PC/ASSANGE_HAMILTON_BYRNE_SESSION/sources/guardian_2011-02-05_reveal-everything_wayback.html` | `82c8153bc1a98ea4d385da3a11eb872debebac3ee7ef6b60f65141192e2a4a62` | local-only - Wayback replay token metadata |
| `WPC-ASSANGE-000027` | `sources/guardian_2011-07-15_father-interview_wayback.html` | `23b0cdfd61a38c0527af0e13828b63525ee9ef385a7bf937781c72371f0dedaf` | 308623 | `copied-and-hash-verified` | `07_DOCUMENT_ARCHIVE/01_ORIGINALS/WHOLE_PC/ASSANGE_HAMILTON_BYRNE_SESSION/sources/guardian_2011-07-15_father-interview_wayback.html` | `23b0cdfd61a38c0527af0e13828b63525ee9ef385a7bf937781c72371f0dedaf` | local-only - Wayback replay token metadata |
| `WPC-ASSANGE-000028` | `sources/guardian_2012-08-24_who-is-julian-assange_wayback.html` | `91fa4e0f11d7ea4776969b7dd5b0040ce5c31aace401c0e90d71e1b338816e42` | 454668 | `copied-and-hash-verified` | `07_DOCUMENT_ARCHIVE/01_ORIGINALS/WHOLE_PC/ASSANGE_HAMILTON_BYRNE_SESSION/sources/guardian_2012-08-24_who-is-julian-assange_wayback.html` | `91fa4e0f11d7ea4776969b7dd5b0040ce5c31aace401c0e90d71e1b338816e42` | local-only - Wayback replay token metadata |
| `WPC-ASSANGE-000036` | `sources/underground_dreyfus_readingroo.txt` | `6ce88884c5382933e6750171d3ef6d8510e39960a3c811fe1c433081f4a6b58b` | 929305 | `copied-and-hash-verified` | `07_DOCUMENT_ARCHIVE/01_ORIGINALS/WHOLE_PC/ASSANGE_HAMILTON_BYRNE_SESSION/sources/underground_dreyfus_readingroo.txt` | `6ce88884c5382933e6750171d3ef6d8510e39960a3c811fe1c433081f4a6b58b` | local-only - password strings; values not reproduced |

The prior additive copies were withdrawn from the tracked destination before the
final canonical-register rebuild. Their prior destination paths and hashes are retained
in this redacted disposition record and are not treated as published document records.
No entity, claim, relationship, event, evidence-item, or case ID was allocated from
this review.
