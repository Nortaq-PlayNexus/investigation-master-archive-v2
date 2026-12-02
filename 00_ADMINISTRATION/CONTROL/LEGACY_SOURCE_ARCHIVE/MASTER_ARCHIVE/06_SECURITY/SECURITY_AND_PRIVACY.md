# Security and Privacy Controls

## Default posture

This archive is private and local-first. The Archive Atlas is static and offline; its perspective relationship map uses browser Canvas APIs over inherited register rows and does not load a remote 3D model or framework. No public GitHub Pages site, public release, external API, telemetry, analytics or remote evidence viewer is enabled.

## Source handling

- Original workspaces under `C:\Users\PlayNexus\investigations` remain untouched.
- Source paths and SHA-256 values are recorded before and after migration.
- Exact duplicates are retained in the preservation copy and mapped rather than deleted.
- External Downloads material is quarantined as candidate material until provenance is reviewed.
- The raw-evidence candidate area includes torrent metadata and an installer artifact; treat these as inert quarantine items. Do not execute, seed, or redistribute them without a separate malware, provenance and licensing review.
- Files not copied during the first pass are listed in `03_REGISTERS/EXCLUSION_REGISTER.csv`.

## Sensitive material

Raw personal information, survivor details, allegations, legal documents, images and other sensitive material must be treated as private even when publicly discoverable. The repository must remain private. Local-only material belongs under the documented local-only policy and must not be added to a public remote, Pages site, release asset or issue comment.

## Credential controls

The repository ignores common credential file patterns and private-key extensions. A local pattern scan found no `.env`, private-key file or obvious GitHub token in the migration workspace. This is not a substitute for a final secret scanner run against the exact Git diff before pushing.

## Remote gate

The GitHub repository may be created only as private. Before the first push, verify repository visibility, inspect the staged file list, run secret scanning, confirm LFS configuration and inspect the remote URL. Do not use force-push.
