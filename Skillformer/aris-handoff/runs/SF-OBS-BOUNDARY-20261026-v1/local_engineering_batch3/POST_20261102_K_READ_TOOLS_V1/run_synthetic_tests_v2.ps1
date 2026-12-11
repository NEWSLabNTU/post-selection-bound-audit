$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
$Test = Join-Path $Here 'test_k_read_tools_v2.py'

# Real CLI tests include full-scope capacity, both tool-generated inventories,
# D2/certificate grid mismatch and provenance/rule fault injection.
& python -m unittest -v $Test
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}
exit 0
