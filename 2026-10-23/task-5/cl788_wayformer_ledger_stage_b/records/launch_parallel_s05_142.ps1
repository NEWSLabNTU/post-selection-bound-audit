param(
    [Parameter(Mandatory)][ValidateSet('4','8')][int]$Concurrency,
    [Parameter(Mandatory)][int]$FullInputCall
)
$ErrorActionPreference = 'Stop'
$t5 = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$wrapper = Join-Path $t5 'cl471_wayformer_training\remote\ssh142.py'
$known = Join-Path $t5 'cl471_wayformer_training\remote\known_hosts_142'
$probe = Join-Path $PSScriptRoot 'step1_142_cl788.sh'
$prepare = Join-Path $PSScriptRoot 'prepare_parallel_watch_s05.py'
$opSha = '177d26f6ede239287c5e6bc2467cf3b28110ab0840d75525010512e1be80060f'
$target = 'thsxw@10.2.15.142:/tmp3/thsxw_wf/cl788/parallel01_20261130_s05/'
$log = Join-Path $PSScriptRoot "S05_PARALLEL_${Concurrency}_PREPARE_RAW.txt"

if ((Get-FileHash -LiteralPath $probe).Hash.ToLowerInvariant() -ne '0045509ad4258652c45010a5d13507defffaba0e7e62833b7c16688981606e99') { throw 'Unbound GPU probe' }
if ((Get-FileHash -LiteralPath $prepare).Hash.ToLowerInvariant() -ne 'fec60052eae289d8d281ea09bc48e89dcc747d36007f8a20ec08c700ce17af60') { throw 'Unbound parallel preparation' }
$reply = python -X utf8 -B $wrapper 10.2.15.142 --script $probe --timeout 90
$rc = $LASTEXITCODE
$reply | Write-Output
$stamp = [Regex]::Match($reply[-1],'\[ssh_log\] #(\d+) host=10\.2\.15\.142 rc=0$')
if ($rc -ne 0 -or -not $stamp.Success) { throw 'Fresh GPU probe could not be bound to its transcript' }
$probeCall = [int]$stamp.Groups[1].Value
python -X utf8 -B $prepare $Concurrency $probeCall $FullInputCall $opSha 2>&1 | Out-File -LiteralPath $log -Encoding utf8 -NoClobber
$rc = $LASTEXITCODE
Get-Content -LiteralPath $log
if ($rc -ne 0) { exit $rc }
$watch = Join-Path $PSScriptRoot "watch_parallel_s05_$Concurrency.json"
$request = Join-Path $PSScriptRoot "run_parallel_s05_${Concurrency}_142.sh"
scp.exe -q -B -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o "UserKnownHostsFile=$known" $watch ($target+"watch_$Concurrency.json")
if ($LASTEXITCODE -ne 0) { throw 'Bound GPU watch input upload failed' }
$sha = (Get-FileHash -LiteralPath $request).Hash.ToLowerInvariant()
"PARALLEL_SSH_REQUEST $sha  $request"
$result = python -X utf8 -B $wrapper 10.2.15.142 --script $request --timeout 2400
$rc = $LASTEXITCODE
$result | Write-Output
if ((Get-FileHash -LiteralPath $request).Hash.ToLowerInvariant() -ne $sha) { throw 'Parallel SSH request changed' }
if ($rc -ne 0 -or $result[-1] -notmatch ' rc=0$') { exit 2 }
