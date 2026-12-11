param(
    [Parameter(Mandatory)] [ValidateSet('preflight','benchmark')] [string] $Step,
    [Parameter(Mandatory)] [ValidatePattern('^[a-f0-9]{64}$')] [string] $ExpectedScriptSha
)

$ErrorActionPreference = 'Stop'
$workspace = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$records = Join-Path $PSScriptRoot 'records'
$scriptName = if ($Step -eq 'preflight') { 'preflight_118.py' } else { 'benchmark_118.py' }
$script = Join-Path $PSScriptRoot $scriptName
$pin = Join-Path $workspace 'cl776_server118_survey\exec\records\known_hosts_118_ed25519'
$key = Join-Path $env:USERPROFILE '.ssh\id_ed25519_cl776_118'
$pinSha = (Get-FileHash -Algorithm SHA256 -LiteralPath $pin).Hash.ToLowerInvariant()
$scriptSha = (Get-FileHash -Algorithm SHA256 -LiteralPath $script).Hash.ToLowerInvariant()
$pinExpected = 'af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb'
if ($pinSha -cne $pinExpected -or $scriptSha -cne $ExpectedScriptSha) { throw 'Pinned input digest mismatch' }
if (-not (Test-Path -LiteralPath $key -PathType Leaf)) { throw 'The dedicated CL776 identity is absent' }

$ssh = (Get-Command ssh -CommandType Application | Select-Object -First 1).Source
$connection = @(
    '-F','none','-T','-p','22','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes',
    '-o',('UserKnownHostsFile=' + $pin.Replace('\','/')),'-o','GlobalKnownHostsFile=none',
    '-o','HostKeyAlgorithms=ssh-ed25519','-o','UpdateHostKeys=no',
    '-o','PreferredAuthentications=publickey','-o','IdentitiesOnly=yes','-i',$key.Replace('\','/'),
    '-o','ForwardAgent=no','-o','ClearAllForwardings=yes','-o','ConnectTimeout=8',
    '-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4','thsxw@10.2.15.118'
)

function Invoke-BoundSsh {
    param([string[]] $RemoteCommand, [string] $LogName, [string] $Body = '')

    $log = Join-Path $records $LogName
    $encoding = [Text.UTF8Encoding]::new($false)
    $logFile = [IO.FileStream]::new($log, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::Read)
    $writer = [IO.StreamWriter]::new($logFile, $encoding)
    $writer.AutoFlush = $true
    try {
        $writer.WriteLine("START_TAIPEI=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))")
        $writer.WriteLine("SCRIPT=$script SCRIPT_SHA256=$scriptSha HOST_PIN_SHA256=$pinSha")
        $writer.WriteLine("COMMAND=$ssh $($connection -join ' ') $($RemoteCommand -join ' ')")
        $start = [Diagnostics.ProcessStartInfo]::new($ssh)
        $start.UseShellExecute = $false
        $start.RedirectStandardInput = $true
        $start.RedirectStandardOutput = $true
        $start.RedirectStandardError = $true
        $start.StandardInputEncoding = $encoding
        $start.StandardOutputEncoding = $encoding
        $start.StandardErrorEncoding = $encoding
        foreach ($part in $connection + $RemoteCommand) { $start.ArgumentList.Add($part) }
        $process = [Diagnostics.Process]::Start($start)
        try {
            $stderr = $process.StandardError.ReadToEndAsync()
            if ($Body) { $process.StandardInput.Write($Body) }
            $process.StandardInput.Close()
            $writer.WriteLine('BEGIN_STDOUT')
            while ($null -ne ($line = $process.StandardOutput.ReadLine())) {
                $writer.WriteLine($line)
                if ($Step -eq 'preflight' -or $line -notmatch '"event":"sample_batch"') { $line }
            }
            $process.WaitForExit()
            $writer.WriteLine('END_STDOUT')
            $writer.WriteLine('BEGIN_STDERR')
            $err = $stderr.GetAwaiter().GetResult()
            $writer.Write($err)
            $writer.WriteLine()
            $writer.WriteLine('END_STDERR')
            $writer.WriteLine("END_TAIPEI=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))")
            $writer.WriteLine("SSH_EXIT=$($process.ExitCode)")
            if ($err) { $err }
            "SSH_EXIT expected=0 observed=$($process.ExitCode) RECORD=$log"
            if ($process.ExitCode -ne 0) { throw "CL815 remote invocation failed. Original record: $log" }
        } finally {
            $process.Dispose()
        }
    } finally {
        $writer.Dispose()
    }
}

if ($Step -eq 'preflight') {
    Invoke-BoundSsh -RemoteCommand @('nvidia-smi') -LogName 'step1_nvidia_smi.txt'
}
Invoke-BoundSsh -RemoteCommand @('python3','-I','-B','-') -LogName ($Step + '_118.txt') -Body ([IO.File]::ReadAllText($script).Replace("`r`n", "`n"))
