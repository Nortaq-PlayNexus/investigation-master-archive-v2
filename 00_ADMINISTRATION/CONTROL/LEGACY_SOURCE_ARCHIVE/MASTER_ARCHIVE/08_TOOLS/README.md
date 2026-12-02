# Archive Tools

Repeatable PowerShell scripts are copied here from the repository-level `tools/archive_audit` directory. They operate on the local archive and preserve source files; they do not delete or modify the original investigation workspaces.

## Dashboard Atlas

`build_dashboard.ps1` rebuilds `05_DASHBOARD/index.html` from the consolidated registers. The generated page includes:

- all 3,984 migration/source records with provenance, hash, status and local-copy links;
- an explicit UNASSIGNED source view and filename/path-derived legacy source-token candidates;
- entity, claim, allegation, relationship and timeline registers;
- the inherited legacy evidence register and current Phase 40 / Phase 41 CSV registers;
- exact duplicate and exclusion queues;
- phase coverage, validation gate details and direct migration/discovery/register links;
- direct phase-summary and journalist-package navigation;
- a dependency-free Canvas perspective map of the registered entity relationships;
- internal archive links only, with no CDN, API, telemetry or public publishing dependency.

Open `05_DASHBOARD/Open-Lake-Eildon-Archive.bat` for the local read-only view. Keep the repository private and do not enable GitHub Pages.
