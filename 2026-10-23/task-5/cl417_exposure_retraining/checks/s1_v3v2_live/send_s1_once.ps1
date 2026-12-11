param(
    [Parameter(Mandatory)][ValidateRange(1,100)][int]$Invocation,
    [Parameter(Mandatory)][ValidateRange(0,100)][int]$ExpectedPriorReceipts,
    [Parameter(Mandatory)][string]$ExpectedPlanSha
)

$ErrorActionPreference = 'Stop'
$root = (Get-Item -LiteralPath $PSScriptRoot).Parent.Parent.Parent.FullName
$dispatch = Join-Path $root 'DISPATCH_CL417_S1_CATCHUP_AND_CONTINUATION.md'
$claims = Join-Path $root 'CLAIMS_DISPATCH_CL417_S1_CATCHUP_AND_CONTINUATION.txt'
$comparer = Join-Path $root 'cl417_exposure_retraining/checks/20261123_cl612/script/cmp_v3v2_cl612_241.sh'
$judge = Join-Path $root 'cl417_exposure_retraining/checks/20261123_cl612/compare/judge_v3v2_cl612_r2.py'
$wrapper = Join-Path $root 'cl131_post_seed2_tools/phase_b/ssh_log.py'
$plan = Join-Path $PSScriptRoot 'ACCEPTANCE_PLAN.md'
$index = Join-Path (Split-Path -Parent $wrapper) 'ssh_log/index.jsonl'
$targetHost = '10.4.42.241'
$sha = 'b90a447ee9423950f56d1559e846156ca139d208bafcb87b54e38ebd71667393'
$pins = [ordered]@{
    $dispatch = '6525fba8a04e68d9187fd84f8ef0135e4cfa42d11e5001d17b793f82089f9ac5'
    $claims = 'a011c365b4170328a7c94c0d34651ef85e64df89508a0d96ff8e5da1335e6f5d'
    $comparer = $sha
    $judge = 'f7f0c372f88d63c74b432bfdaec25d38f17852ad1bdbc0c5e481318a7d747196'
    $wrapper = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
    $plan = $ExpectedPlanSha
}
foreach ($file in $pins.Keys) {
    $observed = (Get-FileHash -Algorithm SHA256 -LiteralPath $file).Hash.ToLowerInvariant()
    if ($observed -ne $pins[$file]) { throw "Pin mismatch on $file, observed $observed" }
}
if ((Get-Content -Encoding UTF8 -LiteralPath $claims -Tail 1) -ne 'RESULT: PASS') { throw 'Missing PASS' }
function Get-Matches {
    @(Select-String -LiteralPath $index -SimpleMatch $sha | ForEach-Object {
        $row = $_.Line | ConvertFrom-Json
        if ($row.host -eq $targetHost -and $row.request_sha256 -eq $sha) { $row }
    })
}
if ((@(Get-Matches)).Count -ne $ExpectedPriorReceipts) { throw 'Prior exact receipts changed, reconcile before a send' }
$record = Join-Path $PSScriptRoot ('records/invocation_{0:0000}' -f $Invocation)
if (Test-Path -LiteralPath $record) { throw 'Invocation already reserved, reconcile without resending' }
if ($Invocation -gt 1) {
    $previous = Join-Path $PSScriptRoot ('records/invocation_{0:0000}/logged_receipt.json' -f ($Invocation - 1))
    if (!(Test-Path -LiteralPath $previous -PathType Leaf)) { throw 'Prior invocation lacks completed log reconciliation' }
}
New-Item -ItemType Directory -Path $record | Out-Null
$started = [ordered]@{
    invocation = $Invocation
    local_before_wrapper_taipei = [DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o')
    host = $targetHost
    v3 = 'cl417-mx-s20261007-v3'
    v2 = 'cl417-mx-s20261007-v2'
    expected_prior_receipts = $ExpectedPriorReceipts
    timeout_s = 3000
    pins = $pins
}
$started | ConvertTo-Json -Depth 4 | Set-Content -Encoding utf8 -LiteralPath (Join-Path $record 'reserved_before_wrapper.json')
$started | ConvertTo-Json -Depth 4
$env:PYTHONIOENCODING = 'utf-8'
python -B $wrapper $targetHost --script $comparer --timeout 3000
$wrapperReturn = $LASTEXITCODE
$after = @(Get-Matches)
if ($after.Count -ne $ExpectedPriorReceipts + 1) {
    throw "Invocation remains unresolved. Wrapper returned $wrapperReturn with $($after.Count) exact receipts. No retry."
}
$remote = $after[-1]
$dir = Join-Path (Split-Path -Parent $index) ('{0:0000}_{1}' -f $remote.n,$targetHost)
foreach ($file in @('meta.json','stdout.txt','stderr.txt')) {
    Copy-Item -LiteralPath (Join-Path $dir $file) -Destination (Join-Path $record $file)
}
$completion = [ordered]@{ wrapper_return = $wrapperReturn; raw_log = $dir; receipt = $remote }
$completion | ConvertTo-Json -Depth 5 | Set-Content -Encoding utf8 -LiteralPath (Join-Path $record 'logged_receipt.json')
$completion | ConvertTo-Json -Depth 5
