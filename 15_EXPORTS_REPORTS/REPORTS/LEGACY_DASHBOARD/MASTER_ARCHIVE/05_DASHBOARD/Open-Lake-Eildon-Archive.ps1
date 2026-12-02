$dashboard = Join-Path $PSScriptRoot 'index.html'
if (-not (Test-Path -LiteralPath $dashboard)) { throw "Dashboard not found: $dashboard" }
Start-Process -FilePath $dashboard
