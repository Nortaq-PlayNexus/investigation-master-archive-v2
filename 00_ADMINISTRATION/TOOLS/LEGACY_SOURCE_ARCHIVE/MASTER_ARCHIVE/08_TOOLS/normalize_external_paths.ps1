[CmdletBinding()]
param(
    [string]$ManifestPath = 'C:\Users\PlayNexus\investigation-master-archive\MASTER_ARCHIVE\11_ARCHIVE_MIGRATION\migration_manifest.csv'
)

$ErrorActionPreference = 'Stop'
$manifest = @(Import-Csv -LiteralPath $ManifestPath)
$external = @($manifest | Where-Object { $_.source_type -eq 'external Downloads candidate' })
$counter = 0
foreach ($row in $external) {
    $counter++
    if (-not $row.destination_path) { continue }
    $extension = [System.IO.Path]::GetExtension($row.source_path).ToLowerInvariant()
    $stem = [System.IO.Path]::GetFileNameWithoutExtension($row.source_path) -replace '[^A-Za-z0-9._-]', '_'
    if ($stem.Length -gt 58) { $stem = $stem.Substring(0, 58) }
    $newName = ('EXT-{0:d3}_{1}{2}' -f $counter, $stem, $extension)
    $newPath = Join-Path (Split-Path -Parent $row.destination_path) $newName
    if ($row.destination_path -ne $newPath) {
        if (-not (Test-Path -LiteralPath $row.destination_path)) { throw "Expected copied external file not found: $($row.destination_path)" }
        Move-Item -LiteralPath $row.destination_path -Destination $newPath -Force
        $row.destination_path = $newPath
        $row.notes = ($row.notes + ' Target filename normalized for Windows/Git path limits; original filename remains in source_path.')
    }
}
$manifest | Export-Csv -LiteralPath $ManifestPath -NoTypeInformation -Encoding UTF8
Write-Output ('Normalized external target paths: ' + $external.Count)
