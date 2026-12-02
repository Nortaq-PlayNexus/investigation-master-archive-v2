param(
    [string]$InventoryPath = 'C:\Users\PlayNexus\investigation-master-archive\DOSSIER_PRODUCTION\2026-11-19_120631\01_COMPLETE_WORKSPACE_INVENTORY.csv',
    [string]$OutputPath = 'C:\Users\PlayNexus\investigation-master-archive\MASTER_ARCHIVE\03_REGISTERS\RESEARCH_RECOVERY_MANIFEST.csv'
)

$ErrorActionPreference = 'Stop'

if (-not (Test-Path -LiteralPath $InventoryPath -PathType Leaf)) {
    throw "Inventory file not found: $InventoryPath"
}

$outputParent = Split-Path -Parent $OutputPath
if (-not (Test-Path -LiteralPath $outputParent -PathType Container)) {
    throw "Output directory not found: $outputParent"
}

function Get-WorkspaceMetadata {
    param([string]$Root)

    if ($Root -like '*NEWHAVEN_MISSING_ARCHIVE*') {
        return @{ name = 'NEWHAVEN'; namespace = 'NH-SRC/NH-EVD/NH-CLM/NH-ENT'; disposition = 'source-only-preserve-original'; integration = 'indexed-not-copied'; register = 'C:\Users\PlayNexus\NEWHAVEN_MISSING_ARCHIVE\database\source_register.csv' }
    }
    if ($Root -like '*investigations\lake-eildon-the-family*') {
        return @{ name = 'LAKE_EILDON'; namespace = 'S/EVID/CL'; disposition = 'canonical-source-and-archive-copy'; integration = 'existing-master-archive'; register = 'C:\Users\PlayNexus\investigations\lake-eildon-the-family\sources\source_registry.csv' }
    }
    return @{ name = 'MASTER_ARCHIVE'; namespace = 'SRC/EVID/CL'; disposition = 'existing-archive-material'; integration = 'existing-or-derived'; register = 'C:\Users\PlayNexus\investigation-master-archive\MASTER_ARCHIVE\03_REGISTERS\SOURCE_REGISTER.csv' }
}

$manifest = [System.Collections.Generic.List[object]]::new()
$sequence = 0

foreach ($row in (Import-Csv -LiteralPath $InventoryPath)) {
    $sequence++
    $metadata = Get-WorkspaceMetadata -Root $row.workspace_root
    $hash = [string]$row.sha256
    $hashState = if ($hash -and $hash -ne 'PENDING') { 'recorded' } else { 'pending-inventory-hash' }

    $manifest.Add([pscustomobject]@{
        recovery_id = ('REC-{0:D6}' -f $sequence)
        record_type = 'file'
        workspace = $metadata.name
        evidence_namespace = $metadata.namespace
        original_path = $row.absolute_path
        relative_path = $row.relative_path
        size_bytes = $row.size_bytes
        modified_utc = $row.modified_utc
        sha256 = $hash
        hash_state = $hashState
        disposition = $metadata.disposition
        integration_status = $metadata.integration
        traceability_register = $metadata.register
        notes = 'Imported from the dated workspace inventory; this row does not independently establish evidentiary content.'
    })
}

$crossRoot = 'C:\Users\PlayNexus\CROSS_ARCHIVE_INVESTIGATION_2026-11-19_NH_LE'
if (Test-Path -LiteralPath $crossRoot -PathType Container) {
    foreach ($file in (Get-ChildItem -LiteralPath $crossRoot -File -Recurse | Sort-Object -Property FullName)) {
        $sequence++
        $hash = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
        $placeholder = $file.Length -eq 5
        $status = if ($placeholder) { 'placeholder-5-byte' } elseif ($file.Name -in @('WORKSPACE_INVENTORY.csv', 'S017_term_scan.txt')) { 'substantive-inventory-or-scan' } else { 'unclassified-cross-archive-file' }

        $manifest.Add([pscustomobject]@{
            recovery_id = ('REC-{0:D6}' -f $sequence)
            record_type = 'file'
            workspace = 'CROSS_ARCHIVE'
            evidence_namespace = 'cross-archive-unassigned'
            original_path = $file.FullName
            relative_path = $file.FullName.Substring($crossRoot.Length + 1)
            size_bytes = $file.Length
            modified_utc = $file.LastWriteTimeUtc.ToString('o')
            sha256 = $hash
            hash_state = 'hashed-by-manifest-builder'
            disposition = 'source-only-preserve-original'
            integration_status = $status
            traceability_register = "$crossRoot\WORKSPACE_INVENTORY.csv"
            notes = 'Cross-archive material is indexed without treating placeholders or repeated copies as evidence.'
        })
    }
}

$manifest | Export-Csv -LiteralPath $OutputPath -NoTypeInformation -Encoding UTF8
Write-Output (ConvertTo-Json -InputObject @{
    output = $OutputPath
    rows = $manifest.Count
    inventory_rows = $sequence
    cross_archive_included = (Test-Path -LiteralPath $crossRoot -PathType Container)
} -Compress)
