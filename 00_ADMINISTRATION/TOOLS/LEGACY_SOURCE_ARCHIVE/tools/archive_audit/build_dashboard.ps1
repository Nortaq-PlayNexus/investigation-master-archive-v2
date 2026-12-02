[CmdletBinding()]
param(
    [string]$TargetRoot = 'C:\Users\PlayNexus\investigation-master-archive\MASTER_ARCHIVE',
    [string]$TemplatePath = ''
)

$ErrorActionPreference = 'Stop'
$dashboardRoot = Join-Path $TargetRoot '05_DASHBOARD'
$registerRoot = Join-Path $TargetRoot '03_REGISTERS'
$validationRoot = Join-Path $TargetRoot '07_VALIDATION'
New-Item -ItemType Directory -Path $dashboardRoot -Force | Out-Null

if ([string]::IsNullOrWhiteSpace($TemplatePath)) {
    $TemplatePath = Join-Path $PSScriptRoot 'dashboard_template.html'
}
if (-not (Test-Path -LiteralPath $TemplatePath)) {
    throw "Dashboard template not found: $TemplatePath"
}

function Import-CsvRequired {
    param([string]$Path)
    if (-not (Test-Path -LiteralPath $Path)) { throw "Required register not found: $Path" }
    return @(Import-Csv -LiteralPath $Path)
}

function Import-CsvOptional {
    param([string]$Path)
    if (-not (Test-Path -LiteralPath $Path)) { return @() }
    return @(Import-Csv -LiteralPath $Path)
}

$sourceRows = Import-CsvRequired (Join-Path $registerRoot 'SOURCE_REGISTER.csv')
$phaseRows = Import-CsvRequired (Join-Path $registerRoot 'PHASE_MASTER_REGISTER.csv')
$evidenceRows = Import-CsvRequired (Join-Path $registerRoot 'EVIDENCE_REGISTER.csv')
$duplicateRows = Import-CsvRequired (Join-Path $registerRoot 'DUPLICATE_CONFLICT_REGISTER.csv')
$exclusionRows = Import-CsvRequired (Join-Path $registerRoot 'EXCLUSION_REGISTER.csv')
$entityRows = Import-CsvOptional (Join-Path $registerRoot 'ENTITY_REGISTER.csv')
$allegationRows = Import-CsvOptional (Join-Path $registerRoot 'ALLEGATION_REGISTER.csv')
$relationshipRows = Import-CsvOptional (Join-Path $registerRoot 'RELATIONSHIP_REGISTER.csv')
$claimRows = Import-CsvOptional (Join-Path $registerRoot 'CLAIM_SOURCE_CROSSREF.csv')
$legacyEvidenceRows = Import-CsvOptional (Join-Path $registerRoot 'LEGACY_EVIDENCE_REGISTER.csv')
$legacyRegisterMapRows = Import-CsvOptional (Join-Path $registerRoot 'LEGACY_REGISTER_MAP.csv')
$inventoryRows = Import-CsvRequired (Join-Path $TargetRoot '11_ARCHIVE_MIGRATION\discovery_inventory.csv')
$validationRows = Import-CsvOptional (Join-Path $validationRoot 'VALIDATION_RESULTS.csv')
$recoveryRows = Import-CsvOptional (Join-Path $registerRoot 'RESEARCH_RECOVERY_MANIFEST.csv')
$recoveryWorkspaces = @($recoveryRows | Group-Object workspace).Count
$recoveryPlaceholders = @($recoveryRows | Where-Object { $_.integration_status -eq 'placeholder-5-byte' }).Count
$recoveryPendingHashes = @($recoveryRows | Where-Object { $_.hash_state -eq 'pending-inventory-hash' }).Count

