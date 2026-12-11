param(
    [Parameter(Mandatory)][ValidateRange(1,100)][int]$Invocation,
    [Parameter(Mandatory)][ValidateRange(0,100)][int]$PriorCursor
)

$ErrorActionPreference = 'Stop'
$root = (Get-Item -LiteralPath $PSScriptRoot).Parent.Parent.Parent.FullName
$judge = Join-Path $root 'cl417_exposure_retraining/checks/20261123_cl612/compare/judge_v3v2_cl612_r2.py'
$reconcile = Join-Path $PSScriptRoot 'reconcile_s1.py'
$d = Join-Path $PSScriptRoot ('records/invocation_{0:0000}' -f $Invocation)
$judgeSha = 'f7f0c372f88d63c74b432bfdaec25d38f17852ad1bdbc0c5e481318a7d747196'
$reconcileSha = 'bf9868bfc68c957c4ef4dda5dd6afc98ef4791ed6ce8491fbbe66c6c21b00af4'
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $judge).Hash -ne $judgeSha -or
    (Get-FileHash -Algorithm SHA256 -LiteralPath $reconcile).Hash -ne $reconcileSha) {
    throw 'Judge or reconciler pin drift'
}
foreach ($name in @('judge_stdout.txt','judge_receipt.json','coverage.json','coverage_stdout.txt')) {
    if (Test-Path -LiteralPath (Join-Path $d $name)) { throw "Prior local output exists: $name" }
}
$meta = Get-Content -Raw -Encoding UTF8 -LiteralPath (Join-Path $d 'meta.json') | ConvertFrom-Json
foreach ($name in @('stdout','stderr')) {
    $expected = $meta."${name}_sha256"
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $d "$name.txt")).Hash -ne $expected) {
        throw "Raw $name digest mismatch"
    }
}
python -I -B $judge (Join-Path $d 'stdout.txt') 2>&1 | Tee-Object -FilePath (Join-Path $d 'judge_stdout.txt')
$judgeRc = $LASTEXITCODE
[ordered]@{
    judge_rc = $judgeRc
    judge_sha256 = $judgeSha
    stdout_sha256 = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $d 'judge_stdout.txt')).Hash.ToLowerInvariant()
} | ConvertTo-Json | Set-Content -Encoding utf8 -LiteralPath (Join-Path $d 'judge_receipt.json')
Write-Output "JUDGE_RC=$judgeRc"
python -I -B $reconcile $Invocation --prior-cursor $PriorCursor 2>&1 |
    Tee-Object -FilePath (Join-Path $d 'coverage_stdout.txt')
exit $LASTEXITCODE
