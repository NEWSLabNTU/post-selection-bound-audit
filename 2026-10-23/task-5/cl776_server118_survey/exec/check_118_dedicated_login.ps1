$ErrorActionPreference = 'Stop'
$pin = Join-Path $PSScriptRoot 'records\known_hosts_118_ed25519'
$identity = Join-Path $env:USERPROFILE '.ssh\id_ed25519_cl776_118'
$expectedPin = 'af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb'
$expectedHost = 'newslab-118-server'
$ssh = (Get-Command ssh -CommandType Application | Select-Object -First 1).Source

"OBSERVED_AT=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))"
$pinHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $pin).Hash.ToLowerInvariant()
"PIN_DIGEST expected=$expectedPin observed=$pinHash"
if ($pinHash -cne $expectedPin) { throw 'SSH host pin digest mismatch' }
if (-not (Test-Path -LiteralPath $identity -PathType Leaf)) { throw 'Dedicated account identity is absent' }

$sshArguments = @(
    '-F', 'none', '-T', '-p', '22',
    '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
    '-o', ('UserKnownHostsFile=' + $pin.Replace('\', '/')), '-o', 'GlobalKnownHostsFile=none',
    '-o', 'HostKeyAlgorithms=ssh-ed25519', '-o', 'UpdateHostKeys=no',
    '-o', 'PreferredAuthentications=publickey', '-o', 'IdentitiesOnly=yes', '-i', $identity.Replace('\', '/'),
    '-o', 'ForwardAgent=no', '-o', 'ClearAllForwardings=yes', '-o', 'ConnectTimeout=8',
    'thsxw@10.2.15.118'
)

"COMMAND $ssh $($sshArguments -join ' ') hostname"
$hostOutput = @(& $ssh @sshArguments hostname 2>&1)
$hostStatus = $LASTEXITCODE
$hostOutput | ForEach-Object { "HOSTNAME_RAW $_" }
$matchesFound = @($hostOutput | Where-Object { ([string]$_).Trim() -ceq $expectedHost })
"SSH_EXIT expected=0 observed=$hostStatus HOSTNAME expected=$expectedHost exact_matches=$($matchesFound.Count)"
if ($hostStatus -ne 0 -or $matchesFound.Count -ne 1) { throw 'Strict hostname check with the dedicated key failed' }

"GPU_OBSERVED_AT=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))"
"COMMAND $ssh $($sshArguments -join ' ') nvidia-smi"
& $ssh @sshArguments nvidia-smi 2>&1
$gpuStatus = $LASTEXITCODE
"NVIDIA_SMI_EXIT expected=0 observed=$gpuStatus"
if ($gpuStatus -ne 0) { throw 'First survey command failed' }
