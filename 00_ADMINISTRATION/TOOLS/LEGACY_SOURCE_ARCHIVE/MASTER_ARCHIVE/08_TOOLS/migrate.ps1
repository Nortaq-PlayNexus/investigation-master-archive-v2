[CmdletBinding()]
param(
    [string]$TargetRoot = 'C:\Users\PlayNexus\investigation-master-archive\MASTER_ARCHIVE',
    [string]$CanonicalRoot = 'C:\Users\PlayNexus\investigations\lake-eildon-the-family',
    [string]$InvestigationsRoot = 'C:\Users\PlayNexus\investigations',
    [string]$DownloadsRoot = 'C:\Users\PlayNexus\Downloads',
    [string]$InventoryPath = 'C:\Users\PlayNexus\investigation-master-archive\MASTER_ARCHIVE\11_ARCHIVE_MIGRATION\discovery_inventory.csv',
    [string]$ManifestPath = 'C:\Users\PlayNexus\investigation-master-archive\MASTER_ARCHIVE\11_ARCHIVE_MIGRATION\migration_manifest.csv'
)

$ErrorActionPreference = 'Stop'
$snapshotNames = @(
    'lake-eildon-the-family_full_backup_2026-11-15_pre_master',
    'lake-eildon-the-family_phase3_backup_2026-11-15',
    'lake-eildon-the-family_phase5_backup_2026-11-15',
    'lake-eildon-the-family_phase6_backup_20261116_124330',
    'lake-eildon-the-family_phase7_backup_20261116_125923',
    'lake-eildon-the-family_phase8_backup_20261116_131414',
    'lake-eildon-the-family_phase9_backup_20261116_141431'
)
$externalPattern = '(?i)(eildon|hamilton|byrne|santiniketan|tcc|lfac|belgrave|fern|crown|prov|victoria|court|coroner|police|legal|royal|commission|baptist|family|anne|mutter|dawson|austlii|vcat|vsc|acnc|govern|property|lot[-_ ]?2|episode|judgment|judgement|organised|financial|torr|kibby|helco|dpp|moore|sasc|wasc|extraction|metadata)'
$explicitLegalPattern = '(?i)^(?:148|153|281|820276|T0153|T0224|T0436|t0148)'

if (-not (Test-Path -LiteralPath $CanonicalRoot)) { throw "Canonical source does not exist: $CanonicalRoot" }
if (-not (Test-Path -LiteralPath $InventoryPath)) { throw "Discovery inventory does not exist: $InventoryPath" }

$inventory = Import-Csv -LiteralPath $InventoryPath
$inventoryByPath = @{}
foreach ($row in $inventory) { $inventoryByPath[$row.source_path] = $row }
$manifest = [System.Collections.Generic.List[object]]::new()
$counter = 0

function Get-HashValue {
    param([string]$Path)
    return (Get-FileHash -LiteralPath $Path -Algorithm SHA256 -ErrorAction Stop).Hash.ToLowerInvariant()
}

function Add-ManifestRow {
    param(
        [string]$SourcePath,
        [string]$SourceType,
        [string]$RelativeSourcePath,
        [string]$DestinationPath,
        [string]$Classification,
        [string]$Notes
    )

    $script:counter++
    $sourceItem = Get-Item -LiteralPath $SourcePath -Force
    $sourceHash = ''
    $hashStatus = 'hashed'
    if ($script:inventoryByPath.ContainsKey($SourcePath)) {
        $sourceHash = [string]$script:inventoryByPath[$SourcePath].sha256
        if (-not $sourceHash) { $hashStatus = 'source hash unavailable' }
    }
    if (-not $sourceHash) {
        try { $sourceHash = Get-HashValue -Path $SourcePath } catch { $hashStatus = 'source hash error: ' + $_.Exception.Message }
    }

    $destinationHash = ''
    $status = 'not copied'
    if ($DestinationPath) {
        $destinationParent = Split-Path -Parent $DestinationPath
        New-Item -ItemType Directory -Path $destinationParent -Force | Out-Null
        Copy-Item -LiteralPath $SourcePath -Destination $DestinationPath -Force
        try { $destinationHash = Get-HashValue -Path $DestinationPath } catch { $status = 'destination hash error: ' + $_.Exception.Message }
        if ($destinationHash -and $sourceHash -and ($destinationHash -eq $sourceHash)) {
            $status = 'copied and hash verified'
        } elseif ($status -ne 'destination hash error') {
            $status = 'copied but hash mismatch'
        }
    } else {
        $status = 'preserved at source; inventory only'
    }

    $manifest.Add([pscustomobject]@{
        migration_id = ('MIG-{0:d5}' -f $script:counter)
        source_path = $SourcePath
        source_type = $SourceType
        relative_source_path = $RelativeSourcePath
        destination_path = $DestinationPath
        size_bytes = [int64]$sourceItem.Length
        source_sha256 = $sourceHash
        destination_sha256 = $destinationHash
        source_hash_status = $hashStatus
        status = $status
        classification = $Classification
        notes = $Notes
    })
}

