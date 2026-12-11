$ErrorActionPreference = 'Stop'
$sshDirectory = Join-Path $env:USERPROFILE '.ssh'
$privatePath = Join-Path $sshDirectory 'id_ed25519_cl776_118'
$publicPath = "$privatePath.pub"
$keygen = (Get-Command ssh-keygen -CommandType Application | Select-Object -First 1).Source

if (-not (Test-Path -LiteralPath $sshDirectory -PathType Container)) { throw 'Windows OpenSSH directory is absent' }
if ((Test-Path -LiteralPath $privatePath) -or (Test-Path -LiteralPath $publicPath)) { throw 'The dedicated key path is already occupied' }

"OBSERVED_AT=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))"
"CREATING_DEDICATED_KEY=$privatePath"
$startInfo = [System.Diagnostics.ProcessStartInfo]::new()
$startInfo.FileName = $keygen
$startInfo.UseShellExecute = $false
$startInfo.CreateNoWindow = $true
$startInfo.RedirectStandardInput = $true
foreach ($argument in @('-q', '-t', 'ed25519', '-f', $privatePath, '-C', 'cl776-thsxw@newslab-118-server', '-N', '')) {
    $startInfo.ArgumentList.Add($argument)
}
$process = [System.Diagnostics.Process]::Start($startInfo)
try {
    $process.StandardInput.Close()
    $process.WaitForExit()
    "KEYGEN_EXIT expected=0 observed=$($process.ExitCode)"
    if ($process.ExitCode -ne 0) { throw 'ssh-keygen failed to create the dedicated key' }
} finally {
    $process.Dispose()
}

$publicKey = @(Get-Content -LiteralPath $publicPath)
if ($publicKey.Count -ne 1 -or $publicKey[0] -cnotmatch '^ssh-ed25519 [A-Za-z0-9+/=]+ cl776-thsxw@newslab-118-server$') {
    throw 'Generated public key does not have the expected format'
}
"PUBLIC_KEY $($publicKey[0])"
& $keygen -l -E sha256 -f $publicPath
if ($LASTEXITCODE -ne 0) { throw 'Generated public key fingerprint failed' }
