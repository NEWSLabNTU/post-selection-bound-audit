param([Parameter(Mandatory)] [ValidateSet('142', '243', '241')] [string] $Peer)

$ErrorActionPreference = 'Stop'
$workspace = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$knownHosts = Join-Path $env:USERPROFILE '.ssh\known_hosts'
$ipAddress = switch ($Peer) {
    142 { $knownHosts = Join-Path $workspace 'cl471_wayformer_training\remote\known_hosts_142'; '10.2.15.142' }
    243 { '10.4.42.243' }
    241 { '10.4.42.241' }
}
$scriptPath = Join-Path $PSScriptRoot 'inspect_peer_mounts.sh'
$scriptDigest = (Get-FileHash -Algorithm SHA256 -LiteralPath $scriptPath).Hash.ToLowerInvariant()
$knownHostsDigest = (Get-FileHash -Algorithm SHA256 -LiteralPath $knownHosts).Hash.ToLowerInvariant()
if ($Peer -eq '142' -and $knownHostsDigest -cne 'c2899cd6df9496d780e8c91f740d4ee85efb7cb357d60ac305a2e39df9d7ad6e') {
    throw '142 SSH host pin digest mismatch'
}
$ssh = (Get-Command ssh -CommandType Application | Select-Object -First 1).Source
$sshArguments = @(
    '-F', 'none', '-T', '-p', '22',
    '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
    '-o', ('UserKnownHostsFile=' + $knownHosts.Replace('\', '/')), '-o', 'GlobalKnownHostsFile=none',
    '-o', 'HostKeyAlgorithms=ssh-ed25519', '-o', 'UpdateHostKeys=no', '-o', 'PreferredAuthentications=publickey',
    '-o', 'ForwardAgent=no', '-o', 'ClearAllForwardings=yes', '-o', 'ConnectTimeout=8',
    "thsxw@$ipAddress", 'bash', '-s'
)
"OBSERVED_AT=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))"
"PEER=$Peer SCRIPT=$scriptPath SCRIPT_SHA256=$scriptDigest PIN_SHA256=$knownHostsDigest"
"COMMAND $ssh $($sshArguments -join ' ')"
[IO.File]::ReadAllText($scriptPath).Replace("`r`n", "`n") | & $ssh @sshArguments 2>&1
$status = $LASTEXITCODE
"SSH_EXIT expected=0 observed=$status"
if ($status -ne 0) { throw 'Read-only peer mount lookup failed' }
