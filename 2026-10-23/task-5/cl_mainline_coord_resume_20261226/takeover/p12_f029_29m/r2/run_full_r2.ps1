param([string]$Self)
$ErrorActionPreference = 'Stop'
$expected=[ordered]@{
    'run_full_r2.ps1'=$Self
    '..\PLAN_FULL.md'='fbf7be3ae3590351766739fba691aa316246e745aa5f07c6f1e512dfb5f77264'
    'job29r2.py'='a89ac8a4119869e1bea592762c6433ada5a44c35d1f0972c490b504889e0d5e6'
    'full29r2.py'='250b5f5acd84b494977780b8842d4ba2d1541a70f73f8180c82d227564decfb5'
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
    python -IB -X utf8 -u "$PSScriptRoot\full29r2.py" *> $dest
    $status=$LASTEXITCODE
    "rc observed=$status expected=0"
    exit $status
} finally {
    Confirm-P12JobFiles
    Get-Date -Format o
}

