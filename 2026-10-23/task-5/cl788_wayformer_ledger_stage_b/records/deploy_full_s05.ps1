param([Parameter(Mandatory)][ValidateSet('241','142')][string]$Server)
$ErrorActionPreference = 'Stop'
$t5 = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$options = @('-q', '-B', '-o', 'StrictHostKeyChecking=yes', '-o', 'ConnectTimeout=15',
             '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=4')

if ($Server -eq '241') {
    $wrapper = Join-Path $t5 'cl131_post_seed2_tools\phase_b\ssh_log.py'
    $address = '10.4.42.241'
    $destination = 'thsxw@10.4.42.241:/home/thsxw/cl788/full01_20261130_s05/incoming_full_code.tar'
} else {
    $wrapper = Join-Path $t5 'cl471_wayformer_training\remote\ssh142.py'
    $address = '10.2.15.142'
    $destination = 'thsxw@10.2.15.142:/tmp3/thsxw_wf/cl788/full01_20261130_s05/incoming_full_code.tar'
    $known = Join-Path $t5 'cl471_wayformer_training\remote\known_hosts_142'
    $options += @('-o', "UserKnownHostsFile=$known")
}

function Invoke-BoundSSH([string]$InputPath) {
    $digest = (Get-FileHash -LiteralPath $InputPath).Hash.ToLowerInvariant()
    Write-Output "$digest  $InputPath"
    $reply = python -X utf8 -B $wrapper $address --script $InputPath --timeout 120
    $rc = $LASTEXITCODE
    $reply | Write-Output
    if ($rc -ne 0 -or $reply[-1] -notmatch ' rc=0$') { throw "SSH step did not complete on $Server" }
    if ((Get-FileHash -LiteralPath $InputPath).Hash.ToLowerInvariant() -ne $digest) { throw 'SSH input changed' }
}

$package = Join-Path $PSScriptRoot 's05_full_01\CL788_FULL_CODE_S05.tar'
$expected = 'e1d3902afd924f26ca7e9a4b33b8f951a849a03decc5d51debb1f22431ecef1c'
if ((Get-FileHash -LiteralPath $package).Hash.ToLowerInvariant() -ne $expected) { throw 'Unbound code bundle' }
Invoke-BoundSSH (Join-Path $PSScriptRoot "stage_full_s05_$Server.sh")
& scp.exe @options $package $destination
if ($LASTEXITCODE -ne 0) { throw "Code upload failed on $Server" }
Invoke-BoundSSH (Join-Path $PSScriptRoot "install_full_s05_$Server.sh")
