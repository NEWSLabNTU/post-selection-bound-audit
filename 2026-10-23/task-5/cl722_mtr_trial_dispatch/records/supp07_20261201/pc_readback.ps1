$ErrorActionPreference = 'Stop'
$records = Join-Path $PSScriptRoot '..\supp06_20261129'
$eventsFile = Join-Path $records 'relay_events.jsonl'
$now = Get-Date -Format 'yyyy-MM-ddTHH:mm:sszzz'
$launches = Get-ChildItem -LiteralPath $records -File -Filter 'relay_resume_*.json' | Sort-Object Name
$bounds = @()
foreach ($log in $launches) {
    $entry = Get-Content -LiteralPath $log.FullName -Raw | ConvertFrom-Json
    $knownPid = $entry.pid
    $p = if ($knownPid) { Get-Process -Id $knownPid -ErrorAction SilentlyContinue }
    $start = if ($p) { $p.StartTime.ToString('yyyy-MM-ddTHH:mm:sszzz') }
    $bounds += [ordered]@{file=$log.Name; pid=$knownPid; started=$entry.started; first=$entry.first; last=$entry.last;
        controller_sha256=$entry.controller_sha256; observed_process_name=$p.ProcessName; observed_start=$start}
}
$owner = [Security.Principal.WindowsIdentity]::GetCurrent().Name
$running = @()
$queryError = $null
try {
    $filter = "(Name='python.exe' OR Name='python3.exe' OR Name='pythonw.exe') AND (CommandLine LIKE '%supp06_relay_pc.py%' OR CommandLine LIKE '%supp06_relay_pc_r2.py%')"
    foreach ($proc in Get-CimInstance Win32_Process -Filter $filter -ErrorAction Stop) {
        if ($proc.CommandLine -notmatch '\bsupp06_relay_pc(?:_r2)?\.py\b') { continue }
        $procOwner = Invoke-CimMethod -InputObject $proc -MethodName GetOwner -ErrorAction Stop
        if ($procOwner.ReturnValue -ne 0) { throw "GetOwner return value $($procOwner.ReturnValue)" }
        if (('{0}\{1}' -f $procOwner.Domain,$procOwner.User) -ieq $owner) {
            $running += [ordered]@{pid=$proc.ProcessId; parent=$proc.ParentProcessId; state='present'; started=$proc.CreationDate.ToString('yyyy-MM-ddTHH:mm:sszzz'); command=$proc.CommandLine}
        }
    }
} catch {
    $queryError = $_.Exception.Message
}
if ($bounds.Count -eq 0) { throw 'Expected at least one existing CL722 relay launch record' }
$lastRaw = Get-Content -LiteralPath $eventsFile -Tail 1
$last = $lastRaw | ConvertFrom-Json
$lastLog = $launches[-1].BaseName + '.stderr.txt'
$stderr = Join-Path $records $lastLog
$facts = [ordered]@{observed=$now; own_matching_processes=$running; query_error=$queryError;
    bound_launches=$bounds; last_event=$lastRaw; last_event_at=[DateTimeOffset]::FromUnixTimeMilliseconds([int64]($last.clock*1000)).ToOffset([TimeSpan]::FromHours(8)).ToString('yyyy-MM-ddTHH:mm:ss.fffzzz');
    events_sha256=(Get-FileHash -LiteralPath $eventsFile -Algorithm SHA256).Hash.ToLower(); stderr=$lastLog;
    stderr_sha256=(Get-FileHash -LiteralPath $stderr -Algorithm SHA256).Hash.ToLower();
    stderr_mtime=(Get-Item -LiteralPath $stderr).LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss.fffzzz');
    stderr_raw=(Get-Content -LiteralPath $stderr -Raw)}
'SUPP07_PC ' + ($facts | ConvertTo-Json -Depth 20 -Compress)
