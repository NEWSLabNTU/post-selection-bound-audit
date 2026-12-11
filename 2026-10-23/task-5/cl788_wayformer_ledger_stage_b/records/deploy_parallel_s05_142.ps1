$ErrorActionPreference = 'Stop'
$t5 = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$wrapper = Join-Path $t5 'cl471_wayformer_training\remote\ssh142.py'
$known = Join-Path $t5 'cl471_wayformer_training\remote\known_hosts_142'
$operator = Join-Path $PSScriptRoot 'parallel_certificate_s05.py'
$release = Join-Path (Split-Path -Parent $PSScriptRoot) 'GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2.md'
$script = Join-Path $PSScriptRoot 'stage_parallel_s05_142.sh'
$target = 'thsxw@10.2.15.142:/tmp3/thsxw_wf/cl788/parallel01_20261130_s05/'

$bindings = @{
    $operator = '177d26f6ede239287c5e6bc2467cf3b28110ab0840d75525010512e1be80060f'
    $release = 'dbcb70cf19223d0122949c58675f860a911fd3850322ac80be02256bb098bf4c'
    $script = '92b66d00703ac8bc89ecb8ef49a1f0ee9aa13720f30d91b1c30f237f8379ca0c'
}
foreach ($item in $bindings.GetEnumerator()) {
    $seen = (Get-FileHash -LiteralPath $item.Key).Hash.ToLowerInvariant()
    "STAGE_BINDING observed=$seen expected=$($item.Value) $($item.Key)"
    if ($seen -ne $item.Value) { throw 'Parallel stage input bytes differ' }
}
$reply = python -X utf8 -B $wrapper 10.2.15.142 --script $script --timeout 90
$rc = $LASTEXITCODE
$reply | Write-Output
if ($rc -ne 0 -or $reply[-1] -notmatch ' rc=0$') { throw 'Parallel root stage failed' }
scp.exe -q -B -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o "UserKnownHostsFile=$known" $operator $release $target
if ($LASTEXITCODE -ne 0) { throw 'Parallel programme upload failed' }
Write-Output 'CL788_PARALLEL_STAGE_UPLOAD_COMPLETE'
