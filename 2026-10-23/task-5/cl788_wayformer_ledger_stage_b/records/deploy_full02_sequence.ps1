$ErrorActionPreference = 'Stop'
$record = $PSScriptRoot
$task = Split-Path -Parent $record
$t5 = Split-Path -Parent $task
$transport = Join-Path $t5 'cl471_wayformer_training/remote/ssh142.py'
$known = Join-Path $t5 'cl471_wayformer_training/remote/known_hosts_142'
$package = Join-Path $record 'full02_r7_package'
$remote = '10.2.15.142'
$plan = Join-Path $task 'ACCEPTANCE_PLAN_CL788_FULL02_SEQUENCE.md'
$claim = Join-Path $task 'CLAIMS_ACCEPTANCE_PLAN_CL788_FULL02_SEQUENCE.txt'
$wanted = 'bafd76c10c7d8474f760f2a83b2137063652686ebd28d57e8f2d101ef237e557'
$rows = @(Get-Content -LiteralPath $claim -Encoding utf8)
if ($rows[-1] -cne 'RESULT: PASS' -or $rows[1] -cne ('draft sha256 after fill: ' + $wanted) -or (Get-FileHash -LiteralPath $plan).Hash.ToLowerInvariant() -cne $wanted) { throw 'Sequence plan identity changed' }

function Confirm-Sha([string]$Path, [string]$Want) {
    $got = (Get-FileHash -LiteralPath $Path).Hash.ToLowerInvariant()
    Write-Output ($Path + ' observed=' + $got + ' expected=' + $Want)
    if ($got -cne $Want) { throw ('SHA differs ' + $Path) }
}

function Invoke-142Script([string]$Path) {
    $r = @(python -X utf8 -B $transport $remote --script $Path --timeout 90 2>&1)
    $rc = $LASTEXITCODE
    $r | ForEach-Object { Write-Output $_ }
    if ($rc -ne 0 -or @($r | Select-String -Pattern '^\[ssh_log\] #\d+ host=10\.2\.15\.142 rc=0$').Count -ne 1) { throw ('142 operation stopped ' + $Path) }
}

$payload = Join-Path $package 'CL788_FULL02_R7.tar'
$install = Join-Path $package 'install_142.sh'
$driver = Join-Path $record 'coordinate_full02.py'
$launch = Join-Path $record 'launch_full02_sequence_142.sh'
$tests = Join-Path $record 'test_full02_sequence.py'
Confirm-Sha $payload '6f2e30f62c8edde742e47d2e61039ecc07b6dd9b2426665c05f8bb119d5d9950'
Confirm-Sha $install 'c856b005cbad65fede58591667c12a1230515f7deb4fae332f869c69a5f5083e'
Confirm-Sha $driver '237d592108b0317edeec2b768e895b8c46062726567ba118974888782650f518'
Confirm-Sha $tests '94719638ca21540e88530cb3f7648f95667ed48db7cc928ac9104bc9f3d4c776'
Write-Output ('Sequence launch SHA-256 ' + (Get-FileHash -LiteralPath $launch).Hash.ToLowerInvariant())

$fixture = Join-Path $record 'FULL02_SEQUENCE_FIXTURE_RAW.txt'
if (Test-Path -LiteralPath $fixture) { throw 'Sequence fixture log already exists' }
python -X utf8 -B $tests 2>&1 | Out-File -LiteralPath $fixture -Encoding utf8 -NoClobber
$rc = $LASTEXITCODE
Get-Content -LiteralPath $fixture -Encoding utf8
if ($rc -ne 0) { throw 'Sequence fixture failed' }

scp.exe -q -B -C -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o ("UserKnownHostsFile=" + $known) $payload $driver 'thsxw@10.2.15.142:/tmp3/thsxw_wf/cl788/full02_20261130_r6/'
if ($LASTEXITCODE -ne 0) { throw 'r7 package or coordinator transfer failed' }
Invoke-142Script $install
Invoke-142Script $launch
