# Git LFS Integrity Note

**Checked:** 2026-11-28  
**Current branch:** `main`  
**Repair tip before this note:** `9f0dfb9`

The 12 Hamilton–Byrne LFS objects that were unavailable from the remote were
repaired from byte-for-byte SHA-256-verified local source copies. A clean clone
fetched those 12 objects from GitHub and matched each file against the local
source copy.

`HB-PR-002_TROVE_Canberra_Times_1993-07-11_article_127238754_attachment.pdf`
had a pre-existing pointer typo in the merged history. The local source and
manifest agree on
`de2f0eeaf7c79743a6e57af119247d96d5ff77fc28e266c073f4668ed19bd6a3`; the
current `main` pointer now uses that value. The older merged commit still
contains the unrecoverable `...e71...` pointer. No exact bytes for that
historical identifier were found, so history was not rewritten and no
force-push was used.

Use the current private `main` branch for operational checkouts. The merged
`sync/hamilton-byrne-20261128` branch remains a historical branch and should
not be treated as the repaired checkout.
