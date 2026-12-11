$ErrorActionPreference = 'Stop'
$records = Join-Path $PSScriptRoot 'records'
$workspace = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$lastRead = Join-Path $records 'benchmark_read_only_r3_118.txt'
$logTail = @(Get-Content -LiteralPath $lastRead -Encoding UTF8 -Tail 42)
if ($logTail[-1] -cne 'SSH_EXIT=0') { throw 'r3 has no successful terminal SSH record' }
$terminalLine = $logTail | Where-Object { $_ -match '^\{"event":"benchmark_complete"' } | Select-Object -Last 1
$terminal = $terminalLine | ConvertFrom-Json -DateKind String
if ($terminal.status -cne 'PASS') { throw 'r3 has no validated completion event' }

$planFile = Join-Path $PSScriptRoot 'ACCEPTANCE_PLAN_CL815.md'
$checker = Join-Path $PSScriptRoot 'verify_measurements.py'
$planSha = (Get-FileHash -Algorithm SHA256 -LiteralPath $planFile).Hash.ToLowerInvariant()
$checkSha = (Get-FileHash -Algorithm SHA256 -LiteralPath $checker).Hash.ToLowerInvariant()
if ($planSha -cne '22ea71420c4e1b0c6b2b1ab94b0168b0b37218359154d7df62eff7113b606963' -or
    $checkSha -cne '8b58382bf75c380fe2fabf18bca20fbf1988e6c1e9be4c583aa96d58bea1f787') {
    throw 'Original acceptance plan or checker digest differs'
}
$outputFiles = @('readback_assembly_r2.txt','measurement_acceptance.txt','measurement_tables.md','codex_session_scan.txt','script_sha256_r2.tsv')
foreach ($name in $outputFiles) {
    if (Test-Path -LiteralPath (Join-Path $records $name)) { throw "Output exists: $name" }
}

$manifestPath = Join-Path $records 'script_sha256_r2.tsv'
$scripts = Get-ChildItem -LiteralPath $PSScriptRoot -File | Where-Object { $_.Extension -in @('.ps1','.py') } | Sort-Object Name
"SHA256`tSCRIPT" | Set-Content -LiteralPath $manifestPath -Encoding utf8
$scripts | Get-FileHash -Algorithm SHA256 | ForEach-Object { "{0}`t{1}" -f $_.Hash.ToLowerInvariant(), $_.Path } |
    Add-Content -LiteralPath $manifestPath -Encoding utf8

python -X utf8 -B (Join-Path $PSScriptRoot 'assemble_readback_r2.py') |
    Tee-Object -FilePath (Join-Path $records 'readback_assembly_r2.txt') | Select-Object -Last 4
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
$resultData = Join-Path $records 'results.json'
python -X utf8 -B $checker --log (Join-Path $records 'combined_acceptance_input.txt') --output $resultData |
    Tee-Object -FilePath (Join-Path $records 'measurement_acceptance.txt') | Select-Object -Last 6
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
python -X utf8 -B (Join-Path $PSScriptRoot 'render_measurement_tables_r2.py') $resultData (Join-Path $records 'retry_auxiliary.json') |
    Tee-Object -FilePath (Join-Path $records 'measurement_tables.md') | Out-Null
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

$sessionFolder = Join-Path $env:USERPROFILE '.codex\sessions\2026\11\29'
$logs = @(Get-ChildItem -LiteralPath $sessionFolder -File -Filter ('*' + $env:CODEX_THREAD_ID + '.jsonl'))
if ($logs.Count -ne 1) { throw 'Current Codex transcript is not uniquely bound' }
& (Join-Path $PSScriptRoot 'audit_cl815_session.ps1') -Transcript $logs[0].FullName |
    Tee-Object -FilePath (Join-Path $records 'codex_session_scan.txt') | Where-Object { $_ -match '^(SOURCE=|SCOPE |DESTRUCTIVE_REGEX)' }

python -X utf8 -B (Join-Path $PSScriptRoot 'write_delivery.py')
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

$dateStamp = ([DateTimeOffset]::Parse($terminal.time)).ToString('yyyyMMdd')
$report = Join-Path $PSScriptRoot ('DELIVERY_CL815_LABDRIVE_SPEED_' + $dateStamp + '.md')
$gate = Join-Path $workspace 'cl801_reviewer_tools_v5\commit_gate.py'
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $gate).Hash.ToLowerInvariant() -cne '755a908666bc260db8b5b671214490df46deae168bb4dd71fc0b791985360489') {
    throw 'Gate digest mismatch'
}
$env:T5_ROOT = $workspace
$reportSha = (Get-FileHash -Algorithm SHA256 -LiteralPath $report).Hash.ToLowerInvariant()
python -X utf8 -B $gate $report --expect-sha $reportSha
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

$claims = @(Get-ChildItem -LiteralPath $PSScriptRoot -File -Filter ('CLAIMS_DELIVERY_CL815_LABDRIVE_SPEED_' + $dateStamp + '*.txt') | ForEach-Object {
    $lines = @(Get-Content -LiteralPath $_.FullName -Encoding UTF8)
    if ($lines[-1] -ceq 'RESULT: PASS' -and $lines[1] -ceq ('draft sha256 after fill: ' + $reportSha)) { $_.FullName }
})
$currentSha = (Get-FileHash -Algorithm SHA256 -LiteralPath $report).Hash.ToLowerInvariant()
if ($claims.Count -ne 1 -or $currentSha -cne $reportSha) { throw 'Final report SHA/receipt readback mismatch' }
"DELIVERY_SHA256=$currentSha DELIVERY_BYTES=$((Get-Item -LiteralPath $report).Length) RECEIPT=$claims"
