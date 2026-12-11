$ErrorActionPreference = 'Stop'
$task5 = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../../../..')).Path
$wrapper = Join-Path $task5 'cl131_post_seed2_tools/phase_b/ssh_log.py'
$status = Join-Path $PSScriptRoot 'READ_CL436_FORMAL_STATUS_241.sh'
$post = Join-Path $PSScriptRoot 'FORMAL_241_POST_REQUEST_R3.sh'
$logRoot = Join-Path $task5 'cl131_post_seed2_tools/phase_b/ssh_log'

function Require-Digest([string]$Path, [string]$Expected) {
    if ((Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash -ne $Expected) {
        throw "Pinned monitor request differs: $Path"
    }
}

function Read-Receipt([string]$Script, [int]$Timeout) {
    $rows = @(& python -B $wrapper '10.4.42.241' --script $Script --timeout $Timeout 2>&1 |
        ForEach-Object { $_.ToString() })
    $finalRow = $rows | Where-Object { $_ -match '^\[ssh_log\] #[0-9]+ host=10\.4\.42\.241 rc=' } | Select-Object -Last 1
    if ($finalRow -notmatch '^\[ssh_log\] #(?<n>[0-9]+) host=10\.4\.42\.241 rc=(?<rc>.+)$') {
        return @{ ok=$false; diagnostic=($rows -join ' '); receipt=$null }
    }
    $n = [int]$Matches['n']
    $remoteExit = $Matches['rc']
    $rawRoot = Join-Path $logRoot ('{0:0000}_10.4.42.241' -f $n)
    $rawPath = Join-Path $rawRoot 'stdout.txt'
    $metaPath = Join-Path $rawRoot 'meta.json'
    $meta = Get-Content -LiteralPath $metaPath -Raw | ConvertFrom-Json
    Require-Digest $rawPath $meta.stdout_sha256
    Require-Digest $Script $meta.request_sha256
    if ($remoteExit -ne '0') {
        return @{ ok=$false; diagnostic=($rows -join ' '); receipt=$n }
    }
    return @{ ok=$true; diagnostic=''; receipt=$n; raw=$rawPath
              value=(Get-Content -LiteralPath $rawPath -Raw | ConvertFrom-Json) }
}

function Copy-ExactReceipt([string]$InputPath, [string]$Name) {
    $target = Join-Path $PSScriptRoot $Name
    $stream = [System.IO.File]::Open($target,'CreateNew','Write','None')
    try {
        [byte[]]$b = [System.IO.File]::ReadAllBytes($InputPath)
        $stream.Write($b,0,$b.Length)
        $stream.Flush($true)
    } finally {
        $stream.Dispose()
    }
}

Require-Digest $wrapper 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
Require-Digest $status 'd3080b2c9274217c54acee97d986acdb05f39e35e6f107dd3e2835d91a063ec5'
Require-Digest $post 'f2a1fce02acb9dbe66a4333f009dabae8799eb33ddd55df8a78f9aa2820988e1'
$firstBoot = 'f109deb2-a488-4e80-afaa-480cf6c65d59'

while ($true) {
    try {
        $sample = Read-Receipt $status 25
    } catch {
        $sample = @{ok=$false; receipt=$null; diagnostic=$_.Exception.Message}
    }
    if (-not $sample.ok) {
        "observation_failed ssh=$($sample.receipt) $($sample.diagnostic)"
    } else {
        $e = $sample.value
        if ($e.host -ne 'newslab-server-241' -or $e.controller.pid -ne 494830 -or $e.supervisor.pid -ne 494827) {
            throw 'Status belongs to another formal sequence'
        }
        $phase = $e.phases.PSObject.Properties | Where-Object { $_.Value.start } | Select-Object -Last 1
        $accessed = @($e.access.PSObject.Properties | Where-Object { $_.Value.complete_records -eq 1 }).Count
        "status ssh=$($sample.receipt) time=$($e.time_taipei) phase=$($phase.Name) access=$accessed terminal=$($e.terminal) rc=$($e.reader_exit)"
        if ($e.terminal -or $e.boot_id -ne $firstBoot) {
            Copy-ExactReceipt $sample.raw 'FORMAL_TERMINAL_241.json'
            if ($e.post_s4_due -and $e.boot_id -eq $firstBoot) {
                Require-Digest $post 'f2a1fce02acb9dbe66a4333f009dabae8799eb33ddd55df8a78f9aa2820988e1'
                $after = Read-Receipt $post 70
                if ($after.ok) {
                    Copy-ExactReceipt $after.raw 'FORMAL_S4_POST_241.json'
                    "post_s4 ssh=$($after.receipt) result=$($after.value.result) anchors=$($after.value.anchors_matched) scenes=$($after.value.scenes_matched)"
                } else {
                    "post_s4_stopped ssh=$($after.receipt) $($after.diagnostic)"
                }
            }
            return
        }
    }
    for ($wait = 0; $wait -lt 5; $wait++) { Start-Sleep -Seconds 60 }
}
