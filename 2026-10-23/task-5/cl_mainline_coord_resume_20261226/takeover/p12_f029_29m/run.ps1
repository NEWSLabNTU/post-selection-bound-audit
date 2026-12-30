param([string]$Self)
$ErrorActionPreference = 'Stop'
$expected=[ordered]@{
    'run.ps1'=$Self
    'PLAN.md'='7bc054647a71dd5f1116ca26068d1729c9857ec6156195907f9e7b4a0912e628'
    'f029.py'='1cbc510b4dafeef45146ddb0c8e95be69d228bb5d86a25155379e7acc17bb7b9'
    'verify29.py'='1942021c935b9b058ba5d0ccb68e0ef6c11910e6d20fff1e94065a545887d60c'
}
function Confirm-P12LocalSources {
    foreach ($item in $expected.GetEnumerator()) {
        $seen=(Get-FileHash -LiteralPath (Join-Path $PSScriptRoot $item.Key)).Hash.ToLowerInvariant()
        "$($item.Key) observed=$seen expected=$($item.Value)"
        if ($seen -cne $item.Value) { throw 'source pin' }
    }
}
$dest=Join-Path $PSScriptRoot 'records\first.txt'
if (Test-Path -LiteralPath $dest) {throw 'existing record'}
Get-Date -Format o
Confirm-P12LocalSources
try {
    python -IB -X utf8 -u "$PSScriptRoot\verify29.py" *> $dest
    $status=$LASTEXITCODE
    "rc observed=$status expected=0"
    exit $status
} finally {
    Confirm-P12LocalSources
    Get-Date -Format o
}