$phase40Root = Join-Path $TargetRoot '01_PHASES\CANONICAL_WORKSPACE\PHASE_40'
$phase40Specs = @(
    [pscustomobject]@{ id = 'phase40-preservation-audit'; label = 'Preservation audit'; relativePath = '00_PROJECT_AUDIT\phase40_preservation_audit.csv' },
    [pscustomobject]@{ id = 'phase40-master-source-register'; label = 'Master source register'; relativePath = '01_SOURCE_REGISTER\phase40_master_source_register.csv' },
    [pscustomobject]@{ id = 'phase40-tcc-fund-controls'; label = 'TCC fund controls'; relativePath = '02_TCC_2021_FUNDS\phase40_tcc_fund_controls.csv' },
    [pscustomobject]@{ id = 'phase40-lfac-statement-register'; label = 'LFAC statement register'; relativePath = '03_LFAC_2020_2024\phase40_lfac_statement_register.csv' },
    [pscustomobject]@{ id = 'phase40-spa-history-register'; label = 'SPA history register'; relativePath = '04_SPA_1968_2020\phase40_spa_history_register.csv' },
    [pscustomobject]@{ id = 'phase40-parcel-register'; label = 'Parcel register'; relativePath = '05_PROPERTY_PARCELS\phase40_parcel_register.csv' },
    [pscustomobject]@{ id = 'phase40-entity-identity-register'; label = 'Entity identity register'; relativePath = '06_ENTITY_IDENTITY\phase40_entity_identity_register.csv' },
    [pscustomobject]@{ id = 'phase40-governance-register'; label = 'Governance register'; relativePath = '07_GOVERNANCE_AUDIT\phase40_governance_register.csv' },
    [pscustomobject]@{ id = 'phase40-account-line-register'; label = 'Account line register'; relativePath = '08_ACCOUNTS_RECONSTRUCTION\phase40_account_line_register.csv' },
    [pscustomobject]@{ id = 'phase40-reconciliation-tests'; label = 'Reconciliation tests'; relativePath = '08_ACCOUNTS_RECONSTRUCTION\phase40_reconciliation_tests.csv' },
    [pscustomobject]@{ id = 'phase40-free-evidence-register'; label = 'Free evidence register'; relativePath = '09_FREE_EVIDENCE\phase40_free_evidence_register.csv' },
    [pscustomobject]@{ id = 'phase40-claim-register'; label = 'Phase 40 claim register'; relativePath = '11_FINDINGS\phase40_claim_register.csv' },
    [pscustomobject]@{ id = 'phase41-priority-queue'; label = 'Phase 41 priority queue'; relativePath = '12_NEXT_PHASE\phase41_priority_queue.csv' }
)
$phase40Data = foreach ($spec in $phase40Specs) {
    $path = Join-Path $phase40Root $spec.relativePath
    $rows = if (Test-Path -LiteralPath $path) { @(Import-Csv -LiteralPath $path) } else { @() }
    [pscustomobject]@{
        id = $spec.id
        label = $spec.label
        path = $spec.relativePath.Replace('\', '/')
        href = '../01_PHASES/CANONICAL_WORKSPACE/PHASE_40/' + $spec.relativePath.Replace('\', '/')
        rowCount = $rows.Count
        rows = @($rows)
    }
}
$phase40TotalRows = 0
$phase40ReviewPath = Join-Path $registerRoot 'PHASE40_LFAC_IMAGE_REVIEW_REGISTER.csv'
if (Test-Path -LiteralPath $phase40ReviewPath) {
    $phase40ReviewRows = @(Import-Csv -LiteralPath $phase40ReviewPath)
    $phase40Data += [pscustomobject]@{
        id = 'phase40-lfac-image-review'
        label = 'Phase 40 LFAC image-review overlay'
        path = '03_REGISTERS/PHASE40_LFAC_IMAGE_REVIEW_REGISTER.csv'
        href = '../03_REGISTERS/PHASE40_LFAC_IMAGE_REVIEW_REGISTER.csv'
        rowCount = $phase40ReviewRows.Count
        rows = @($phase40ReviewRows)
    }
}
foreach ($dataset in $phase40Data) { $phase40TotalRows += [int]$dataset.rowCount }

$timelineRows = @()
$timelinePath = Join-Path $registerRoot 'TIMELINE_REGISTER.json'
if (Test-Path -LiteralPath $timelinePath) {
    $timelineDocument = Get-Content -LiteralPath $timelinePath -Raw | ConvertFrom-Json
    $timelineRows = @($timelineDocument.events)
}

$evidenceBySource = @{}
foreach ($row in $evidenceRows) {
    if ($row.source_id) { $evidenceBySource[$row.source_id] = $row }
}

$verified = @($sourceRows | Where-Object { $_.migration_status -eq 'copied and hash verified' }).Count
$external = @($sourceRows | Where-Object { $_.source_type -eq 'external Downloads candidate' }).Count
$sourceOnly = @($sourceRows | Where-Object { $_.migration_status -eq 'preserved at source; inventory only' }).Count
$phasePresent = @($phaseRows | Where-Object { $_.status -ne 'not observed in migrated files' }).Count
$duplicateGroups = @($duplicateRows | Group-Object duplicate_group_id).Count
$hashWarnings = @($inventoryRows | Where-Object { $_.hash_status -ne 'hashed' }).Count
$validationSummaryPath = Join-Path $validationRoot 'VALIDATION_SUMMARY.md'
$validationSummary = if (Test-Path -LiteralPath $validationSummaryPath) { Get-Content -LiteralPath $validationSummaryPath -Raw } else { '' }
$validationOverall = if ($validationSummary -match '\*\*Overall:\*\*\s*([^\r\n]+)') { $Matches[1].Trim() } else { 'UNRECORDED' }

$sourceData = foreach ($row in $sourceRows) {
    $href = ''
    if ($row.destination_path -and $row.destination_path.StartsWith($TargetRoot, [System.StringComparison]::OrdinalIgnoreCase)) {
        $relative = $row.destination_path.Substring($TargetRoot.Length).TrimStart('\').Replace('\', '/')
        $href = '../' + $relative
    }
    $evidence = $evidenceBySource[$row.source_id]
    $legacyText = '\' + $row.file_name + '\' + $row.original_path + '\' + $row.destination_path
    $legacyIds = @([regex]::Matches($legacyText, '(?i)(?:^|[\\/])S\d{3}(?=[_\-.\\/]|$)') | ForEach-Object { $value = $_.Value.TrimStart('\', '/'); $value.ToUpperInvariant() } | Select-Object -Unique)
    [pscustomobject]@{
        id = $row.source_id
        phase = $row.phase_or_area
        file = $row.file_name
        sourceType = $row.source_type
        status = $row.migration_status
        evidence = $row.evidentiary_status
        hash = $row.sha256
        size = [int64]$row.size_bytes
        original = $row.original_path
        destination = $row.destination_path
        href = $href
        notes = $row.notes
        associatedEntities = if ($evidence) { $evidence.associated_entities } else { '' }
        associatedClaims = if ($evidence) { $evidence.associated_claims } else { '' }
        legacyIds = @($legacyIds)
    }
}

$phaseData = @(
    foreach ($row in $phaseRows) {
    [pscustomobject]@{
        phase = $row.phase_id
        canonical = [int]$row.canonical_files
        snapshots = [int]$row.snapshot_files
        external = [int]$row.external_candidate_files
        sourceOnly = 0
        verified = [int]$row.migrated_verified_files
        total = [int]$row.canonical_files + [int]$row.snapshot_files + [int]$row.external_candidate_files
        status = $row.status
        sourceLocations = $row.source_locations
        notes = $row.notes
    }
    }
)
$unassignedRows = @($sourceRows | Where-Object { $_.phase_or_area -eq 'UNASSIGNED' })
if ($unassignedRows.Count -gt 0) {
    $unassignedCanonical = @($unassignedRows | Where-Object { $_.source_type -eq 'canonical workspace' }).Count
    $unassignedSnapshots = @($unassignedRows | Where-Object { $_.source_type -match '(?i)snapshot' }).Count
    $unassignedExternal = @($unassignedRows | Where-Object { $_.source_type -eq 'external Downloads candidate' }).Count
    $unassignedSourceOnly = @($unassignedRows | Where-Object { $_.migration_status -eq 'preserved at source; inventory only' }).Count
    $phaseData += [pscustomobject]@{
        phase = 'UNASSIGNED'
        canonical = $unassignedCanonical
        snapshots = $unassignedSnapshots
        external = $unassignedExternal
        sourceOnly = $unassignedSourceOnly
        verified = @($unassignedRows | Where-Object { $_.migration_status -eq 'copied and hash verified' }).Count
        total = $unassignedRows.Count
        status = 'register records not assigned to a phase'
        sourceLocations = 'SOURCE_REGISTER.csv phase_or_area = UNASSIGNED'
        notes = 'Synthetic navigation card for records that remain searchable but have no phase assignment.'
    }
}

$graphNodes = foreach ($row in $entityRows) {
    [pscustomobject]@{
        id = $row.entity_id
        label = $row.name
        entityType = $row.entity_type
        sourceIds = $row.source_ids
        uncertainty = $row.uncertainty_flags
    }
}
$graphEdges = foreach ($row in $relationshipRows) {
    [pscustomobject]@{
        id = $row.rel_id
        from = $row.from_entity_id
        to = $row.to_entity_id
        relationshipType = $row.relationship_type
        sourceIds = $row.source_ids
        statusBasis = $row.status_basis
    }
}

$links = @(
    [pscustomobject]@{ label = 'Executive summary'; href = '../04_REPORTS/EXECUTIVE_SUMMARY.md'; description = 'What the archive contains, what it does not establish and how to read it.' },
    [pscustomobject]@{ label = 'Canonical workspace decision'; href = '../11_ARCHIVE_MIGRATION/CANONICAL_WORKSPACE_DECISION.md'; description = 'Why the current Phase 40 tree is the canonical copy.' },
    [pscustomobject]@{ label = 'Discovery report'; href = '../11_ARCHIVE_MIGRATION/DISCOVERY_REPORT.md'; description = 'Scope, counts, source containers and discovery limits.' },
    [pscustomobject]@{ label = 'Phase master register'; href = '../03_REGISTERS/PHASE_MASTER_REGISTER.csv'; description = 'Phase coverage, locations and status.' },
    [pscustomobject]@{ label = 'Source register'; href = '../03_REGISTERS/SOURCE_REGISTER.csv'; description = 'Every migrated or source-only file record.' },
    [pscustomobject]@{ label = 'Evidence register'; href = '../03_REGISTERS/EVIDENCE_REGISTER.csv'; description = 'Conservative file-level evidentiary status and source mapping.' },
    [pscustomobject]@{ label = 'Claim/source cross-reference'; href = '../03_REGISTERS/CLAIM_SOURCE_CROSSREF.csv'; description = 'Claims, passages, corroboration, contradictions and confidence.' },
    [pscustomobject]@{ label = 'Timeline register'; href = '../03_REGISTERS/TIMELINE_REGISTER.json'; description = 'Chronology with date precision, status basis and source IDs.' },
    [pscustomobject]@{ label = 'Duplicate/conflict register'; href = '../03_REGISTERS/DUPLICATE_CONFLICT_REGISTER.csv'; description = 'Exact duplicate occurrences retained with original paths.' },
    [pscustomobject]@{ label = 'Exclusion register'; href = '../03_REGISTERS/EXCLUSION_REGISTER.csv'; description = 'First-pass exclusions and their next actions.' },
    [pscustomobject]@{ label = 'Legacy evidence register'; href = '../03_REGISTERS/LEGACY_EVIDENCE_REGISTER.csv'; description = 'Inherited S001-style source register retained beside the normalized records.' },
    [pscustomobject]@{ label = 'Legacy register map'; href = '../03_REGISTERS/LEGACY_REGISTER_MAP.csv'; description = 'Crosswalk showing how inherited registers were preserved.' },
    [pscustomobject]@{ label = 'Registers README'; href = '../03_REGISTERS/README.md'; description = 'Register roles, field meanings and preservation notes.' },
    [pscustomobject]@{ label = 'Entity register CSV'; href = '../03_REGISTERS/ENTITY_REGISTER.csv'; description = 'Raw entity register behind the semantic and topology views.' },
    [pscustomobject]@{ label = 'Allegation register CSV'; href = '../03_REGISTERS/ALLEGATION_REGISTER.csv'; description = 'Raw allegation register with status and uncertainty fields.' },
    [pscustomobject]@{ label = 'Relationship register CSV'; href = '../03_REGISTERS/RELATIONSHIP_REGISTER.csv'; description = 'Raw relationship register behind the topology view.' },
    [pscustomobject]@{ label = 'Validation results CSV'; href = '../07_VALIDATION/VALIDATION_RESULTS.csv'; description = 'Machine-readable validation gates and details.' },
    [pscustomobject]@{ label = 'Discovery inventory CSV'; href = '../11_ARCHIVE_MIGRATION/discovery_inventory.csv'; description = 'Complete discovery inventory, including source-only and warning rows.' },
    [pscustomobject]@{ label = 'Migration manifest CSV'; href = '../11_ARCHIVE_MIGRATION/migration_manifest.csv'; description = 'Per-file migration status, hashes, destinations and source provenance.' },
    [pscustomobject]@{ label = 'Validation summary'; href = '../07_VALIDATION/VALIDATION_SUMMARY.md'; description = 'Hash, structure, offline dashboard and publication gates.' },
    [pscustomobject]@{ label = 'Security and privacy'; href = '../06_SECURITY/SECURITY_AND_PRIVACY.md'; description = 'Private-only handling, local-only material and publication prohibitions.' },
    [pscustomobject]@{ label = 'Sensitive local-only controls'; href = '../06_SECURITY/SENSITIVE_LOCAL_ONLY.md'; description = 'Material that must remain local and private.' },
    [pscustomobject]@{ label = 'Secret scan log'; href = '../06_SECURITY/SECRET_SCAN_LOG.md'; description = 'Recorded secret-scanning checks.' },
    [pscustomobject]@{ label = 'External publishing prohibition'; href = '../06_SECURITY/EXTERNAL_PUBLISHING_PROHIBITION.md'; description = 'Explicit prohibition on public publication.' },
    [pscustomobject]@{ label = 'Recovery manifest'; href = '../03_REGISTERS/RESEARCH_RECOVERY_MANIFEST.csv'; description = 'File-level recovery inventory across the Newhaven, Lake Eildon, master and cross-archive workspaces.' },
    [pscustomobject]@{ label = 'Master reconciliation report'; href = '../04_REPORTS/MASTER_RECONCILIATION_REPORT.md'; description = 'Bounded cross-workspace findings and integration decisions.' },
    [pscustomobject]@{ label = 'Master evidence audit'; href = '../04_REPORTS/MASTER_EVIDENCE_AUDIT.md'; description = 'Evidence classes, verification boundaries and archive-integrity controls.' },
    [pscustomobject]@{ label = 'Personnel and relationship audit'; href = '../04_REPORTS/MASTER_PERSONNEL_RELATIONSHIP_AUDIT.md'; description = 'Identity variants, role boundaries and unresolved relationship links.' },
    [pscustomobject]@{ label = 'Master research gap analysis'; href = '../04_REPORTS/MASTER_RESEARCH_GAP_ANALYSIS.md'; description = 'Prioritised missing records and lawful resolution routes.' },
    [pscustomobject]@{ label = 'Next investigation priorities'; href = '../04_REPORTS/NEXT_INVESTIGATION_PRIORITIES.md'; description = 'Ordered evidence-acquisition handoff.' },
    [pscustomobject]@{ label = 'Final reconciliation status'; href = '../04_REPORTS/FINAL_STATUS.md'; description = 'Current pass status, validation result and release boundary.' },
    [pscustomobject]@{ label = 'Repository changelog'; href = '../04_REPORTS/REPOSITORY_CHANGELOG.md'; description = 'Additive changes and preservation statement for the reconciliation pass.' },
    [pscustomobject]@{ label = 'Unresolved gaps'; href = '../04_REPORTS/UNRESOLVED_GAPS.md'; description = 'Primary-record and identity gaps that remain open.' },
    [pscustomobject]@{ label = 'Next research plan'; href = '../04_REPORTS/NEXT_RESEARCH_PLAN.md'; description = 'Evidence-acquisition handoff with paid and restricted records approval-gated.' },
    [pscustomobject]@{ label = 'Evidence boundary audit'; href = '../04_REPORTS/EVIDENCE_BOUNDARY_AUDIT_2026-11-18.md'; description = 'Snapshot reconciliation, image-review overlay and free-public route outcomes.' },
    [pscustomobject]@{ label = 'Snapshot semantic divergence register'; href = '../04_REPORTS/SNAPSHOT_SEMANTIC_RECONCILIATION.csv'; description = 'Generated list of canonical/snapshot hash divergences awaiting field-level review.' },
    [pscustomobject]@{ label = 'Phase 40 integrated findings'; href = '../01_PHASES/CANONICAL_WORKSPACE/PHASE_40/11_FINDINGS/phase40_integrated_findings.md'; description = 'Latest bounded findings and source-backed conclusions.' },
    [pscustomobject]@{ label = 'Phase 40 validation report'; href = '../01_PHASES/CANONICAL_WORKSPACE/PHASE_40/13_VALIDATION/phase40_validation_report.md'; description = 'Phase 40 quality, scope and evidence-boundary checks.' },
    [pscustomobject]@{ label = 'Phase 41 priority queue'; href = '../01_PHASES/CANONICAL_WORKSPACE/PHASE_40/12_NEXT_PHASE/phase41_priority_queue.csv'; description = 'Paused handoff for the next evidence-acquisition phase.' },
    [pscustomobject]@{ label = 'Visual intelligence workbench README'; href = '../01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/README.md'; description = 'Preserved multi-view workbench with timeline, network, map and provenance modules.' },
    [pscustomobject]@{ label = 'Visual intelligence workbench'; href = '../01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/index.html'; description = 'Preserved legacy local viewer; its README documents the local-server run mode.' },
    [pscustomobject]@{ label = 'Phase 5 network graph data'; href = '../01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/phase5_network_graph.json'; description = 'Preserved network dataset used by the earlier visual intelligence workbench.' },
    [pscustomobject]@{ label = 'Archive configuration'; href = '../10_CONFIG/ARCHIVE_CONFIG.md'; description = 'Archive layout, operating configuration and preservation rules.' },
    [pscustomobject]@{ label = 'Archive migration README'; href = '../09_ARCHIVE_MIGRATION/README.md'; description = 'Migration-area operating notes.' },
    [pscustomobject]@{ label = 'Register builder'; href = '../08_TOOLS/build_registers.ps1'; description = 'Repeatable register construction tool.' },
    [pscustomobject]@{ label = 'Discovery tool'; href = '../08_TOOLS/discover.ps1'; description = 'Repeatable source discovery tool.' },
    [pscustomobject]@{ label = 'Migration tool'; href = '../08_TOOLS/migrate.ps1'; description = 'Repeatable archive migration tool.' },
    [pscustomobject]@{ label = 'Archive validation tool'; href = '../08_TOOLS/validate.ps1'; description = 'Preserved archive validation tool.' },
    [pscustomobject]@{ label = 'Archive README'; href = '../README.md'; description = 'Preservation layout and operating rules.' },
    [pscustomobject]@{ label = 'Root repository README'; href = '../../README.md'; description = 'Repository scope and current status.' }
)

$phaseSummaryRoot = Join-Path $TargetRoot '04_REPORTS\PHASE_SUMMARIES'
if (Test-Path -LiteralPath $phaseSummaryRoot) {
    $links += @(Get-ChildItem -LiteralPath $phaseSummaryRoot -Filter 'PHASE_*.md' -File | Sort-Object Name | ForEach-Object {
        [pscustomobject]@{
            label = 'Phase summary ' + $_.BaseName
            href = '../04_REPORTS/PHASE_SUMMARIES/' + $_.Name
            description = 'Preserved phase-level summary and status notes.'
        }
    })
}

$journalistRoot = Join-Path $TargetRoot '01_PHASES\CANONICAL_WORKSPACE\journalist_package'
if (Test-Path -LiteralPath $journalistRoot) {
    $links += @(Get-ChildItem -LiteralPath $journalistRoot -File | Sort-Object Name | ForEach-Object {
        [pscustomobject]@{
            label = 'Journalist package / ' + $_.Name
            href = '../01_PHASES/CANONICAL_WORKSPACE/journalist_package/' + $_.Name
            description = 'Preserved journalist-package work product.'
        }
    })
}

$stack = @(
    [pscustomobject]@{ name = 'Semantic HTML'; role = 'Keyboard-accessible document structure and local links.'; href = '' },
    [pscustomobject]@{ name = 'CSS Grid and custom properties'; role = 'Responsive layout with a dense evidence-room visual language.'; href = '' },
    [pscustomobject]@{ name = 'Canvas perspective renderer'; role = 'Dependency-free 3D entity topology with drag, zoom, orbit and inspection.'; href = '' },
    [pscustomobject]@{ name = 'Embedded JSON data layer'; role = 'Works from file:// without fetch, CDN, API calls or network permissions.'; href = '../08_TOOLS/build_dashboard.ps1' },
    [pscustomobject]@{ name = 'PowerShell register builder'; role = 'Rebuilds the dashboard from the consolidated registers.'; href = '../08_TOOLS/README.md' }
)

$payload = [pscustomobject]@{
    generated = (Get-Date).ToUniversalTime().ToString('o')
    metrics = [pscustomobject]@{
        discoveryRows = $inventoryRows.Count
        manifestRows = $sourceRows.Count
        sources = $sourceRows.Count
        verified = $verified
        external = $external
        sourceOnly = $sourceOnly
        unassignedSources = $unassignedRows.Count
        phases = $phasePresent
        phaseCards = $phaseData.Count
        phase40Datasets = @($phase40Data).Count
        phase40Rows = $phase40TotalRows
        legacyEvidenceRows = $legacyEvidenceRows.Count
        duplicateGroups = $duplicateGroups
        exclusions = $exclusionRows.Count
        entities = $entityRows.Count
        claims = $claimRows.Count
        allegations = $allegationRows.Count
        relationships = $relationshipRows.Count
        timeline = $timelineRows.Count
        hashWarnings = $hashWarnings
        validationOverall = $validationOverall
        recoveryRows = $recoveryRows.Count
        recoveryWorkspaces = $recoveryWorkspaces
        recoveryPlaceholders = $recoveryPlaceholders
        recoveryPendingHashes = $recoveryPendingHashes
        reconciliationStatus = if ($recoveryRows.Count -gt 0) { 'INDEXED' } else { 'NOT RECORDED' }
    }
    sources = @($sourceData)
    phases = @($phaseData)
    legacyEvidence = @($legacyEvidenceRows)
    legacyRegisterMap = @($legacyRegisterMapRows)
    phase40 = @($phase40Data)
    entities = @($entityRows)
    allegations = @($allegationRows)
    relationships = @($relationshipRows)
    claims = @($claimRows)
    timeline = @($timelineRows)
    duplicates = @($duplicateRows)
    exclusions = @($exclusionRows)
    validation = @($validationRows)
    graph = [pscustomobject]@{ nodes = @($graphNodes); edges = @($graphEdges) }
    links = @($links)
    stack = @($stack)
}

$json = $payload | ConvertTo-Json -Depth 12 -Compress
# Do not place literal markup or remote URLs inside the offline data script.
$json = $json.Replace('<', '\u003c')
$json = [regex]::Replace($json, '(?i)https?://', '[external-url-omitted]/')
$template = Get-Content -LiteralPath $TemplatePath -Raw
$html = $template.Replace('__ARCHIVE_DATA__', $json)
$html.TrimEnd() | Set-Content -LiteralPath (Join-Path $dashboardRoot 'index.html') -Encoding UTF8

$launcher = @'
@echo off
setlocal
start "Lake Eildon Archive Atlas" "%~dp0index.html"
endlocal
'@
$launcher | Set-Content -LiteralPath (Join-Path $dashboardRoot 'Open-Lake-Eildon-Archive.bat') -Encoding ASCII

$psLauncher = @'
$dashboard = Join-Path $PSScriptRoot 'index.html'
if (-not (Test-Path -LiteralPath $dashboard)) { throw "Dashboard not found: $dashboard" }
Start-Process -FilePath $dashboard
'@
$psLauncher | Set-Content -LiteralPath (Join-Path $dashboardRoot 'Open-Lake-Eildon-Archive.ps1') -Encoding UTF8

$archiveToolsRoot = Join-Path $TargetRoot '08_TOOLS'
if (Test-Path -LiteralPath $archiveToolsRoot) {
    Copy-Item -LiteralPath $TemplatePath -Destination (Join-Path $archiveToolsRoot 'dashboard_template.html') -Force
}

Write-Output ('Dashboard source records: ' + $sourceRows.Count)
Write-Output ('Dashboard semantic records: ' + ($entityRows.Count + $claimRows.Count + $allegationRows.Count + $relationshipRows.Count + $timelineRows.Count + $legacyEvidenceRows.Count))
Write-Output ('Dashboard Phase 40 rows: ' + $phase40TotalRows)
Write-Output ('Dashboard path: ' + (Join-Path $dashboardRoot 'index.html'))
