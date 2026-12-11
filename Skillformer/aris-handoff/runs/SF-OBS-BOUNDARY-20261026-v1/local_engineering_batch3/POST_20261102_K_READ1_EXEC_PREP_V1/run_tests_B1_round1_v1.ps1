$ErrorActionPreference = 'Stop'
$TaskPython = 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
& $TaskPython -I -B (Join-Path $PSScriptRoot 'test_read1_B1_real_report_v1.py')
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $TaskPython -I -B (Join-Path $PSScriptRoot 'test_k_read1_execution_v3.py')
exit $LASTEXITCODE
