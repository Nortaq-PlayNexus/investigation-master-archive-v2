$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$ws = Split-Path -Parent (Split-Path -Parent $here)
$env:PYTHONPATH = $here + ';' + $env:PYTHONPATH
python -m visual_evidence.cli run-s017 $ws
