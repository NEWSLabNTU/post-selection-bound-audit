$ErrorActionPreference = 'Stop'
$run = $PSScriptRoot
$records = Join-Path $run 'records'
$pins = Get-Content -LiteralPath (Join-Path $records 'score_launch_pins.json') -Raw | ConvertFrom-Json -AsHashtable
$sourceRoot = 'thsxw@10.4.42.243:/home/thsxw/cl826_pc_train_scoring_20261201_02/capture'
$destination = 'thsxw@10.4.42.241:/home/thsxw/cl417_exposure/cl826_pc_train_scoring_20261201_02_r2/incoming/'
$names = @('history.pass.json', 'targets.pass.json', 'training_targets.zip')
if ($pins.transfer_files.Count -ne $names.Count) {
    throw 'Target handoff file count differs'
}
foreach ($name in $names) {
    if ($pins.transfer_files[$name] -notmatch '^[0-9a-f]{64}$') {
        throw "Missing target handoff digest $name"
    }
}
$scp = 'C:/Windows/System32/OpenSSH/scp.exe'
$transportArgs = @('-3', '-B', '-p', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
                   '-o', 'ConnectTimeout=15', '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=4')
$transportArgs += @($names | ForEach-Object { "$sourceRoot/$_" })
$transportArgs += $destination
$stdout = Join-Path $records 'transfer_cl826_targets.stdout.txt'
$stderr = Join-Path $records 'transfer_cl826_targets.stderr.txt'
$meta = Join-Path $records 'transfer_cl826_targets.meta.json'
foreach ($path in @($stdout, $stderr, $meta)) {
    if (Test-Path -LiteralPath $path) {
        throw "Transfer record occupied $path"
    }
}
$start = [DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o')
& $scp @transportArgs 1> $stdout 2> $stderr
$rc = $LASTEXITCODE
$end = [DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o')
$result = [ordered]@{
    start_taipei = $start
    end_taipei = $end
    argv = @($scp) + $transportArgs
    rc = $rc
    capture_receipt = $pins.capture_terminal_receipt
    target_zip_bytes = $pins.target_bytes
    files = $pins.transfer_files
}
$json = $result | ConvertTo-Json -Depth 5
$writer = [IO.StreamWriter]::new([IO.File]::Open($meta, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write),
                                 [Text.UTF8Encoding]::new($false))
try { $writer.WriteLine($json) } finally { $writer.Dispose() }
$json
Get-Content -LiteralPath $stderr -Tail 8
exit $rc
