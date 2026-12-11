param(
    [int]$MaxMinutes = 720,
    [int]$PollSeconds = 25
)

$ErrorActionPreference = 'Stop'
$cl829Profiles = @('NEWSLAB215', 'NEWSLAB442')
$cl829Log = Join-Path $PSScriptRoot 'records\cpu_recovery_vpn_watch.jsonl'
$cl829Stop = Join-Path $PSScriptRoot 'records\cpu_recovery_vpn_stop.flag'
$cl829Dial = Join-Path $env:SystemRoot 'System32\rasdial.exe'
$cl829Deadline = [DateTimeOffset]::Now.AddMinutes($MaxMinutes)
if ((Test-Path -LiteralPath $cl829Log) -or (Test-Path -LiteralPath $cl829Stop)) {
    throw 'VPN watch record or stop flag already exists'
}
$cl829Encoding = [Text.UTF8Encoding]::new($false)
$cl829Stream = [IO.StreamWriter]::new([IO.File]::Open($cl829Log, 'CreateNew'), $cl829Encoding)
$cl829Stream.AutoFlush = $true

function Write-Cl829Event($Event, $Profile, $Code) {
    $line = [ordered]@{time=[DateTimeOffset]::Now.ToString('o'); event=$Event; profile=$Profile; code=$Code} |
        ConvertTo-Json -Compress
    $cl829Stream.WriteLine($line)
    Write-Output $line
}

try {
    Write-Cl829Event 'watch_started' ($cl829Profiles -join ',') 0
    while ([DateTimeOffset]::Now -lt $cl829Deadline -and -not (Test-Path -LiteralPath $cl829Stop)) {
        $cl829Current = @(& $cl829Dial | ForEach-Object { $_.Trim() })
        if ($LASTEXITCODE -ne 0) {
            Write-Cl829Event 'query_failed' '' $LASTEXITCODE
            throw 'VPN status query failed'
        }
        foreach ($cl829Profile in $cl829Profiles) {
            if ($cl829Current -contains $cl829Profile) { continue }
            Write-Cl829Event 'disconnected' $cl829Profile 0
            $cl829Status = 1
            for ($cl829Attempt = 0; $cl829Attempt -lt 2 -and $cl829Status -ne 0; $cl829Attempt++) {
                & $cl829Dial $cl829Profile | Out-Null
                $cl829Status = $LASTEXITCODE
                Write-Cl829Event 'rasdial_result' $cl829Profile $cl829Status
                if ($cl829Status -ne 0 -and $cl829Attempt -eq 0) { Start-Sleep -Seconds 5 }
            }
            if ($cl829Status -ne 0) { throw 'Two saved-profile redial attempts failed' }
        }
        Start-Sleep -Seconds $PollSeconds
    }
    Write-Cl829Event 'watch_ended' '' 0
} finally {
    $cl829Stream.Dispose()
}
