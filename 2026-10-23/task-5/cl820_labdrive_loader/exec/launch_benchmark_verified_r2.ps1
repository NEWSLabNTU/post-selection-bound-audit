[CmdletBinding()]
param([Parameter(Mandatory)][ValidateSet('freeze','start')][string]$Stage)

$ErrorActionPreference = 'Stop'
$records = Join-Path $PSScriptRoot 'records'
$manifest = Join-Path $records 'benchmark_inputs.json'
$fixtureLog = Join-Path $records 'acceptance_preflight_r4.txt'
$names = @('benchmark_118.py', 'install_benchmark_118.py', 'run_benchmark.py',
           'check_acceptance_r4.py', 'ACCEPTANCE_PLAN_r4.md', 'receive_subset_118.py',
           'records/sample1024_bindings.json')
$digests = [ordered]@{}
foreach ($file in $names) {
    $digests[$file] = (Get-FileHash -LiteralPath (Join-Path $PSScriptRoot $file) -Algorithm SHA256).Hash.ToLowerInvariant()
}
$planText = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'ACCEPTANCE_PLAN_r4.md') -Raw
foreach ($file in @('benchmark_118.py', 'check_acceptance_r4.py', 'receive_subset_118.py')) {
    if (-not $planText.Contains("$file SHA-256 $($digests[$file])")) {
        throw "Acceptance plan binding differs for $file"
    }
}

if ($Stage -eq 'freeze') {
    if ((Test-Path -LiteralPath $manifest) -or (Test-Path -LiteralPath $fixtureLog)) {
        throw 'Benchmark freeze outputs already exist'
    }
    $fixtureArguments = @('--plan-sha', $digests['ACCEPTANCE_PLAN_r4.md'],
                          '--binding-sha', $digests['records/sample1024_bindings.json'])
    & python -B (Join-Path $PSScriptRoot 'check_acceptance_r4.py') fixtures @fixtureArguments *> $fixtureLog
    if ($LASTEXITCODE -ne 0 -or (Get-Content -LiteralPath $fixtureLog -Tail 1) -cne 'RESULT: PASS (fixtures)') {
        throw 'Acceptance fixtures did not pass'
    }
    [ordered]@{
        frozen_at = (Get-Date -Format o)
        hashes = $digests
        fixture_receipt_sha256 = (Get-FileHash -LiteralPath $fixtureLog).Hash.ToLowerInvariant()
    } | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $manifest -Encoding utf8
    Get-Content -LiteralPath $manifest
    return
}

$receipt = Get-Content -LiteralPath $manifest -Raw | ConvertFrom-Json -AsHashtable
foreach ($file in $names) {
    $actual = $digests[$file]
    $expected = $receipt.hashes[$file]
    [ordered]@{ path = $file; observed_sha256 = $actual; expected_sha256 = $expected; match = $actual -ceq $expected } |
        ConvertTo-Json -Compress
    if ($actual -cne $expected) {
        throw "Frozen benchmark input differs: $file"
    }
}
$actualFixtures = (Get-FileHash -LiteralPath $fixtureLog).Hash.ToLowerInvariant()
if ($actualFixtures -cne $receipt.fixture_receipt_sha256) {
    throw 'Frozen acceptance fixture receipt differs'
}

$roundArguments = @(
    '--benchmark-sha', $digests['benchmark_118.py'],
    '--bootstrap-sha', $digests['install_benchmark_118.py'],
    '--binding-sha', $digests['records/sample1024_bindings.json'],
    '--plan-sha', $digests['ACCEPTANCE_PLAN_r4.md']
)
& python -B (Join-Path $PSScriptRoot 'run_benchmark.py') @roundArguments
if ($LASTEXITCODE -ne 0) {
    throw "Benchmark exited $LASTEXITCODE"
}
