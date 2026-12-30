# Run only on the explicit 29I site release for these exact bytes.
param(
    [Parameter(Mandatory)]
    [string]$ApprovedRequestSha256
)

$ErrorActionPreference = 'Stop'
$requestSha = '26c8b7f397f2bef840173ef78400c6ff59045c3b7032eb759c7a43714305c775'
$wrapperSha = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
$request = Join-Path $PSScriptRoot '../a19_241_admin_read_once.sh'
$workspace = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../../../../..')).Path
$wrapper = Join-Path $workspace 'cl131_post_seed2_tools/phase_b/ssh_log.py'

if ($ApprovedRequestSha256 -cne $requestSha -or
    (Get-FileHash -LiteralPath $request -Algorithm SHA256).Hash.ToLowerInvariant() -cne $requestSha -or
    (Get-FileHash -LiteralPath $wrapper -Algorithm SHA256).Hash.ToLowerInvariant() -cne $wrapperSha) {
    throw 'A19 request or original wrapper binding differs'
}

$mark = Join-Path $PSScriptRoot 'records/PC_A19_29I_ATTEMPT.txt'
$stream = [IO.File]::Open($mark, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
try {
    $attempt = [Text.Encoding]::ASCII.GetBytes("$requestSha $([DateTimeOffset]::UtcNow.ToString('o'))")
    $stream.Write($attempt, 0, $attempt.Length)
    $stream.Flush($true)
} finally {
    $stream.Dispose()
}

python -IB $wrapper 10.4.42.241 --script $request --timeout 40
exit $LASTEXITCODE
