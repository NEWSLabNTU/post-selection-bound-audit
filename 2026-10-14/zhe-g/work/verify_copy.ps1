param([switch]$SaveInitial)
$ErrorActionPreference = 'Stop'
$taskRoot = (Resolve-Path -LiteralPath 'C:\Users\12254\Documents\Codex\2026-10-14\zhe-g\outputs\h_run_v1').Path
$taskManifest = Join-Path $taskRoot 'SHA256SUMS_ALL.txt'
$taskEntries = @(Get-Content -LiteralPath $taskManifest)
$taskFailures = @()
$taskChecked = 0
foreach ($taskLine in $taskEntries) {
    if ($taskLine -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Invalid SHA256 entry' }
    $taskExpected = $Matches[1]
    $taskRelative = $Matches[2]
    $taskFile = [IO.Path]::GetFullPath((Join-Path $taskRoot $taskRelative))
    if (-not $taskFile.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Path escapes output directory' }
    if (-not (Test-Path -LiteralPath $taskFile -PathType Leaf)) { $taskFailures += [pscustomobject]@{path=$taskRelative;reason='missing'}; continue }
    $taskActual = (Get-FileHash -Algorithm SHA256 -LiteralPath $taskFile).Hash.ToLowerInvariant()
    if ($taskActual -ne $taskExpected) { $taskFailures += [pscustomobject]@{path=$taskRelative;expected=$taskExpected;actual=$taskActual} }
    $taskChecked++
}
$taskResult = [ordered]@{
    verified_utc = [DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ssZ')
    local_root = $taskRoot
    remote_root = '/root/autodl-tmp/h_run_v1'
    manifest_sha256 = (Get-FileHash -Algorithm SHA256 -LiteralPath $taskManifest).Hash.ToLowerInvariant()
    listed_files = $taskEntries.Count
    checked_files = $taskChecked
    all_match = ($taskFailures.Count -eq 0 -and $taskChecked -eq $taskEntries.Count)
    failures = @($taskFailures)
}
if ($SaveInitial) {
    if ($taskEntries.Count -ne 161) { throw 'Initial manifest count differs from 161' }
    $taskTransfer = Join-Path $taskRoot 'transfer'
    New-Item -ItemType Directory -Path $taskTransfer -Force | Out-Null
    $taskResult | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $taskTransfer 'initial_copy_verification.json') -Encoding utf8NoBOM
}
$taskResult | ConvertTo-Json -Depth 8
if (-not $taskResult.all_match) { throw 'Copy verification failed' }
