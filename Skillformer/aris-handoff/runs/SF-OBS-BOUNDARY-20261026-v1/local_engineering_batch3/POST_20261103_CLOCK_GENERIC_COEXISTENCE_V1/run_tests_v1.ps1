$ErrorActionPreference = 'Stop'
$clockTestPython = 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
& $clockTestPython -I -B (Join-Path $PSScriptRoot 'test_clock_generic_chain_v1.py')
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
