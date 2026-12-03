# BATCH_K_WHOLE_PC_ROYAL_COMMISSION_CASE35 sensitivity and disposition review

- **Review scope:** 1,051 PDF rows in `COMBINED_ARCHIVE_MANIFEST_20261123_220420.csv` and the accompanying download/audit metadata
- **Source handling:** the Downloads source was read and hashed only; no source file was modified, moved, renamed, or deleted
- **Archive result:** 1,050 URL-backed public-document PDFs selected for additive copy; one `UNMANIFESTED` PDF without an official URL was deferred
- **Report handling:** source contents, personal information, and sensitive testimony are not reproduced here

## Decision

The selected files are public-document captures listed in the supplied combined
manifest, with URLs on the Child Abuse Royal Commission official site and local
bytes matching the manifest's SHA-256 and size values. They are preserved as
source originals only; no document title, person, claim, legal effect, or
evidence classification is inferred from a filename.

Public Royal Commission material may contain sensitive personal information,
survivor testimony, identifying details, or redaction context. This batch was
not page-reviewed for privacy or substantive content; it remains subject to
careful handling in the private archive and must not be treated as an
unreviewed public export.

`VPOL.3037.004.0077_R.pdf` is retained in the source inventory and provenance
records but is deferred because the combined manifest labels it `UNMANIFESTED`
and provides no official URL. It was not retained at the canonical destination.

| Disposition | Files | Bytes | Handling |
|---|---:|---:|---|
| URL-backed manifest PDFs | 1,050 | 1,541,931,500 | copied after source/destination SHA-256 verification |
| Unmanifested/no-URL PDF | 1 | 25,709,426 | deferred; source path and hash retained, no destination copy |
| **Total** | **1,051** | **1,567,640,926** | **manifest byte/hash checks passed for every row** |

## Privacy and provenance gate

- No private workspace material, software, dependency tree, cache, or generated research report was selected.
- The official URLs and verbatim acquisition manifests are retained in the batch provenance directory; the one URL-less row is explicitly not treated as official-source-backed.
- Eighteen exact-hash duplicate groups within the selected batch remain separate provenance records; no source or destination was collapsed.
- Any later promotion of the deferred PDF requires a fresh provenance review and an official acquisition route.
- No substantive entity, organisation, location, relationship, event, claim, evidence-item, or case IDs were allocated from this batch.
