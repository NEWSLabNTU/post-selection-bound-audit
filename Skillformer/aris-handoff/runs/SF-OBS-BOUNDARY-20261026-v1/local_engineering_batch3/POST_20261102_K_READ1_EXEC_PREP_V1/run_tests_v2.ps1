$ErrorActionPreference = 'Stop'
$TaskPython = 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
$TaskTests = Join-Path $PSScriptRoot 'test_k_read1_execution_v2.py'
& $TaskPython -I -B $TaskTests
exit $LASTEXITCODE
