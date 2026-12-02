[CmdletBinding()]
param(
    [string]$TargetRoot = 'C:\Users\PlayNexus\investigation-master-archive\MASTER_ARCHIVE',
    [string]$RepositoryRoot = 'C:\Users\PlayNexus\investigation-master-archive',
    [string]$RepositorySlug = ''
)

$ErrorActionPreference = 'Continue'
$manifestPath = Join-Path $TargetRoot '11_ARCHIVE_MIGRATION\migration_manifest.csv'
$inventoryPath = Join-Path $TargetRoot '11_ARCHIVE_MIGRATION\discovery_inventory.csv'
$sourceRegisterPath = Join-Path $TargetRoot '03_REGISTERS\SOURCE_REGISTER.csv'
$resultsPath = Join-Path $TargetRoot '07_VALIDATION\VALIDATION_RESULTS.csv'
$summaryPath = Join-Path $TargetRoot '07_VALIDATION\VALIDATION_SUMMARY.md'
$manifest = Import-Csv -LiteralPath $manifestPath
$inventory = Import-Csv -LiteralPath $inventoryPath
$sourceRegister = Import-Csv -LiteralPath $sourceRegisterPath
$results = [System.Collections.Generic.List[object]]::new()

function Add-Result {
    param([string]$Gate, [string]$Status, [string]$Detail)
    $results.Add([pscustomobject]@{ gate = $Gate; status = $Status; detail = $Detail })
}

$copied = @($manifest | Where-Object { $_.status -eq 'copied and hash verified' })
$missingDest = [System.Collections.Generic.List[string]]::new()
$mismatchDest = [System.Collections.Generic.List[string]]::new()
foreach ($row in $copied) {
    if (-not (Test-Path -LiteralPath $row.destination_path)) {
        $missingDest.Add($row.destination_path)
        continue
    }
    try {
        $hash = (Get-FileHash -LiteralPath $row.destination_path -Algorithm SHA256 -ErrorAction Stop).Hash.ToLowerInvariant()
        if ($hash -ne $row.source_sha256) { $mismatchDest.Add($row.destination_path) }
    } catch { $mismatchDest.Add($row.destination_path + ' [hash error]') }
}
if ($missingDest.Count -eq 0 -and $mismatchDest.Count -eq 0) {
    Add-Result 'MIGRATION_COPIES' 'PASS' ('Verified destination hashes for ' + $copied.Count + ' copied records.')
} else {
    Add-Result 'MIGRATION_COPIES' 'FAIL' ('Missing destinations: ' + $missingDest.Count + '; hash mismatches/errors: ' + $mismatchDest.Count)
}

$sourceOnly = @($manifest | Where-Object { $_.status -eq 'preserved at source; inventory only' })
$missingSource = [System.Collections.Generic.List[string]]::new()
foreach ($row in $manifest) {
    if (-not (Test-Path -LiteralPath $row.source_path)) { $missingSource.Add($row.source_path) }
}
if ($missingSource.Count -eq 0) {
    Add-Result 'SOURCE_ORIGINALS' 'PASS' ('All ' + $manifest.Count + ' recorded source paths remain present.')
} else {
    Add-Result 'SOURCE_ORIGINALS' 'FAIL' ('Missing original source paths: ' + $missingSource.Count)
}

$required = @(
    '01_PHASES', '02_RAW_EVIDENCE', '03_REGISTERS', '04_REPORTS', '05_DASHBOARD', '06_SECURITY', '07_VALIDATION', '08_TOOLS', '09_ARCHIVE_MIGRATION', '10_CONFIG', '11_ARCHIVE_MIGRATION',
    'README.md', '05_DASHBOARD\index.html', '05_DASHBOARD\Open-Lake-Eildon-Archive.bat', '03_REGISTERS\PHASE_MASTER_REGISTER.csv', '03_REGISTERS\SOURCE_REGISTER.csv', '03_REGISTERS\EVIDENCE_REGISTER.csv', '03_REGISTERS\DUPLICATE_CONFLICT_REGISTER.csv', '03_REGISTERS\EXCLUSION_REGISTER.csv', '04_REPORTS\EXECUTIVE_SUMMARY.md', '06_SECURITY\SECURITY_AND_PRIVACY.md'
)
$missingRequired = @($required | Where-Object { -not (Test-Path -LiteralPath (Join-Path $TargetRoot $_)) })
if ($missingRequired.Count -eq 0) { Add-Result 'STRUCTURE' 'PASS' ('All ' + $required.Count + ' required archive paths exist.') }
else { Add-Result 'STRUCTURE' 'FAIL' ('Missing: ' + ($missingRequired -join '; ')) }

