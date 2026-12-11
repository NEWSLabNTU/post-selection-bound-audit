$ErrorActionPreference = 'Stop'
$TaskPython = 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
& $TaskPython -I -B (Join-Path $PSScriptRoot 'test_k_read1_execution_v4.py')
exit $LASTEXITCODE
