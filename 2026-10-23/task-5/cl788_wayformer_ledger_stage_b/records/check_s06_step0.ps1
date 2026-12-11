param(
    [Parameter(Mandatory = $true)]
    [string]$ExpectedSha
)

$ErrorActionPreference = 'Stop'
$task = Split-Path -Parent $PSScriptRoot
$dispatch = Join-Path $task 'SUPPLEMENT_06_CL788_RANK_RATES_r4.md'
$receipt = Join-Path $task 'CLAIMS_SUPPLEMENT_06_CL788_RANK_RATES_r4.txt'

$lines = @(Get-Content -LiteralPath $receipt -Encoding utf8)
$digestLine = 'draft sha256 after fill: ' + $ExpectedSha
if ($lines.Count -lt 2 -or $lines[-1] -cne 'RESULT: PASS' -or $lines[1] -cne $digestLine) {
    throw 'The sibling CLAIMS receipt does not give PASS for the received digest'
}
Write-Output $lines[1]
Write-Output $lines[-1]

$observed = (Get-FileHash -LiteralPath $dispatch -Algorithm SHA256).Hash.ToLowerInvariant()
Write-Output ('received file SHA-256 observed=' + $observed + ' expected=' + $ExpectedSha)
if ($observed -cne $ExpectedSha) {
    throw 'Received dispatch digest differs from the digest supplied by the owner'
}
Write-Output 'SUPPLEMENT_06_STEP0_BYTES_PASS'
Get-Content -LiteralPath $dispatch -Encoding utf8
