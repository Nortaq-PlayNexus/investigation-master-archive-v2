# Lake Eildon Investigation Master Archive

This private repository is the preservation and navigation layer for the Lake Eildon / The Family / Anne Hamilton-Byrne investigation. It consolidates the current working tree, historical snapshots, selected external source candidates and inherited semantic registers without altering the original source workspaces.

## Current status

- Canonical source: `C:\Users\PlayNexus\investigations\lake-eildon-the-family`.
- Canonical decision: `MASTER_ARCHIVE/11_ARCHIVE_MIGRATION/CANONICAL_WORKSPACE_DECISION.md`.
- Discovery inventory: 4,274 candidate file rows; 4,273 SHA-256 hashes succeeded.
- Migration manifest: 3,984 source records; 3,979 copied and hash-verified; five large archive containers retained at source and recorded as source-only.
- 19 November 2026 reconciliation: `MASTER_ARCHIVE/03_REGISTERS/RESEARCH_RECOVERY_MANIFEST.csv` and the additive reports under `MASTER_ARCHIVE/04_REPORTS/` preserve the Newhaven and cross-archive recovery boundary without copying or rewriting original sources.
- Phase register covers Phase 1 through Phase 40 plus the canonical `PHASE_16A` branch. Missing phase-number rows are marked for targeted review, not treated as proof of absence.
- Phase 41 substantive research is intentionally paused until archive validation and privacy controls are complete.

## Layout

- `MASTER_ARCHIVE/01_PHASES/` — canonical workspace copy and named historical snapshots.
- `MASTER_ARCHIVE/02_RAW_EVIDENCE/` — selected external files quarantined for provenance review.
- `MASTER_ARCHIVE/03_REGISTERS/` — phase, source, evidence, entity, claim, relationship, duplicate and exclusion registers.
- `MASTER_ARCHIVE/04_REPORTS/` — executive summary, phase summaries, gaps and research handoff.
- `MASTER_ARCHIVE/05_DASHBOARD/` — offline read-only Archive Atlas HTML navigator, local 3D relationship map and Windows launchers.
- `MASTER_ARCHIVE/06_SECURITY/` — privacy, local-only and publication controls.
- `MASTER_ARCHIVE/07_VALIDATION/` — hash and structural validation outputs.
- `MASTER_ARCHIVE/08_TOOLS/` — reserved tooling area.
- `MASTER_ARCHIVE/09_ARCHIVE_MIGRATION/` — reserved migration packaging area.
- `MASTER_ARCHIVE/10_CONFIG/` — archive configuration and scope metadata.
- `MASTER_ARCHIVE/11_ARCHIVE_MIGRATION/` — discovery, migration and provenance logs.
- `tools/archive_audit/` — repeatable PowerShell discovery, migration, register, dashboard and validation scripts.

## Open locally

Run `MASTER_ARCHIVE/05_DASHBOARD/Open-Lake-Eildon-Archive.bat`. The Archive Atlas is static, makes no network requests and is not a substitute for the registers or source files.

The GitHub-visible dashboard source is [`MASTER_ARCHIVE/05_DASHBOARD/index.html`](MASTER_ARCHIVE/05_DASHBOARD/index.html). GitHub does not execute repository HTML as an application; use the local launcher for the interactive view. The preserved Phase 4 visual intelligence workbench remains available under `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/`.

## Preservation rules

- Original source workspaces remain in place and are not modified by this repository.
- Exact duplicates are recorded by SHA-256; they are not deletion candidates.
- Derived summaries do not upgrade allegations into findings.
- Sensitive or uncertain files remain marked for local-only handling and are not published.
- Large archive containers excluded from the repository are recorded with their original paths, sizes and hashes.

## Phase 1 inventory

The 3 December 2026 read-only inventory is preserved under
`MASTER_ARCHIVE/11_ARCHIVE_MIGRATION/PHASE1_INVENTORY/`, with the structure
report under `MASTER_ARCHIVE/04_REPORTS/MASTER_ARCHIVE_STRUCTURE_REPORT.md`.
It covers the Royal Commission repository, Downloads, the named investigation
workspaces, and direct files/top-level scope under `C:\Users\PlayNexus`; it does
not recursively absorb unrelated home-directory projects.

The inventory contains metadata only and records **366,328 files** totalling
**275,899,159,006 bytes**, with no scan errors at capture time. The exact-path
CSV and JSON artifacts are private Git LFS files because they contain
sensitive local path and filename metadata. No source files were copied,
moved, renamed, deleted, or rewritten during Phase 1.
