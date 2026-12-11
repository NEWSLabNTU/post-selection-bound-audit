param([switch]$Describe)
$ErrorActionPreference = 'Stop'

$task = Split-Path -Parent $PSScriptRoot
$t5 = Split-Path -Parent $task
$destination = Join-Path $PSScriptRoot 'rehearsal_r5_exec_01'
$pinnedHosts = Join-Path $t5 'cl471_wayformer_training\remote\known_hosts_142'
$remote = 'thsxw@10.2.15.142:/tmp3/thsxw_wf/cl788/rehearsal01_20261130_r4/rehearsal'
$copies = [ordered]@{
    'formal/HEADER.json' = 'formal/HEADER.json'
    'formal/INDEX.json' = 'formal/INDEX.json'
    'formal/COMPLETE.json' = 'formal/COMPLETE.json'
    'formal.r5.gpu.json' = 'formal/formal.r5.gpu.json'
    'certificate/HEADER.json' = 'certificate/HEADER.json'
    'certificate/INDEX.json' = 'certificate/INDEX.json'
    'certificate/COMPLETE.json' = 'certificate/COMPLETE.json'
    'certificate.r5.gpu.json' = 'certificate/certificate.r5.gpu.json'
    'compare/RECEIPT.json' = 'packing_receipt.json'
    'compare/DIFFERENCES.jsonl' = 'DIFFERENCES.jsonl'
    'access_check.json' = 'access_check.json'
}

foreach ($entry in $copies.GetEnumerator()) {
    $file = Join-Path $destination $entry.Value
    if (Test-Path -LiteralPath $file) { throw "Existing readback $file" }
    Write-Output "READBACK $remote/$($entry.Key) -> $file"
}
if ($Describe) { return }
if (-not (Test-Path -LiteralPath $pinnedHosts -PathType Leaf)) { throw 'Missing the existing repository host binding' }

foreach ($role in 'formal','certificate') {
    $folder = Join-Path $destination $role
    if (-not (Test-Path -LiteralPath $folder)) { [void](New-Item -ItemType Directory -Path $folder) }
}
$options = @('-q', '-B', '-o', 'StrictHostKeyChecking=yes', '-o', 'ConnectTimeout=15',
             '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=4', '-o', "UserKnownHostsFile=$pinnedHosts")
foreach ($entry in $copies.GetEnumerator()) {
    $file = Join-Path $destination $entry.Value
    & scp.exe @options "$remote/$($entry.Key)" $file
    if ($LASTEXITCODE -ne 0) { throw "Readback stopped at $($entry.Key) with scp code $LASTEXITCODE" }
}
