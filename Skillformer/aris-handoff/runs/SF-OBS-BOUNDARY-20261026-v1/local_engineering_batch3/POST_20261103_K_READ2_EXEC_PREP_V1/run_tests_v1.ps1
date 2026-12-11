param([string]$EvidenceDirectory)
$ErrorActionPreference = 'Stop'
if (-not $EvidenceDirectory) {
    $EvidenceDirectory = Join-Path (Split-Path $PSScriptRoot -Parent) 'test-evidence/KR2_SHELL_A1'
}
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B (Join-Path $PSScriptRoot 'test_read2_execution_v1.py') --out $EvidenceDirectory
exit $LASTEXITCODE
