# QUARANTINE_RECONCILIATION_20261207 validation report

- Generated UTC: `2026-12-07T12:52:51+00:00`
- Source root: `D:\INVESTIGATION_MASTER\99_UNSORTED_AND_QUARANTINE\DOWNLOADS_INTAKE_REVIEW\COMPLETION_REVIEW_INTAKE`
- Local SQLite state (not committed): `D:\INVESTIGATION_MASTER\14_ARCHIVE_HISTORY_AND_AUDITS\QUARANTINE_RECONCILIATION_20261207_WORK\state.sqlite3`
- Repository checkout: `D:\INVESTIGATION_MASTER\14_ARCHIVE_HISTORY_AND_AUDITS\investigation-master-archive-v2`
- Intake files discovered: **5,750**
- Intake bytes: **40,155,810,860**
- Successfully hashed bytes: **40,155,810,860**
- Successfully extracted/metadata-reviewed rows: **5,042**
- Official-document index rows: **5,191**
- Hash-verified migrated rows: **225**
- Destination hash mismatches: **0**
- Hash failures or unprocessed files: **0**
- Unclassified rows: **0**

## Disposition counts

| Disposition | Count |
|---|---:|
| `ALREADY_REPRESENTED_EXACT_HASH` | 432 |
| `COPIED_HASH_VERIFIED_PUBLIC_CANDIDATE` | 15 |
| `EXCLUDED_SECURITY_OR_SOFTWARE` | 2,226 |
| `EXCLUDED_UNRELATED_CONTAINER` | 170 |
| `EXCLUDED_UNRELATED_CONTAINER_COPIED_HASH_VERIFIED` | 35 |
| `RESTRICTED_LOCAL_ONLY` | 2,076 |
| `REVIEW_REQUIRED_CONTAINER` | 1 |
| `REVIEW_REQUIRED_CONTAINER_COPIED_HASH_VERIFIED` | 1 |
| `REVIEW_REQUIRED_MEDIA` | 6 |
| `REVIEW_REQUIRED_RESEARCH` | 66 |
| `REVIEW_REQUIRED_RESEARCH_COPIED_HASH_VERIFIED` | 54 |
| `UNRESOLVED_LOCAL_REVIEW` | 544 |
| `UNRESOLVED_LOCAL_REVIEW_COPIED_HASH_VERIFIED` | 91 |
| `UNRESOLVED_OFFICIAL_CANDIDATE` | 4 |
| `UNRESOLVED_OFFICIAL_CANDIDATE_COPIED_HASH_VERIFIED` | 29 |

## Detected formats

| Format | Count |
|---|---:|
| `Extension-labelled C source/binary` | 1,601 |
| `Extension-labelled JS source/binary` | 1,503 |
| `PDF` | 728 |
| `ZIP container` | 276 |
| `Extension-labelled PY source/binary` | 246 |
| `UNKNOWN` | 192 |
| `Extension-labelled MD or unknown document` | 150 |
| `Extension-labelled TS source/binary` | 145 |
| `Extension-labelled TXT or unknown document` | 109 |
| `PNG image` | 105 |
| `Extension-labelled TSX source/binary` | 102 |
| `Extension-labelled EML or unknown document` | 66 |
| `Extension-labelled JSON or unknown document` | 62 |
| `Extension-labelled PAK or unknown container` | 57 |
| `Extension-labelled RSC source/binary` | 50 |
| `Extension-labelled MAP source/binary` | 46 |
| `Extension-labelled PDF or unknown document` | 40 |
| `Extension-labelled GO source/binary` | 35 |
| `Extension-labelled MJS source/binary` | 34 |
| `JPEG image` | 31 |
| `Extension-labelled CSS source/binary` | 19 |
| `Extension-labelled ASM source/binary` | 15 |
| `Extension-labelled PYC source/binary` | 14 |
| `Extension-labelled CJS source/binary` | 13 |
| `Extension-labelled PS1 source/binary` | 10 |
| `Extension-labelled CAB or unknown container` | 10 |
| `RAR container` | 9 |
| `SQLite database` | 8 |
| `Extension-labelled RS source/binary` | 8 |
| `HTML document` | 7 |
| `7Z container` | 7 |
| `WEBP image` | 7 |
| `Extension-labelled SH source/binary` | 6 |
| `Extension-labelled CSV or unknown document` | 6 |
| `Windows executable or PE container` | 6 |
| `Extension-labelled CMD source/binary` | 5 |
| `Extension-labelled H source/binary` | 4 |
| `Extension-labelled BAT source/binary` | 4 |
| `XML document` | 3 |
| `WAV audio` | 2 |
| `GIF image` | 2 |
| `Extension-labelled CPP source/binary` | 2 |
| `Extension-labelled ISO or unknown container` | 1 |
| `TIFF image` | 1 |
| `Extension-labelled RTF or unknown document` | 1 |
| `GZIP container` | 1 |
| `Extension-labelled JSX source/binary` | 1 |

## Validation gates

| Check | Result |
|---|---|
| `every_discovered_file_has_a_disposition` | **PASS** |
| `all_non_symlink_files_hashed_or_error_recorded` | **PASS** |
| `copied_rows_have_destination_hashes` | **PASS** |
| `no_destination_hash_mismatches` | **PASS** |
| `restricted_rows_redacted_in_reports` | **PASS** |
| `source_root_was_read_only` | **PASS** |
| `canonical_register_updates_append_only` | **PASS** |
| `substantive_entity_claim_case_gates_remained_closed` | **PASS** |

The source directory was not moved, renamed, overwritten, deleted, or used as an extraction destination. Restricted, executable, and private material was not copied. Container and unresolved rows are explicitly labeled; any retained hash-verified captures remain provisional source material pending review. No entity, claim, relationship, event, evidence-item, or case IDs were allocated.

Archive containers were listed with bounded metadata. Unknown scripts, binaries, macros, and embedded commands were not executed. OCR was attempted for text-empty PDFs and small image candidates when the installed toolchain permitted it; deferred or failed OCR remains explicit in the classification register.
