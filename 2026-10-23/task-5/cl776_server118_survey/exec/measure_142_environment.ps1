$ErrorActionPreference = 'Stop'
$workspace = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$pin = Join-Path $workspace 'cl471_wayformer_training\remote\known_hosts_142'
$expectedPin = 'c2899cd6df9496d780e8c91f740d4ee85efb7cb357d60ac305a2e39df9d7ad6e'
$ssh = (Get-Command ssh -CommandType Application | Select-Object -First 1).Source

"OBSERVED_AT=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))"
$actualPin = (Get-FileHash -Algorithm SHA256 -LiteralPath $pin).Hash.ToLowerInvariant()
"PIN_DIGEST expected=$expectedPin observed=$actualPin"
if ($actualPin -cne $expectedPin) { throw '142 SSH host pin digest mismatch' }

$sshArguments = @(
    '-F', 'none', '-T', '-p', '22',
    '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
    '-o', ('UserKnownHostsFile=' + $pin.Replace('\', '/')), '-o', 'GlobalKnownHostsFile=none',
    '-o', 'UpdateHostKeys=no', '-o', 'PreferredAuthentications=publickey',
    '-o', 'ForwardAgent=no', '-o', 'ClearAllForwardings=yes', '-o', 'ConnectTimeout=8',
    'thsxw@10.2.15.142', 'du', '-sh', '--', '/home/thsxw/cl464/venv310'
)
"COMMAND $ssh $($sshArguments -join ' ')"
& $ssh @sshArguments 2>&1
$status = $LASTEXITCODE
"SSH_EXIT expected=0 observed=$status"
if ($status -ne 0) { throw 'Bound 142 environment size lookup failed' }
