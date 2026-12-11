$ErrorActionPreference = 'Stop'
$pin = Join-Path $PSScriptRoot 'records\known_hosts_118_ed25519'
$expectedPin = 'af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb'
$pinHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $pin).Hash.ToLowerInvariant()
$hostname = 'newslab-118-server'
$ssh = (Get-Command ssh -CommandType Application | Select-Object -First 1).Source

"OBSERVED_AT=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))"
"PIN_DIGEST expected=$expectedPin observed=$pinHash"
if ($pinHash -cne $expectedPin) { throw 'SSH host pin digest mismatch' }

$pinForOpenSsh = $pin.Replace('\', '/')
$sshArguments = @(
    '-F', 'none', '-T', '-p', '22',
    '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
    '-o', "UserKnownHostsFile=$pinForOpenSsh", '-o', 'GlobalKnownHostsFile=none',
    '-o', 'HostKeyAlgorithms=ssh-ed25519', '-o', 'UpdateHostKeys=no',
    '-o', 'PreferredAuthentications=publickey', '-o', 'ForwardAgent=no',
    '-o', 'ClearAllForwardings=yes', '-o', 'ConnectTimeout=8',
    'thsxw@10.2.15.118', 'hostname'
)
"COMMAND $ssh $($sshArguments -join ' ')"
$raw = @(& $ssh @sshArguments 2>&1)
$status = $LASTEXITCODE
$raw | ForEach-Object { "SSH_RAW $_" }
$hostLines = @($raw | Where-Object { ([string]$_).Trim() -ceq $hostname })
"SSH_EXIT expected=0 observed=$status HOSTNAME expected=$hostname exact_matches=$($hostLines.Count)"
if ($status -ne 0 -or $hostLines.Count -ne 1) { throw 'Strict noninteractive hostname check failed' }
