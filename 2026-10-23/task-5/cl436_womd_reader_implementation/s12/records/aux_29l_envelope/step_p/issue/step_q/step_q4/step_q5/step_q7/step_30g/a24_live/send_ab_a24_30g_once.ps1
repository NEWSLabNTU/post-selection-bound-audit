# From T5 and only under the coordinator's exact original-slot release.
param(
    [Parameter(Mandatory)]
    [ValidatePattern('^[0-9a-f]{64}$')]
    [string]$ApprovedLauncherSha256,
    [Parameter(Mandatory)]
    [ValidatePattern('^[0-9a-f]{64}$')]
    [string]$AuthoritySha256
)

$ErrorActionPreference = 'Stop'
$launcherSha = '603739c7ed95b77c54b9bf732fa7cd934c454c421b582f38c4758be446bb6161'
$wrapperSha = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
$launcher = Join-Path $PSScriptRoot 'launch_ab_a24_30g.sh'
$wrapper = Join-Path (Get-Location).Path 'cl131_post_seed2_tools/phase_b/ssh_log.py'
if ($ApprovedLauncherSha256 -cne $launcherSha -or $AuthoritySha256 -ceq ('0' * 64) -or
    (Get-FileHash -LiteralPath $launcher).Hash.ToLowerInvariant() -cne $launcherSha -or
    (Get-FileHash -LiteralPath $wrapper).Hash.ToLowerInvariant() -cne $wrapperSha) {
    throw 'A24 launcher, authority argument, or original wrapper binding differs'
}

$cmd = @'
nvidia-smi --help >/dev/null 2>&1 || exit $?; set -eu; p=/home/thsxw/cl436_womd_reader/a24_ab_direct_30g/launch_ab_a24_30g.sh; printf '%s  %s\n' 'LAUNCH_PIN' "$p" | sha256sum -c - >/dev/null 2>&1; exec /bin/sh "$p" 'AUTHORITY_PIN'
'@
$cmd = $cmd.Replace('LAUNCH_PIN', $launcherSha).Replace('AUTHORITY_PIN', $AuthoritySha256)

$mark = Join-Path $PSScriptRoot 'records/PC_A24_AB_30G_01_ATTEMPT.txt'
$stream = [IO.File]::Open($mark, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
try {
    $requestBytes = [Text.Encoding]::UTF8.GetBytes($cmd)
    $sha = [Security.Cryptography.SHA256]::Create()
    try {
        $requestDigest = ([BitConverter]::ToString($sha.ComputeHash($requestBytes))).Replace('-', '').ToLowerInvariant()
    } finally {
        $sha.Dispose()
    }
    $record = [Text.Encoding]::ASCII.GetBytes("$requestDigest $AuthoritySha256 $([DateTimeOffset]::UtcNow.ToString('o'))")
    $stream.Write($record, 0, $record.Length)
    $stream.Flush($true)
} finally {
    $stream.Dispose()
}

$reply = @(& python -IB $wrapper 10.4.42.241 --cmd $cmd --timeout 90)
$wrapperExit = $LASTEXITCODE
$reply | Write-Output
$status = @($reply | Where-Object { $_ -cmatch '^\[ssh_log\] #\d+ host=10\.4\.42\.241 rc=' })
$accepted = @($reply | Where-Object { $_ -ceq 'A24-AB-30G-01 ACCEPTED' })
if ($wrapperExit -ne 0 -or $status.Count -ne 1 -or $status[0] -cnotmatch ' rc=0$' -or
    $accepted.Count -ne 1) {
    exit 1
}
exit 0
