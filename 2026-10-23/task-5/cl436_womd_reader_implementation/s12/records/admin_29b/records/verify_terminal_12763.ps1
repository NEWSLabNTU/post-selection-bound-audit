$ErrorActionPreference = 'Stop'
$t5 = (Get-Location).Path
$log = Join-Path $t5 'cl131_post_seed2_tools/phase_b/ssh_log/12763_10.4.42.241'
$receipt = Get-Content -LiteralPath (Join-Path $log 'meta.json') -Raw -Encoding utf8 | ConvertFrom-Json
$stdout = Join-Path $log 'stdout.txt'
$stderr = Join-Path $log 'stderr.txt'
$marker = Join-Path $t5 'cl436_womd_reader_implementation/s12/records/admin_29b/records/PC_A19_29B_ATTEMPT.txt'
$expected = '26c8b7f397f2bef840173ef78400c6ff59045c3b7032eb759c7a43714305c775'
$requestMatches = $receipt.n -eq 12763 -and $receipt.host -ceq '10.4.42.241' -and
    $receipt.request_sha256 -ceq $expected -and
    (Get-Content -LiteralPath $marker -Raw -Encoding ascii).StartsWith("$expected ")
$streamsMatch = (Get-FileHash -LiteralPath $stdout -Algorithm SHA256).Hash.ToLowerInvariant() -ceq $receipt.stdout_sha256 -and
    (Get-FileHash -LiteralPath $stderr -Algorithm SHA256).Hash.ToLowerInvariant() -ceq $receipt.stderr_sha256
if (-not ($requestMatches -and $streamsMatch)) {
    throw 'The one-shot receipt or stream identity does not match.'
}
$noOutput = (Get-Item -LiteralPath $stdout).Length -eq 0
$errorText = Get-Content -LiteralPath $stderr -Raw -Encoding utf8
$category = switch -Regex ($errorText) {
    '(?im)connect to host .*port 22: Connection timed out' { 'ssh_connect_timeout_before_session'; break }
    '(?im)Connection timed out during banner exchange' { 'ssh_banner_timeout_before_session'; break }
    '(?im)connect to host .*port 22: (No route to host|Network is unreachable)' { 'ssh_route_unavailable_before_session'; break }
    '(?im)connect to host .*port 22: Connection refused' { 'ssh_connect_refused_before_session'; break }
    '(?im)Host key verification failed' { 'ssh_host_key_rejected_before_session'; break }
    '(?im)Permission denied \(publickey' { 'ssh_auth_rejected_before_session'; break }
    default { 'ssh_terminal_detail_unclassified' }
}
[ordered]@{
    receipt = $receipt.n
    request_matches = $requestMatches
    streams_match = $streamsMatch
    taipei_start = ([DateTimeOffset]::Parse($receipt.start)).ToOffset([TimeSpan]::FromHours(8)).ToString('yyyy-MM-dd HH:mm:ss')
    taipei_end = ([DateTimeOffset]::Parse($receipt.end)).ToOffset([TimeSpan]::FromHours(8)).ToString('yyyy-MM-dd HH:mm:ss')
    ssh_exit = $receipt.rc
    stdout_empty = $noOutput
    detail = $category
    administrative_result = 'unavailable'
    independent_handoff = 'unverified'
    resend = 'none'
} | ConvertTo-Json -Compress
