# Validation Summary

**Overall:** PASS_WITH_WARNINGS

| Gate | Status | Detail |
| --- | --- | --- |
| MIGRATION_COPIES | PASS | Verified destination hashes for 3979 copied records. |
| SOURCE_ORIGINALS | PASS | All 3984 recorded source paths remain present. |
| STRUCTURE | PASS | All 21 required archive paths exist. |
| REGISTERS | PASS | Required consolidated registers are non-empty. |
| DASHBOARD_OFFLINE | PASS | Dashboard contains no external URL and includes local read-only controls. |
| DASHBOARD_COVERAGE | PASS | Embedded register counts, current Phase 40 data, legacy evidence and local link targets are present. |
| PUBLIC_PUBLISHING | PASS | No local Pages or release configuration found; remote visibility is checked separately. |
| REMOTE_VISIBILITY | PASS | GitHub repository Nortaq-PlayNexus/investigation-master-archive is private and GitHub Pages is disabled. |
| EXCLUSION_TRANSPARENCY | PASS | Five source-only archive containers and 290 first-pass exclusions are recorded. |
| KNOWN_DISCOVERY_LIMITATION | WARN | One locked unrelated Documents database remains unhashed and is recorded in the discovery inventory. |

Copied records rechecked: 3979
Source-only records: 5
Discovery inventory rows: 4274

Remote repository gate checked 2026-11-28: the GitHub repository is private and GitHub Pages is disabled.

A WARN status is an explicit limitation and does not silently pass as a clean result. No source file is deleted or modified by this validation script.
