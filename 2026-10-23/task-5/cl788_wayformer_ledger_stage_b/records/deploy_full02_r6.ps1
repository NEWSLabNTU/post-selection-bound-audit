$ErrorActionPreference = 'Stop'
$task = Split-Path -Parent $PSScriptRoot
$t5 = Split-Path -Parent $task
$package = Join-Path $PSScriptRoot 'full02_r6_package'
$remote = '10.2.15.142'
$transport = Join-Path $t5 'cl471_wayformer_training/remote/ssh142.py'
$known = Join-Path $t5 'cl471_wayformer_training/remote/known_hosts_142'
$checks = [ordered]@{
    'stage_142.sh' = '01dff2cf799cdf9c21da8be93603b4a1902300dfd67d3c46e3292d1cc70ef386'
    'CL788_FULL02_R6.tar' = '6934865bbc312877016188100590bf1b928591e6e5b2bfd2e211f690f6c2ee71'
    'install_142.sh' = 'abce7c8fbeba7439f3137a8577ef9194923684730b1ce731bc0e30e9d8d125aa'
    'launch_20261006_initial_142.sh' = '4131d9f9f50dff344814a5503a3d93b78a30d736cca1ecfae0ca4323df5b25ae'
}
foreach ($name in $checks.Keys) {
    $artifact = Join-Path $package $name
    $digest = (Get-FileHash -LiteralPath $artifact).Hash.ToLowerInvariant()
    Write-Output ($name + ' observed=' + $digest + ' expected=' + $checks[$name])
    if ($digest -cne $checks[$name]) { throw ('Unexpected artifact digest for ' + $name) }
}

python -X utf8 -B $transport $remote --script (Join-Path $package 'stage_142.sh') --timeout 90
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
scp.exe -q -B -C -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o ("UserKnownHostsFile=" + $known) (Join-Path $package 'CL788_FULL02_R6.tar') 'thsxw@10.2.15.142:/tmp3/thsxw_wf/cl788/full02_20261130_r6/CL788_FULL02_R6.tar'
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
python -X utf8 -B $transport $remote --script (Join-Path $package 'install_142.sh') --timeout 90
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
python -X utf8 -B $transport $remote --script (Join-Path $package 'launch_20261006_initial_142.sh') --timeout 90
exit $LASTEXITCODE
