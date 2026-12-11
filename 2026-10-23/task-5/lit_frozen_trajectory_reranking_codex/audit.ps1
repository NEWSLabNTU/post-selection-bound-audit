param([switch]$Preflight)
$ErrorActionPreference = 'Stop'
$task = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $task
function Compare-Value($name, $observed, $expected) {
    Write-Output "$name | observed=$observed | expected=$expected"
    if ($observed -ne $expected) { throw "Check failed: $name" }
}
$dispatch = 'DISPATCH_FROZEN_TRAJECTORY_RERANKING_REVIEW.md'
$receipt = 'CLAIMS_DISPATCH_FROZEN_TRAJECTORY_RERANKING_REVIEW.txt'
$expected = '8daaf966c839cbe44352802f5f7528c0b4f5aff26da0fc0dcd966580b9aba235'
Compare-Value 'Dispatch digest' (Get-FileHash -LiteralPath $dispatch).Hash.ToLowerInvariant() $expected
$receiptLines = Get-Content -LiteralPath $receipt | Where-Object { $_.Trim() }
Compare-Value 'Receipt last substantive line' $receiptLines[-1] 'RESULT: PASS'
Compare-Value 'Receipt bound digest' (($receiptLines | Select-String '^draft sha256 after fill: (\w+)$').Matches[0].Groups[1].Value) $expected
$dispatchText = Get-Content -LiteralPath $dispatch -Raw
foreach ($id in 'C01','C02','C03') {
    $binding = [regex]::Match($dispatchText, "(?m)^$id \| sha \| ([^|]+) \| ([0-9a-f]{64})")
    Compare-Value $id (Get-FileHash -LiteralPath $binding.Groups[1].Value.Trim()).Hash.ToLowerInvariant() $binding.Groups[2].Value
}
if ($Preflight) { return }
$report = Get-Content -Raw -LiteralPath "$PSScriptRoot/REVIEW.md"
$log = Get-Content -Raw -LiteralPath "$PSScriptRoot/SEARCH_LOG.md"
$matrix = Get-Content -Raw -LiteralPath "$PSScriptRoot/EVIDENCE_MATRIX.md"
foreach ($heading in 'Q1','Q2','Q3','Q4','Manuscript wording','Open evidence gaps','Step 0','Acceptance plan','Premises') {
    Compare-Value "Report section $heading" ($report -match "(?m)^#{1,3} $heading") $true
}
Compare-Value 'Three manuscript sentences' ([regex]::Matches($report,'(?m)^\d\. “').Count) 3
foreach ($field in 'Target/data','Frozen components','Candidates','Information/labels','Cost','Metric/contrast','Primary locator') {
    Compare-Value "Evidence field $field" ($matrix.Contains($field)) $true
}
foreach ($field in 'Queries','Citation tracing','Exclusions') {
    Compare-Value "Search log section $field" ($log -match "(?m)^#{1,3} $field") $true
}
Compare-Value 'Report ends with a claims block' ($report -match '(?s)```claims\s+.+?\s+```\s*$') $true
Compare-Value 'Audit script digest matches pre-search record' (Get-FileHash -LiteralPath $PSCommandPath).Hash.ToLowerInvariant() ((Get-Content -LiteralPath "$PSScriptRoot/records/PRE_SEARCH_SHA256.txt" | Select-String 'audit.ps1 ([0-9a-f]{64})').Matches[0].Groups[1].Value)
'PASS'
