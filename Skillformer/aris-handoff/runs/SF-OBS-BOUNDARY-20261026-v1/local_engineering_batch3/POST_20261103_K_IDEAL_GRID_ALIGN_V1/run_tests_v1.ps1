param([string]$EvidenceDirectory)
$ErrorActionPreference = 'Stop'
if (-not $EvidenceDirectory) {
    $EvidenceDirectory = Join-Path (Split-Path $PSScriptRoot -Parent) 'test-evidence/KG1_20261103_SHELL_A1'
}
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B (Join-Path $PSScriptRoot 'test_ideal_grid_align_v1.py') --evidence-dir $EvidenceDirectory
exit $LASTEXITCODE
