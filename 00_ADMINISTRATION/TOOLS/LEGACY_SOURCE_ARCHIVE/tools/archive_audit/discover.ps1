[CmdletBinding()]
param(
    [string]$OutputPath = 'C:\Users\PlayNexus\investigation-master-archive\MASTER_ARCHIVE\11_ARCHIVE_MIGRATION\discovery_inventory.csv'
)

$ErrorActionPreference = 'Continue'
$homeRoot = 'C:\Users\PlayNexus'
$investigationsRoot = Join-Path $homeRoot 'investigations'
$canonicalRoot = Join-Path $investigationsRoot 'lake-eildon-the-family'
$downloadPattern = '(?i)(eildon|hamilton|byrne|santiniketan|tcc|lfac|belgrave|crown|prov|victoria|court|coroner|police|legal|royal|commission|baptist|family|archive|investigat|anne|mutter|dawson)'

function Add-RootFiles {
    param(
        [System.Collections.Generic.List[string]]$Paths,
        [string]$Root,
        [switch]$KeywordFilter,
        [switch]$TopLevelOnly
    )

    if (-not (Test-Path -LiteralPath $Root)) {
        return
    }

    if ($TopLevelOnly) {
        $files = Get-ChildItem -LiteralPath $Root -File -Force -ErrorAction SilentlyContinue
    } else {
        $files = Get-ChildItem -LiteralPath $Root -File -Recurse -Force -ErrorAction SilentlyContinue
    }
    if ($KeywordFilter) {
        $files = $files | Where-Object { $_.FullName -match $downloadPattern }
    }

    foreach ($file in $files) {
        $Paths.Add($file.FullName)
    }
}

function Get-SourceKind {
    param([string]$Path)

    if ($Path -like "$canonicalRoot\*") { return 'canonical workspace' }
    if ($Path -like "$investigationsRoot\*") { return 'investigation snapshot/archive' }
    if ($Path -like "$homeRoot\Downloads\*") { return 'external candidate: Downloads' }
    if ($Path -like "$homeRoot\Desktop\*") { return 'external candidate: Desktop' }
    if ($Path -like "$homeRoot\Documents\*") { return 'external candidate: Documents' }
    return 'other candidate'
}

function Get-PhaseOrArea {
    param([string]$Path)

    $phaseMatch = [regex]::Match($Path, '(?i)(?:phase[_ -]?)(\d{1,2})')
    if ($phaseMatch.Success) { return ('PHASE_{0:d2}' -f [int]$phaseMatch.Groups[1].Value) }
    if ($Path -match '(?i)journalist_package') { return 'JOURNALIST_PACKAGE' }
    if ($Path -match '(?i)(?:downloads|desktop|documents)') { return 'EXTERNAL_CANDIDATE' }
    return 'UNASSIGNED'
}

function Get-Classification {
    param([string]$Path)

    if ($Path -match '(?i)\\(?:raw|source|sources|evidence|documents|attachments|media)\\') { return 'source/evidence candidate' }
    if ($Path -match '(?i)\\(?:reports?|registers?|validation|audit|brief|briefing|journalist_package)\\') { return 'derived/report candidate' }
    if ($Path -match '(?i)(?:\.zip|\.7z|\.zst)$') { return 'archive container' }
    if ($Path -match '(?i)\\(?:tools?|scripts?)\\') { return 'tool/script' }
    return 'unclassified candidate'
}

function Get-CopyPolicy {
    param([string]$Path, [string]$Classification)

    if ($Path -match '(?i)\\(?:raw|source|sources|evidence|documents|attachments|media)\\') { return 'preserve and copy after audit' }
    if ($Classification -eq 'archive container') { return 'preserve original; copy only if justified by size/uniqueness' }
    if ($Classification -eq 'derived/report candidate') { return 'preserve as derived material; verify provenance' }
    if ($Classification -eq 'tool/script') { return 'preserve if project-specific' }
    return 'review before migration'
}

$paths = [System.Collections.Generic.List[string]]::new()
Add-RootFiles -Paths $paths -Root $canonicalRoot

