# Run from T5 under the coordinator's exact original-slot release.
param(
    [Parameter(Mandatory)]
    [ValidatePattern('^[0-9a-f]{64}$')]
    [string]$ApprovedAuthoritySha256
)

$ErrorActionPreference = 'Stop'
$holderSha = 'abf6c70657a47b45ebd23f0a5a518971cc9981505fa75e28b1405eba0e6676d0'
$wrapperSha = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
$wrapper = Join-Path (Get-Location).Path 'cl131_post_seed2_tools/phase_b/ssh_log.py'
$holder = Join-Path $PSScriptRoot 'hold_ab_a24_241.py'
if ($ApprovedAuthoritySha256 -ceq ('0' * 64) -or
    (Get-FileHash -LiteralPath $holder).Hash.ToLowerInvariant() -cne $holderSha -or
    (Get-FileHash -LiteralPath $wrapper).Hash.ToLowerInvariant() -cne $wrapperSha) {
    throw 'A24 request, authority argument or original wrapper binding differs'
}

$cmd = @'
nvidia-smi --help >/dev/null 2>&1 || exit $?; set -eu; p=/home/thsxw/cl436_womd_reader/a24_ab_direct_30g_admin/hold_ab_a24_241.py; printf '%s  %s\n' 'HOLDER_PIN' "$p" | sha256sum -c - >/dev/null 2>&1; exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB "$p" start 'AUTHORITY_PIN'
'@
$cmd = $cmd.Replace('HOLDER_PIN', $holderSha).Replace('AUTHORITY_PIN', $ApprovedAuthoritySha256)

# The previous direct candidate and the supervised candidate use the same PC marker.
$mark = Join-Path $PSScriptRoot 'records/PC_A24_AB_30G_01_ATTEMPT.txt'
$stream = [IO.File]::Open($mark, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
try {
    $sha = [Security.Cryptography.SHA256]::Create()
    try {
        $raw = [Text.Encoding]::UTF8.GetBytes($cmd)
        $requestSha = ([BitConverter]::ToString($sha.ComputeHash($raw))).Replace('-', '').ToLowerInvariant()
    } finally {
        $sha.Dispose()
    }
    $bits = [Text.Encoding]::ASCII.GetBytes("$requestSha $ApprovedAuthoritySha256 $([DateTimeOffset]::UtcNow.ToString('o'))")
    $stream.Write($bits, 0, $bits.Length)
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
