$ErrorActionPreference='Stop'
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B (Join-Path $PSScriptRoot 'test_a4_remote_entries_v1.py')
exit $LASTEXITCODE