$snapshotNames = @(
    'lake-eildon-the-family_full_backup_2026-11-15_pre_master',
    'lake-eildon-the-family_phase3_backup_2026-11-15',
    'lake-eildon-the-family_phase5_backup_2026-11-15',
    'lake-eildon-the-family_phase6_backup_20261116_124330',
    'lake-eildon-the-family_phase7_backup_20261116_125923',
    'lake-eildon-the-family_phase8_backup_20261116_131414',
    'lake-eildon-the-family_phase9_backup_20261116_141431'
)
foreach ($snapshot in $snapshotNames) {
    Add-RootFiles -Paths $paths -Root (Join-Path $investigationsRoot $snapshot)
}

Add-RootFiles -Paths $paths -Root (Join-Path $homeRoot 'Downloads') -TopLevelOnly
Add-RootFiles -Paths $paths -Root (Join-Path $homeRoot 'Desktop') -TopLevelOnly
Add-RootFiles -Paths $paths -Root (Join-Path $homeRoot 'Documents')

$archivePaths = @(
    (Join-Path $homeRoot 'investigations.zip'),
    (Join-Path $homeRoot 'investigations (2).zip'),
    (Join-Path $homeRoot 'investigations (3).zip'),
    (Join-Path $homeRoot 'investigations (2).7z'),
    (Join-Path $homeRoot 'investigations (3).zip.zst')
)
foreach ($archivePath in $archivePaths) {
    if (Test-Path -LiteralPath $archivePath) { $paths.Add((Get-Item -LiteralPath $archivePath).FullName) }
}

$uniquePaths = $paths | Sort-Object -Unique
$rows = [System.Collections.Generic.List[object]]::new()
$counter = 0
foreach ($path in $uniquePaths) {
    $counter++
    try {
        $item = Get-Item -LiteralPath $path -Force -ErrorAction Stop
        $classification = Get-Classification -Path $item.FullName
        $hash = ''
        $hashStatus = 'hashed'
        try {
            $hash = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256 -ErrorAction Stop).Hash.ToLowerInvariant()
        } catch {
            $hashStatus = 'hash error: ' + $_.Exception.Message
        }
        $relative = $item.FullName
        if ($item.FullName.StartsWith($homeRoot, [System.StringComparison]::OrdinalIgnoreCase)) {
            $relative = $item.FullName.Substring($homeRoot.Length).TrimStart('\')
        }
        $rows.Add([pscustomobject]@{
            inventory_id = ('DISC-{0:d5}' -f $counter)
            source_path = $item.FullName
            relative_to_playnexus = $relative
            source_kind = Get-SourceKind -Path $item.FullName
            phase_or_area = Get-PhaseOrArea -Path $item.FullName
            file_name = $item.Name
            extension = $item.Extension.ToLowerInvariant()
            size_bytes = [int64]$item.Length
            last_modified_utc = $item.LastWriteTimeUtc.ToString('o')
            sha256 = $hash
            hash_status = $hashStatus
            classification = $classification
            copy_policy = Get-CopyPolicy -Path $item.FullName -Classification $classification
            discovery_status = 'discovered; migration not yet performed'
            notes = ''
        })
    } catch {
        $rows.Add([pscustomobject]@{
            inventory_id = ('DISC-{0:d5}' -f $counter)
            source_path = $path
            relative_to_playnexus = ''
            source_kind = 'unreadable candidate'
            phase_or_area = 'UNASSIGNED'
            file_name = [System.IO.Path]::GetFileName($path)
            extension = [System.IO.Path]::GetExtension($path).ToLowerInvariant()
            size_bytes = 0
            last_modified_utc = ''
            sha256 = ''
            hash_status = 'read error: ' + $_.Exception.Message
            classification = 'unreadable candidate'
            copy_policy = 'review manually'
            discovery_status = 'discovered but unreadable'
            notes = ''
        })
    }
}

$parent = Split-Path -Parent $OutputPath
if (-not (Test-Path -LiteralPath $parent)) {
    New-Item -ItemType Directory -Path $parent -Force | Out-Null
}
$rows | Export-Csv -LiteralPath $OutputPath -NoTypeInformation -Encoding UTF8
Write-Output ('Inventory rows: ' + $rows.Count)
Write-Output ('Output: ' + $OutputPath)
