$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
$Test = Join-Path $Here 'test_k_read_tools_v1.py'

# The unittest suite invokes the real CLI entry points.  Its negative cases
# inject a DB identity fault, an accepted-receipt SHA fault, an uncovered D2
# grid, and an invalid adapter provenance/rule combination.
& python -m unittest -v $Test
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}
exit 0
