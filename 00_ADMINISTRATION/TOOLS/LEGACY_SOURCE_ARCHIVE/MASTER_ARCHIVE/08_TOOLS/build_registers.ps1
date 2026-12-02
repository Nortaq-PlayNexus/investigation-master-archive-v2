[CmdletBinding()]
param(
    [string]$TargetRoot = 'C:\Users\PlayNexus\investigation-master-archive\MASTER_ARCHIVE',
    [string]$ManifestPath = 'C:\Users\PlayNexus\investigation-master-archive\MASTER_ARCHIVE\11_ARCHIVE_MIGRATION\migration_manifest.csv',
    [string]$InventoryPath = 'C:\Users\PlayNexus\investigation-master-archive\MASTER_ARCHIVE\11_ARCHIVE_MIGRATION\discovery_inventory.csv',
    [string]$CanonicalRoot = 'C:\Users\PlayNexus\investigations\lake-eildon-the-family'
)

$ErrorActionPreference = 'Stop'
$registerRoot = Join-Path $TargetRoot '03_REGISTERS'
$reportRoot = Join-Path $TargetRoot '04_REPORTS'
$summaryRoot = Join-Path $reportRoot 'PHASE_SUMMARIES'
New-Item -ItemType Directory -Path $registerRoot -Force | Out-Null
New-Item -ItemType Directory -Path $summaryRoot -Force | Out-Null

$manifest = Import-Csv -LiteralPath $ManifestPath
$inventory = Import-Csv -LiteralPath $InventoryPath

function Get-PhaseLabel {
    param([string]$Path)

    $segments = $Path -split '[\\/]'
    foreach ($segment in $segments) {
        $match = [regex]::Match($segment, '(?i)^(?:phase[_ -]?)(\d{1,2})([a-z]?)')
        if ($match.Success) {
            return ('PHASE_{0:d2}{1}' -f [int]$match.Groups[1].Value, $match.Groups[2].Value.ToUpperInvariant())
        }
        $match = [regex]::Match($segment, '(?i)(?:^|_)(?:phase[_ -]?)(\d{1,2})([a-z]?)(?:_|$)')
        if ($match.Success) {
            return ('PHASE_{0:d2}{1}' -f [int]$match.Groups[1].Value, $match.Groups[2].Value.ToUpperInvariant())
        }
    }
    return 'UNASSIGNED'
}

function Get-EvidenceStatus {
    param([string]$SourceType, [string]$Classification, [string]$Status)
    if ($SourceType -eq 'external Downloads candidate') { return 'candidate; provenance review required' }
    if ($SourceType -eq 'archive container') { return 'source-only; not copied into Git candidate' }
    if ($Classification -match '(?i)derived|report') { return 'derived material; provenance inherited from source workspace' }
    if ($Status -eq 'copied and hash verified') { return 'preserved source; copied and verified' }
    return 'preserved source; status requires review'
}

