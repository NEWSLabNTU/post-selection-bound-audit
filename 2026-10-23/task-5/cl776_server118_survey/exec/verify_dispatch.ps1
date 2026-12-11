param(
    [Parameter(Mandatory)] [string] $ExpectedDispatchSha
)

$ErrorActionPreference = 'Stop'
$survey = Split-Path -Parent $PSScriptRoot
$workspace = Split-Path -Parent $survey
$dispatch = Join-Path $survey 'DISPATCH_CL776_SERVER118_LABDRIVE_READONLY_SURVEY.md'
$receipt = Join-Path $survey 'CLAIMS_DISPATCH_CL776_SERVER118_LABDRIVE_READONLY_SURVEY_2.txt'
$observed = (Get-FileHash -Algorithm SHA256 -LiteralPath $dispatch).Hash.ToLowerInvariant()
"OBSERVED_AT=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))"
"DISPATCH=$dispatch expected=$ExpectedDispatchSha observed=$observed"
if ($observed -cne $ExpectedDispatchSha) { throw 'Dispatch SHA-256 mismatch' }

$receiptLines = @(Get-Content -LiteralPath $receipt -Encoding UTF8 | Where-Object { $_.Trim() })
$receiptHashLine = @($receiptLines | Where-Object { $_ -match '^draft sha256 after fill: ' })
$expectedReceiptHashLine = "draft sha256 after fill: $observed"
"RECEIPT=$receipt expected='$expectedReceiptHashLine' observed='$receiptHashLine'"
"RECEIPT_STATUS expected='RESULT: PASS' observed='$($receiptLines[-1])'"
if ($receiptHashLine.Count -ne 1 -or $receiptHashLine[0] -cne $expectedReceiptHashLine -or $receiptLines[-1] -cne 'RESULT: PASS') {
    throw 'Receipt does not pass for these dispatch bytes'
}

$passed = 0
$deferred = 0
$failed = 0
foreach ($claim in (Get-Content -LiteralPath $dispatch -Encoding UTF8 | Where-Object { $_ -match '^C[0-9]{2} \|' })) {
    $fields = $claim -split ' \| '
    $name, $kind, $target = $fields[0..2]
    if ($kind -eq 'server') {
        "$name DEFERRED target='$target' expected='$($fields[3])' observed=NOT_YET_CHECKED"
        $deferred++
        continue
    }
    if ($target -cnotmatch '^T5\\' -or ($target -split '\\') -contains '..') { throw "Invalid claim path for $name" }
    $file = Join-Path $workspace ($target.Substring(3))
    if (-not (Test-Path -LiteralPath $file -PathType Leaf)) {
        "$name MISSING expected='$file' observed=ABSENT"
        $failed++
        continue
    }
    if ($kind -eq 'sha') {
        $expected = $fields[3]
        $value = (Get-FileHash -Algorithm SHA256 -LiteralPath $file).Hash.ToLowerInvariant()
        $match = $value -ceq $expected
    } elseif ($kind -eq 'line' -and $fields[4] -cmatch '^contains "(.*)"$') {
        $expected = $Matches[1]
        $line = [int] $fields[3]
        $value = Get-Content -LiteralPath $file -Encoding UTF8 -TotalCount $line | Select-Object -Last 1
        $match = $null -ne $value -and $value.Contains($expected)
        $file = "${file}:$line"
    } else {
        throw "Unsupported claim $name"
    }
    "$name MATCH=$match evidence='$file' expected='$expected' observed='$value'"
    if ($match) { $passed++ } else { $failed++ }
}

"CLAIMS expected='13 matched, 1 deferred, 0 failed' observed='$passed matched, $deferred deferred, $failed failed'"
if ($passed -ne 13 -or $deferred -ne 1 -or $failed -ne 0) { throw 'Local claims check failed' }
