$ErrorActionPreference = 'Stop'
$old = Join-Path $PSScriptRoot '..\supp11_20261201'
$launch = Get-Content -LiteralPath (Join-Path $old 'nuplan_r3_launch.json') -Raw | ConvertFrom-Json
$controller = (Resolve-Path -LiteralPath (Join-Path $old 'relay_pc_r3.py')).Path
if ($launch.controller_sha256 -ne '97524eac8ebb7df94d6249691ad1d00a28e1901a00f1c12252485a82441db55b' -or
    (Get-FileHash -LiteralPath $controller).Hash.ToLowerInvariant() -ne $launch.controller_sha256) { throw 'Unrecognized controller' }
$running = Get-CimInstance Win32_Process -Filter "ProcessId=$($launch.pid)" -ErrorAction Stop
if ($null -eq $running) { throw 'Old controller is absent. Check its terminal state before proceeding.' }
$expectedArgs = ' -B "' + $controller + '"'
if (-not $running.CommandLine.EndsWith($expectedArgs, [StringComparison]::OrdinalIgnoreCase)) { throw 'Old controller command changed' }
$process = Get-Process -Id $launch.pid -ErrorAction Stop
if ([Math]::Abs(($process.StartTime.ToUniversalTime() - ([DateTimeOffset]::Parse($launch.started)).UtcDateTime).TotalSeconds) -gt 10) { throw 'Old controller startup identity changed' }
$last = Get-Content -LiteralPath (Join-Path $old 'relay_resume_r3_events.jsonl') -Tail 1 | ConvertFrom-Json
$age = ([DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds() / 1000.0) - $last.time
if ($last.event -ne 'batch_verified' -or $age -lt 0 -or $age -ge 90) { throw 'Wait for the next verified batch boundary' }
# Get-Process carries the already verified process identity. There is a 30 s margin inside the bound 120 s inter-batch sleep.
Stop-Process -InputObject $process -ErrorAction Stop
if (-not $process.WaitForExit(5000)) { throw 'Old controller did not exit' }
[ordered]@{ pid=$launch.pid; stopped=(Get-Date).ToString('o'); last_verified_batch=$last.batch; receipt_age_seconds=$age } | ConvertTo-Json -Compress