$sourceRows = [System.Collections.Generic.List[object]]::new()
$evidenceRows = [System.Collections.Generic.List[object]]::new()
$sourceCounter = 0
$evidenceCounter = 0
foreach ($row in $manifest) {
    $sourceCounter++
    $phase = Get-PhaseLabel -Path ($row.source_path + '\' + $row.relative_source_path)
    $sourceId = 'SRC-{0:d5}' -f $sourceCounter
    $status = Get-EvidenceStatus -SourceType $row.source_type -Classification $row.classification -Status $row.status
    $sourceRows.Add([pscustomobject]@{
        source_id = $sourceId
        phase_or_area = $phase
        file_name = [System.IO.Path]::GetFileName($row.source_path)
        original_path = $row.source_path
        source_type = $row.source_type
        sha256 = $row.source_sha256
        size_bytes = $row.size_bytes
        destination_path = $row.destination_path
        evidentiary_status = $status
        migration_status = $row.status
        provenance_status = if ($row.source_type -eq 'external Downloads candidate') { 'unresolved external provenance' } elseif ($row.source_type -eq 'archive container') { 'container inventory only' } else { 'original path and hash recorded' }
        notes = $row.notes
    })
    $evidenceCounter++
    $evidenceRows.Add([pscustomobject]@{
        evidence_id = 'EVID-{0:d5}' -f $evidenceCounter
        source_id = $sourceId
        phase_or_area = $phase
        title_or_file = [System.IO.Path]::GetFileName($row.source_path)
        original_path = $row.source_path
        destination_path = $row.destination_path
        source_type = $row.source_type
        sha256 = $row.source_sha256
        evidence_classification = $status
        verification_status = $row.status
        associated_entities = ''
        associated_claims = ''
        notes = 'File-level preservation record; semantic claim mapping remains in inherited phase registers.'
    })
}
$sourceRows | Export-Csv -LiteralPath (Join-Path $registerRoot 'SOURCE_REGISTER.csv') -NoTypeInformation -Encoding UTF8
$evidenceRows | Export-Csv -LiteralPath (Join-Path $registerRoot 'EVIDENCE_REGISTER.csv') -NoTypeInformation -Encoding UTF8

$duplicateRows = [System.Collections.Generic.List[object]]::new()
$duplicateCounter = 0
$hashGroups = $manifest | Where-Object { $_.source_sha256 } | Group-Object source_sha256 | Where-Object { $_.Count -gt 1 }
foreach ($group in $hashGroups) {
    $duplicateCounter++
    $groupId = 'DUP-{0:d5}' -f $duplicateCounter
    foreach ($row in $group.Group) {
        $duplicateRows.Add([pscustomobject]@{
            duplicate_group_id = $groupId
            sha256 = $group.Name
            occurrence_count = $group.Count
            duplicate_status = 'exact duplicate; identical SHA-256'
            conflict_status = 'no content conflict detected'
            source_path = $row.source_path
            destination_path = $row.destination_path
            source_type = $row.source_type
            migration_status = $row.status
            notes = 'Original path retained in manifest; no deletion performed.'
        })
    }
}
$duplicateRows | Export-Csv -LiteralPath (Join-Path $registerRoot 'DUPLICATE_CONFLICT_REGISTER.csv') -NoTypeInformation -Encoding UTF8

$migratedPaths = @{}
foreach ($row in $manifest) { $migratedPaths[$row.source_path] = $true }
$exclusionRows = [System.Collections.Generic.List[object]]::new()
$exclusionCounter = 0
foreach ($row in $inventory) {
    if (-not $migratedPaths.ContainsKey($row.source_path)) {
        $exclusionCounter++
        $reason = 'Not selected for migration during first pass; review queue.'
        if ($row.source_kind -match 'Desktop|Documents') { $reason = 'External candidate location; not classified as investigation material.' }
        if ($row.source_path -match '(?i)\\Downloads\\') { $reason = 'Root-level candidate filter did not select this file; review before promotion.' }
        $exclusionRows.Add([pscustomobject]@{
            exclusion_id = 'EXC-{0:d5}' -f $exclusionCounter
            source_path = $row.source_path
            source_kind = $row.source_kind
            phase_or_area = $row.phase_or_area
            size_bytes = $row.size_bytes
            sha256 = $row.sha256
            exclusion_status = 'not copied; source preserved'
            reason = $reason
            next_action = 'Classify manually or explicitly mark out of scope.'
        })
    }
}
$exclusionRows | Export-Csv -LiteralPath (Join-Path $registerRoot 'EXCLUSION_REGISTER.csv') -NoTypeInformation -Encoding UTF8

$phaseLabels = [System.Collections.Generic.List[string]]::new()
for ($i = 1; $i -le 40; $i++) { $phaseLabels.Add(('PHASE_{0:d2}' -f $i)) }
$phaseLabels.Add('PHASE_16A')
$phaseRows = [System.Collections.Generic.List[object]]::new()
foreach ($phase in $phaseLabels) {
    $rows = @($sourceRows | Where-Object { $_.phase_or_area -eq $phase })
    $canonical = @($rows | Where-Object { $_.source_type -eq 'canonical workspace' }).Count
    $snapshots = @($rows | Where-Object { $_.source_type -eq 'investigation snapshot' }).Count
    $external = @($rows | Where-Object { $_.source_type -eq 'external Downloads candidate' }).Count
    $verified = @($rows | Where-Object { $_.migration_status -eq 'copied and hash verified' }).Count
    $locations = @($rows | ForEach-Object { $_.original_path } | ForEach-Object { Split-Path -Parent $_ } | Sort-Object -Unique)
    if ($canonical -gt 0) { $state = 'canonical present' }
    elseif ($snapshots -gt 0) { $state = 'snapshot-only material' }
    elseif ($external -gt 0) { $state = 'external candidate only' }
    else { $state = 'not observed in migrated files' }
    $notes = if ($canonical -eq 0 -and $snapshots -eq 0) { 'Requires targeted review; absence here is not proof of absence from all source containers.' } else { 'Preserved file-level material; semantic completeness requires inherited phase registers and content audit.' }
    $phaseRows.Add([pscustomobject]@{
        phase_id = $phase
        canonical_files = $canonical
        snapshot_files = $snapshots
        external_candidate_files = $external
        migrated_verified_files = $verified
        status = $state
        source_locations = ($locations -join ' | ')
        notes = $notes
    })
    $phaseNumber = $phase.Replace('PHASE_', '')
    $summaryPath = Join-Path $summaryRoot ($phase + '.md')
    $summary = @(
        ('# ' + $phase),
        '',
        ('**Status:** ' + $state),
        '',
        '| Measure | Count |',
        '| --- | ---: |',
        ('| Canonical workspace files | ' + $canonical + ' |'),
        ('| Snapshot files | ' + $snapshots + ' |'),
        ('| External candidate files | ' + $external + ' |'),
        ('| Hash-verified migrated files | ' + $verified + ' |'),
        '',
        '**Scope note:**' + [Environment]::NewLine + $notes,
        '',
        '**Source locations:**' + [Environment]::NewLine + (($locations -join '; ') -replace '\\', '/'),
        '',
        'This is an archive inventory summary, not a new factual finding. Claims, entities, chronology and evidentiary limits remain in the preserved source registers under `01_PHASES/CANONICAL_WORKSPACE`.'
    )
    $summary -join [Environment]::NewLine | Set-Content -LiteralPath $summaryPath -Encoding UTF8
}
$phaseRows | Export-Csv -LiteralPath (Join-Path $registerRoot 'PHASE_MASTER_REGISTER.csv') -NoTypeInformation -Encoding UTF8

$legacyMap = @(
    @{ Source = 'data\master_entity_register.csv'; Destination = 'ENTITY_REGISTER.csv'; Role = 'entity register' },
    @{ Source = 'data\master_allegation_register.csv'; Destination = 'ALLEGATION_REGISTER.csv'; Role = 'allegation/claim register' },
    @{ Source = 'data\master_relationship_register.csv'; Destination = 'RELATIONSHIP_REGISTER.csv'; Role = 'relationship register' },
    @{ Source = 'data\master_evidence_register.csv'; Destination = 'LEGACY_EVIDENCE_REGISTER.csv'; Role = 'inherited semantic evidence register' },
    @{ Source = 'data\master_claim_source_crossref.csv'; Destination = 'CLAIM_SOURCE_CROSSREF.csv'; Role = 'claim-to-source cross-reference' },
    @{ Source = 'data\master_timeline.json'; Destination = 'TIMELINE_REGISTER.json'; Role = 'inherited timeline register' }
)
$legacyRows = [System.Collections.Generic.List[object]]::new()
foreach ($mapping in $legacyMap) {
    $source = Join-Path $CanonicalRoot $mapping.Source
    $destination = Join-Path $registerRoot $mapping.Destination
    if (Test-Path -LiteralPath $source) {
        Copy-Item -LiteralPath $source -Destination $destination -Force
        $legacyRows.Add([pscustomobject]@{
            register_file = $mapping.Destination
            register_role = $mapping.Role
            original_path = $source
            destination_path = $destination
            status = 'copied; original preserved under canonical workspace copy'
        })
    } else {
        $legacyRows.Add([pscustomobject]@{
            register_file = $mapping.Destination
            register_role = $mapping.Role
            original_path = $source
            destination_path = $destination
            status = 'not found in canonical workspace'
        })
    }
}
$legacyRows | Export-Csv -LiteralPath (Join-Path $registerRoot 'LEGACY_REGISTER_MAP.csv') -NoTypeInformation -Encoding UTF8

$readme = @(
    '# Consolidated Registers',
    '',
    'These registers are derived from the migration manifest and preserved canonical registers. They are navigation and audit layers, not replacements for the original phase records.',
    '',
    '- `PHASE_MASTER_REGISTER.csv`: normalized phase coverage and migration status.',
    '- `SOURCE_REGISTER.csv`: one row per migrated or source-only file record.',
    '- `EVIDENCE_REGISTER.csv`: file-level evidence inventory with conservative verification states.',
    '- `DUPLICATE_CONFLICT_REGISTER.csv`: exact duplicate groups and conflict status.',
    '- `EXCLUSION_REGISTER.csv`: discovered files not copied in the first pass, with reasons.',
    '- `ENTITY_REGISTER.csv`, `ALLEGATION_REGISTER.csv`, `RELATIONSHIP_REGISTER.csv`, `CLAIM_SOURCE_CROSSREF.csv` and `TIMELINE_REGISTER.json`: inherited semantic registers copied from the canonical workspace.',
    '',
    'No row in these registers authorizes a new factual claim. Unverified allegations, unresolved identity links and missing primary records retain their inherited uncertainty status.'
)
$readme -join [Environment]::NewLine | Set-Content -LiteralPath (Join-Path $registerRoot 'README.md') -Encoding UTF8

Write-Output ('Source rows: ' + $sourceRows.Count)
Write-Output ('Evidence rows: ' + $evidenceRows.Count)
Write-Output ('Duplicate groups: ' + $hashGroups.Count)
Write-Output ('Exclusion rows: ' + $exclusionRows.Count)
Write-Output ('Phase rows: ' + $phaseRows.Count)
