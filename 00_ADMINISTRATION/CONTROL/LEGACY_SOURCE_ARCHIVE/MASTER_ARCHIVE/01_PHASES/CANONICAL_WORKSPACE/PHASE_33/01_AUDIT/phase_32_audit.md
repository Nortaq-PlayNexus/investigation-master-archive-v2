# PHASE 32 AUDIT

## Integrity

- PHASE_32/12_PROVENANCE/sha256_manifest.csv contains 77 file entries.
- All 77 listed hashes match when resolved relative to the PHASE_32 directory.
- The manifest therefore establishes file integrity for its listed files, not semantic or CSV-schema correctness.
- PHASE_32/12_PROVENANCE/working/creese_2022_vsc_153_austlii.html is a zero-byte placeholder. Its matching hash is valid, but it is not a local source capture.

## Validation limitation

PHASE_32/11_DATABASE/validation_report.md reports zero automated issues. A strict field-count pass found five row-shape defects in three files. The existing validation result must therefore be read as a limited automated result, not as proof that every CSV is structurally valid.

## Evidence-boundary findings

- PHASE_32 correctly classifies the Ferny Creek 2012/2014 sales, S ECI 2020 02646, Fafette/Audette, Newhaven, aliases, Operation Forest, overseas assets, and title chains as unresolved or unverified.
- PHASE_32's official judgment routes duplicate existing court evidence; they do not add a new merits finding.
- PHASE_32's property values and dates come from journalism or aggregators and require title instruments before ownership or proceeds conclusions.
- PHASE_32's financial figures are explicitly preliminary and unverified against original ACNC Annual Information Statements.

## Phase 31 audit

PHASE_31/PHASE_31_SHA256_MANIFEST.csv marks its text files as `not_hashed` and its PDF as `not_recomputed`. It is a register of hash status, not a completed integrity manifest. PHASE_31's own validation report appropriately treats media as non-primary title evidence.
