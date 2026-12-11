$ErrorActionPreference = 'Stop'
$python = 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
& $python -I -B (Join-Path $PSScriptRoot 'test_k_select_execution_v3.py')
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
