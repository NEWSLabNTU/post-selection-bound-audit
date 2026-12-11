$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$freeze = Join-Path $root '20261123_cl534/part5/poll4/frozen'
$run = Join-Path $freeze 'records/poll4_run_02'
$start = Join-Path $run 'START.txt'
$startText = Get-Content -Raw -LiteralPath $start
$recordedPid = [int]([regex]::Match($startText, '(?m)^pid=([1-9][0-9]*)').Groups[1].Value)
$snapshot = [ordered]@{
    observed_taipei = [DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o')
    record_directory = $run
    command_scope = 'Get-ChildItem -LiteralPath $run -File (immediate only); process query limited to the recorded PID or this run and poll4.py'
}
$names = @(Get-ChildItem -LiteralPath $run -File | ForEach-Object { $_.Name } | Sort-Object)
$ticks = @($names | Where-Object { $_ -match '^tick_[0-9]{5}\.txt$' })
$dones = @($names | Where-Object { $_ -match '^done_[0-9]{5}\.txt$' })
$latest = $dones | Where-Object { $ticks -contains ('tick_' + $_.Substring(5)) } | Select-Object -Last 1
$snapshot.latest_tick_name = $ticks | Select-Object -Last 1
$snapshot.latest_done_name = $dones | Select-Object -Last 1
$snapshot.latest_closed_pair = @()
if ($latest) {
    $snapshot.latest_closed_pair = @($latest, ('tick_' + $latest.Substring(5))) | ForEach-Object {
        $file = Join-Path $run $_
        $item = Get-Item -LiteralPath $file
        [ordered]@{
            name = $_
            last_write_utc = $item.LastWriteTimeUtc.ToString('o')
            sha256 = (Get-FileHash -Algorithm SHA256 -LiteralPath $file).Hash.ToLowerInvariant()
            contents = Get-Content -Raw -Encoding UTF8 -LiteralPath $file
        }
    }
}
$snapshot.event_and_cursor_names = @($names | Where-Object { $_ -match '(?i)event|cursor|waiter|silence|ack' })
$snapshot.event_and_cursor_files = @($snapshot.event_and_cursor_names | Where-Object {
    $_ -match '^event_\d{5}\.txt$|(?i)cursor|waiter|silence|ack|^pending_event_\d{5}\.txt_\d+\.tmp$'
} | ForEach-Object {
    $file = Join-Path $run $_
    [ordered]@{name = $_; sha256 = (Get-FileHash -Algorithm SHA256 -LiteralPath $file).Hash.ToLowerInvariant()
        contents = Get-Content -Raw -Encoding UTF8 -LiteralPath $file}
})
$snapshot.uncategorized_record_names = @($names | Where-Object {
    $_ -notmatch '^START\.txt$|^(tick|done|event)_\d{5}\.txt$|^pending_(tick|done|event)_\d{5}\.txt_\d+\.tmp$|(?i)cursor|waiter|silence|ack'
})
$snapshot.recorded_poller_pid = $recordedPid
$filter = "ProcessId = $recordedPid OR (CommandLine LIKE '%poll4.py%' AND CommandLine LIKE '%poll4_run_02%')"
try {
    $snapshot.process_probe_result = 'query_succeeded'
    $snapshot.process_candidates = @(Get-CimInstance -ClassName Win32_Process -Filter $filter | ForEach-Object {
        $identity = $_.CommandLine
        $ours = $identity -match '(?i)poll4\.py["'']?\s+(run|wait)\s+' -and $identity -match '(?i)poll4_run_02(?:["'']|\s|$)'
        [ordered]@{pid = $_.ProcessId; created_taipei = if ($_.CreationDate) {
            ([DateTimeOffset]$_.CreationDate).ToOffset([TimeSpan]::FromHours(8)).ToString('o')
        }; expected_role_operands = $ours; has_command_line = [bool]$identity
            command_line = if ($ours) { $identity }
        }
    })
} catch {
    $snapshot.process_probe_result = 'unavailable'
    $snapshot.process_probe_error = $_.Exception.Message
}
$snapshot | ConvertTo-Json -Depth 8
