param([string]$Self)
$ErrorActionPreference = 'Stop'
$expected=[ordered]@{
    'run_full.ps1'=$Self
    'PLAN_FULL.md'='fbf7be3ae3590351766739fba691aa316246e745aa5f07c6f1e512dfb5f77264'
    'job29.py'='ad357aa3aca1300cb1f5c6ff0367b5eb37280b00aff386a7280ec14a456a01fc'
    'full29.py'='c2c9b6183e12ff93aaa2c27c29d7dbba365809a1b269f73e673b5c49e4131b3a'
}
function Confirm-P12JobFiles {
    foreach ($item in $expected.GetEnumerator()) {
        $seen=(Get-FileHash -LiteralPath (Join-Path $PSScriptRoot $item.Key)).Hash.ToLowerInvariant()
        "$($item.Key) observed=$seen expected=$($item.Value)"
        if ($seen -cne $item.Value) { throw 'source pin' }
    }
}
$dest=Join-Path $PSScriptRoot 'records\full.txt'
if (Test-Path -LiteralPath $dest) {throw 'existing record'}
Get-Date -Format o
Confirm-P12JobFiles
try {
    python -IB -X utf8 -u "$PSScriptRoot\full29.py" *> $dest
    $status=$LASTEXITCODE
    "rc observed=$status expected=0"
    exit $status
} finally {
    Confirm-P12JobFiles
    Get-Date -Format o
}