$registers = @('PHASE_MASTER_REGISTER.csv','SOURCE_REGISTER.csv','EVIDENCE_REGISTER.csv','DUPLICATE_CONFLICT_REGISTER.csv','EXCLUSION_REGISTER.csv')
$emptyRegisters = @($registers | Where-Object { (Get-Item -LiteralPath (Join-Path $TargetRoot ('03_REGISTERS\' + $_))).Length -eq 0 })
if ($emptyRegisters.Count -eq 0) { Add-Result 'REGISTERS' 'PASS' 'Required consolidated registers are non-empty.' }
else { Add-Result 'REGISTERS' 'FAIL' ('Empty registers: ' + ($emptyRegisters -join '; ')) }

$dashboardPath = Join-Path $TargetRoot '05_DASHBOARD\index.html'
$dashboard = Get-Content -LiteralPath $dashboardPath -Raw
$dashboardIssues = [System.Collections.Generic.List[string]]::new()
if ($dashboard -notmatch 'noindex,nofollow') { $dashboardIssues.Add('missing noindex marker') }
if ($dashboard -match '(?i)https?://') { $dashboardIssues.Add('external URL found') }
if ($dashboard -notmatch 'READ-ONLY VIEW') { $dashboardIssues.Add('missing read-only banner') }
if ($dashboardIssues.Count -eq 0) { Add-Result 'DASHBOARD_OFFLINE' 'PASS' 'Dashboard contains no external URL and includes local read-only controls.' }
else { Add-Result 'DASHBOARD_OFFLINE' 'FAIL' ($dashboardIssues -join '; ') }

$dashboardCoverageIssues = [System.Collections.Generic.List[string]]::new()
$dashboardDir = Split-Path -Parent $dashboardPath
$archiveDataMatch = [regex]::Match($dashboard, '<script id="archive-data" type="application/json">(.*?)</script>', [System.Text.RegularExpressions.RegexOptions]::Singleline)
$dashboardData = $null
if (-not $archiveDataMatch.Success) {
    $dashboardCoverageIssues.Add('embedded archive data block not found')
} else {
    try {
        $dashboardData = $archiveDataMatch.Groups[1].Value | ConvertFrom-Json -ErrorAction Stop
        if ($dashboardData.sources.Count -ne $manifest.Count) { $dashboardCoverageIssues.Add('embedded source count does not match migration manifest') }
        if ($dashboardData.metrics.unassignedSources -ne @($sourceRegister | Where-Object { $_.phase_or_area -eq 'UNASSIGNED' }).Count) { $dashboardCoverageIssues.Add('embedded unassigned-source count does not match source register') }
        if ($dashboardData.phase40.Count -ne 13) { $dashboardCoverageIssues.Add('current Phase 40 register set is incomplete') }
        if (-not $dashboardData.legacyEvidence) { $dashboardCoverageIssues.Add('legacy evidence register is not embedded') }
    } catch {
        $dashboardCoverageIssues.Add('embedded archive data is not valid JSON')
    }
}
$missingDashboardLinks = [System.Collections.Generic.List[string]]::new()
foreach ($match in [regex]::Matches($dashboard, 'href="([^"#]+)"')) {
    $href = [System.Net.WebUtility]::HtmlDecode($match.Groups[1].Value)
    if ($href -match '\$\{') { continue }
    if ($href -match '^(?i)(?:https?|data|javascript):') { continue }
    $target = Join-Path $dashboardDir ($href -replace '/', '\')
    if (-not (Test-Path -LiteralPath $target)) { $missingDashboardLinks.Add($href) }
}
if ($missingDashboardLinks.Count -gt 0) { $dashboardCoverageIssues.Add('missing local dashboard link targets: ' + $missingDashboardLinks.Count + ' [' + ($missingDashboardLinks -join ', ') + ']') }
if ($dashboardCoverageIssues.Count -eq 0) { Add-Result 'DASHBOARD_COVERAGE' 'PASS' 'Embedded register counts, current Phase 40 data, legacy evidence and local link targets are present.' }
else { Add-Result 'DASHBOARD_COVERAGE' 'FAIL' ($dashboardCoverageIssues -join '; ') }

$publicConfig = @(Get-ChildItem -LiteralPath $RepositoryRoot -File -Recurse -Force -ErrorAction SilentlyContinue | Where-Object { $_.Name -match '(?i)\.nojekyll|pages\.yml|public-release|release-manifest' })
if ($publicConfig.Count -eq 0) { Add-Result 'PUBLIC_PUBLISHING' 'PASS' 'No local Pages or release configuration found; remote visibility is checked separately.' }
else { Add-Result 'PUBLIC_PUBLISHING' 'FAIL' ('Potential public publishing files: ' + (($publicConfig | ForEach-Object { $_.FullName }) -join '; ')) }

function Get-GitHubRepositorySlug {
    param([string]$Root)
    $remoteUrl = (& git -C $Root remote get-url origin 2>$null | Select-Object -First 1)
    if ([string]::IsNullOrWhiteSpace($remoteUrl)) { return $null }
    if ($remoteUrl.Trim() -match '(?i)github\.com[/:](?<slug>[^/\s:]+/[^/\s]+?)(?:\.git)?$') {
        return $matches.slug
    }
    return $null
}

$remoteSlug = $RepositorySlug.Trim()
if ([string]::IsNullOrWhiteSpace($remoteSlug)) { $remoteSlug = Get-GitHubRepositorySlug -Root $RepositoryRoot }
if ([string]::IsNullOrWhiteSpace($remoteSlug)) {
    Add-Result 'REMOTE_VISIBILITY' 'WARN' 'GitHub repository visibility was not checked: no GitHub origin or repository slug was supplied.'
} elseif (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
    Add-Result 'REMOTE_VISIBILITY' 'WARN' ('GitHub repository visibility was not checked for ' + $remoteSlug + ': the gh CLI is unavailable.')
} else {
    try {
        $remoteJson = (& gh api ('repos/' + $remoteSlug) --jq '{private,visibility,has_pages}' 2>$null | Out-String).Trim()
        if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace($remoteJson)) { throw 'GitHub API request failed.' }
        $remote = $remoteJson | ConvertFrom-Json -ErrorAction Stop
        if ($remote.private -eq $true -and $remote.visibility -eq 'private' -and $remote.has_pages -eq $false) {
            Add-Result 'REMOTE_VISIBILITY' 'PASS' ('GitHub repository ' + $remoteSlug + ' is private and GitHub Pages is disabled.')
        } else {
            Add-Result 'REMOTE_VISIBILITY' 'FAIL' ('GitHub repository ' + $remoteSlug + ' is not in the required private/no-Pages state: private=' + $remote.private + '; visibility=' + $remote.visibility + '; has_pages=' + $remote.has_pages + '.')
        }
    } catch {
        Add-Result 'REMOTE_VISIBILITY' 'WARN' ('GitHub repository visibility could not be verified for ' + $remoteSlug + ': ' + $_.Exception.Message)
    }
}

$exclusionPath = Join-Path $TargetRoot '03_REGISTERS\EXCLUSION_REGISTER.csv'
$exclusionCount = @((Import-Csv -LiteralPath $exclusionPath)).Count
if ($sourceOnly.Count -eq 5 -and $exclusionCount -gt 0) {
    Add-Result 'EXCLUSION_TRANSPARENCY' 'PASS' ('Five source-only archive containers and ' + $exclusionCount + ' first-pass exclusions are recorded.')
} else {
    Add-Result 'EXCLUSION_TRANSPARENCY' 'FAIL' ('Source-only containers: ' + $sourceOnly.Count + '; exclusions: ' + $exclusionCount)
}

$knownHashErrors = @($inventory | Where-Object { $_.hash_status -ne 'hashed' })
if ($knownHashErrors.Count -eq 1) { Add-Result 'KNOWN_DISCOVERY_LIMITATION' 'WARN' 'One locked unrelated Documents database remains unhashed and is recorded in the discovery inventory.' }
elseif ($knownHashErrors.Count -eq 0) { Add-Result 'KNOWN_DISCOVERY_LIMITATION' 'PASS' 'No discovery hash errors recorded.' }
else { Add-Result 'KNOWN_DISCOVERY_LIMITATION' 'WARN' ('Discovery hash/read errors recorded: ' + $knownHashErrors.Count) }

$overall = if (@($results | Where-Object { $_.status -eq 'FAIL' }).Count -eq 0) { 'PASS_WITH_WARNINGS' } else { 'FAIL' }
$results | Export-Csv -LiteralPath $resultsPath -NoTypeInformation -Encoding UTF8
$lines = [System.Collections.Generic.List[string]]::new()
$lines.Add('# Validation Summary')
$lines.Add('')
$lines.Add(('**Overall:** ' + $overall))
$lines.Add('')
$lines.Add('| Gate | Status | Detail |')
$lines.Add('| --- | --- | --- |')
foreach ($result in $results) { $lines.Add(('| ' + $result.gate + ' | ' + $result.status + ' | ' + ($result.detail -replace '\|', '\\|') + ' |')) }
$lines.Add('')
$lines.Add(('Copied records rechecked: ' + $copied.Count))
$lines.Add(('Source-only records: ' + $sourceOnly.Count))
$lines.Add(('Discovery inventory rows: ' + $inventory.Count))
$lines.Add('')
$lines.Add('A WARN status is an explicit limitation and does not silently pass as a clean result. No source file is deleted or modified by this validation script.')
$lines -join [Environment]::NewLine | Set-Content -LiteralPath $summaryPath -Encoding UTF8
Write-Output ('Overall: ' + $overall)
Write-Output ('Results: ' + $resultsPath)
