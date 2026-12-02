[CmdletBinding()]
param(
    [string]$TargetRoot = 'C:\Users\PlayNexus\investigation-master-archive\MASTER_ARCHIVE',
    [string]$TemplatePath = ''
)

$sourceScript = Join-Path $PSScriptRoot '..\..\tools\archive_audit\build_dashboard.ps1'
if (-not (Test-Path -LiteralPath $sourceScript)) { throw "Repository dashboard builder not found: $sourceScript" }

$arguments = @{ TargetRoot = $TargetRoot }
if (-not [string]::IsNullOrWhiteSpace($TemplatePath)) { $arguments.TemplatePath = $TemplatePath }
& $sourceScript @arguments