function Get-RelativePath {
    param([string]$Path, [string]$Root)
    return $Path.Substring($Root.Length).TrimStart('\')
}

foreach ($file in Get-ChildItem -LiteralPath $CanonicalRoot -File -Recurse -Force) {
    $relative = Get-RelativePath -Path $file.FullName -Root $CanonicalRoot
    $destination = Join-Path (Join-Path $TargetRoot '01_PHASES\CANONICAL_WORKSPACE') $relative
    Add-ManifestRow -SourcePath $file.FullName -SourceType 'canonical workspace' -RelativeSourcePath $relative -DestinationPath $destination -Classification 'canonical source copy' -Notes 'Copied without changing source.'
}

foreach ($snapshot in $snapshotNames) {
    $snapshotRoot = Join-Path $InvestigationsRoot $snapshot
    if (-not (Test-Path -LiteralPath $snapshotRoot)) { continue }
    foreach ($file in Get-ChildItem -LiteralPath $snapshotRoot -File -Recurse -Force) {
        $relative = Get-RelativePath -Path $file.FullName -Root $snapshotRoot
        $destination = Join-Path (Join-Path (Join-Path $TargetRoot '01_PHASES\SNAPSHOTS') $snapshot) $relative
        Add-ManifestRow -SourcePath $file.FullName -SourceType 'investigation snapshot' -RelativeSourcePath ($snapshot + '\' + $relative) -DestinationPath $destination -Classification 'snapshot source copy' -Notes 'Snapshot preserved separately; duplicates are intentional and mapped by hash.'
    }
}

if (Test-Path -LiteralPath $DownloadsRoot) {
    $externalFiles = Get-ChildItem -LiteralPath $DownloadsRoot -File -Force | Where-Object { $_.Name -match $externalPattern -or $_.Name -match $explicitLegalPattern }
    foreach ($file in $externalFiles) {
        $relative = $file.Name
        $destination = Join-Path (Join-Path $TargetRoot '02_RAW_EVIDENCE\EXTERNAL_DOWNLOAD_CANDIDATES') $file.Name
        Add-ManifestRow -SourcePath $file.FullName -SourceType 'external Downloads candidate' -RelativeSourcePath $relative -DestinationPath $destination -Classification 'external candidate; requires provenance review' -Notes 'Copied to quarantine evidence area; not yet promoted as verified evidence.'
    }
}

$rootArchives = @(
    (Join-Path (Split-Path -Parent $InvestigationsRoot) 'investigations.zip'),
    (Join-Path (Split-Path -Parent $InvestigationsRoot) 'investigations (2).zip'),
    (Join-Path (Split-Path -Parent $InvestigationsRoot) 'investigations (3).zip'),
    (Join-Path (Split-Path -Parent $InvestigationsRoot) 'investigations (2).7z'),
    (Join-Path (Split-Path -Parent $InvestigationsRoot) 'investigations (3).zip.zst')
)
foreach ($archive in $rootArchives) {
    if (Test-Path -LiteralPath $archive) {
        Add-ManifestRow -SourcePath $archive -SourceType 'archive container' -RelativeSourcePath (Split-Path -Leaf $archive) -DestinationPath '' -Classification 'large redundant archive container' -Notes 'Preserved locally at source; not copied into Git candidate pending capacity and uniqueness review.'
    }
}

$manifestParent = Split-Path -Parent $ManifestPath
New-Item -ItemType Directory -Path $manifestParent -Force | Out-Null
$manifest | Export-Csv -LiteralPath $ManifestPath -NoTypeInformation -Encoding UTF8
Write-Output ('Manifest rows: ' + $manifest.Count)
Write-Output ('Verified copies: ' + @($manifest | Where-Object { $_.status -eq 'copied and hash verified' }).Count)
Write-Output ('Source-only archive containers: ' + @($manifest | Where-Object { $_.status -eq 'preserved at source; inventory only' }).Count)
