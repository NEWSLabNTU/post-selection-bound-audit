param(
    [Parameter(Mandatory)] [ValidatePattern('^[a-z0-9_]+\.sh$')] [string] $ScriptName,
    [Parameter(Mandatory)] [ValidatePattern('^[a-f0-9]{64}$')] [string] $ExpectedSha,
    [Parameter(Mandatory)] [ValidatePattern('^[a-z0-9_]+\.txt$')] [string] $RecordName
)

$ErrorActionPreference = 'Stop'
$scriptPath = Join-Path $PSScriptRoot $ScriptName
$record = Join-Path (Join-Path $PSScriptRoot 'records') $RecordName
$pin = Join-Path $PSScriptRoot 'records\known_hosts_118_ed25519'
$identity = Join-Path $env:USERPROFILE '.ssh\id_ed25519_cl776_118'
$pinExpected = 'af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb'
$actualSha = (Get-FileHash -Algorithm SHA256 -LiteralPath $scriptPath).Hash.ToLowerInvariant()
$pinSha = (Get-FileHash -Algorithm SHA256 -LiteralPath $pin).Hash.ToLowerInvariant()
if ($actualSha -cne $ExpectedSha -or $pinSha -cne $pinExpected) { throw 'Survey script or SSH pin digest mismatch' }
if (Test-Path -LiteralPath $record) { throw 'Record already exists' }

$ssh = (Get-Command ssh -CommandType Application | Select-Object -First 1).Source
$sshArguments = @(
    '-F', 'none', '-T', '-p', '22',
    '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
    '-o', ('UserKnownHostsFile=' + $pin.Replace('\', '/')), '-o', 'GlobalKnownHostsFile=none',
    '-o', 'HostKeyAlgorithms=ssh-ed25519', '-o', 'UpdateHostKeys=no',
    '-o', 'PreferredAuthentications=publickey', '-o', 'IdentitiesOnly=yes', '-i', $identity.Replace('\', '/'),
    '-o', 'ForwardAgent=no', '-o', 'ClearAllForwardings=yes', '-o', 'ConnectTimeout=8',
    'thsxw@10.2.15.118', 'bash', '-s'
)
$startInfo = [Diagnostics.ProcessStartInfo]::new($ssh)
$startInfo.UseShellExecute = $false
$startInfo.RedirectStandardInput = $true
$startInfo.RedirectStandardOutput = $true
$startInfo.RedirectStandardError = $true
foreach ($argument in $sshArguments) { $startInfo.ArgumentList.Add($argument) }

$begin = [DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o')
$scriptBody = [IO.File]::ReadAllText($scriptPath).Replace("`r`n", "`n")
$header = @("START_TAIPEI=$begin", "SCRIPT=$scriptPath SHA256=$actualSha", "HOST_PIN_SHA256=$pinSha", "COMMAND=$ssh $($sshArguments -join ' ')")
$header | Set-Content -LiteralPath $record -Encoding utf8
$header
$process = [Diagnostics.Process]::Start($startInfo)
try {
    $stdout = $process.StandardOutput.ReadToEndAsync()
    $stderr = $process.StandardError.ReadToEndAsync()
    $process.StandardInput.Write($scriptBody)
    $process.StandardInput.Close()
    $process.WaitForExit()
    $end = [DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o')
    @('BEGIN_STDOUT', $stdout.GetAwaiter().GetResult(), 'END_STDOUT', 'BEGIN_STDERR', $stderr.GetAwaiter().GetResult(), 'END_STDERR', "END_TAIPEI=$end", "SSH_EXIT=$($process.ExitCode)") |
        Add-Content -LiteralPath $record -Encoding utf8
    "SSH_EXIT expected=0 observed=$($process.ExitCode) RECORD=$record"
    if ($process.ExitCode -ne 0) { throw 'Remote survey script failed. See the original SSH record.' }
} finally {
    $process.Dispose()
}
