$ErrorActionPreference = 'Stop'
$caseDir = 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision09_cl558_retry'
$recordDir = Join-Path $caseDir 'records'
$scriptSha = (Get-FileHash -LiteralPath $PSCommandPath -Algorithm SHA256).Hash
function Save-NewRecord($Name, $Value) {
    $bytes = [Text.Encoding]::UTF8.GetBytes(($Value | ConvertTo-Json -Depth 10) + "`n")
    $stream = [IO.File]::Open((Join-Path $recordDir $Name), [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::Read)
    try { $stream.Write($bytes, 0, $bytes.Length) } finally { $stream.Dispose() }
}
$targets = @(Get-CimInstance Win32_Process -Filter "Name = 'python.exe'" | Where-Object { $_.CommandLine -and $_.CommandLine.Contains($caseDir + '\run_cl558_sequence.py') })
$rows = @($targets | Select-Object ProcessId, ParentProcessId, ExecutablePath, CommandLine, CreationDate)
$children = @()
foreach ($target in $targets) {
    $children += @(Get-CimInstance Win32_Process -Filter ("ParentProcessId = " + $target.ProcessId) | Select-Object ProcessId, ParentProcessId, Name, CommandLine)
}
Save-NewRecord 'dispatcher_stop.before.json' @{ at = [DateTimeOffset]::Now.ToString('o'); script_sha256 = $scriptSha; targets = $rows; immediate_children = $children; reason = 'CL558 stop-after-tool-error: stop only this local sequential dispatcher, not its already-started child or any remote process' }
if ($targets.Count -gt 1) { throw 'Ambiguous local dispatcher; no process signalled' }
$stopped = @()
foreach ($target in $targets) {
    if ($target.ExecutablePath -ne 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe') { throw 'Executable identity differs; no process signalled' }
    Stop-Process -Id $target.ProcessId -ErrorAction Stop
    $stopped += $target.ProcessId
}
$remaining = @(Get-CimInstance Win32_Process -Filter "Name = 'python.exe'" | Where-Object { $_.CommandLine -and $_.CommandLine.Contains($caseDir + '\run_cl558_sequence.py') } | Select-Object ProcessId, CommandLine)
$afterSha = (Get-FileHash -LiteralPath $PSCommandPath -Algorithm SHA256).Hash
Save-NewRecord 'dispatcher_stop.after.json' @{ at = [DateTimeOffset]::Now.ToString('o'); script_sha256 = $afterSha; unchanged = ($scriptSha -eq $afterSha); stopped_local_pids = $stopped; remaining = $remaining; remote_signals = 0; child_signals = 0 }
@{ stopped_local_pids = $stopped; remaining = $remaining.Count; child_signals = 0; remote_signals = 0 } | ConvertTo-Json -Depth 5
