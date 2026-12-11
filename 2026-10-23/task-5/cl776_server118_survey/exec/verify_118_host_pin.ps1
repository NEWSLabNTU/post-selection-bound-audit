$ErrorActionPreference = 'Stop'
$sshHost = '10.2.15.118'
$loginUser = 'thsxw'
$keygen = (Get-Command ssh-keygen -CommandType Application | Select-Object -First 1).Source
$candidates = @(
    (Join-Path $env:USERPROFILE '.ssh\known_hosts'),
    (Join-Path $env:USERPROFILE '.ssh\known_hosts2'),
    (Join-Path $env:ProgramData 'ssh\ssh_known_hosts'),
    (Join-Path $env:ProgramData 'ssh\ssh_known_hosts2')
)

"OBSERVED_AT=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))"
"USER_BOUND_ENDPOINT=$loginUser@${sshHost}:22"
"EXPECTED=Existing pinned fingerprint for $sshHost on default port 22"
$matchedFiles = 0
foreach ($file in $candidates) {
    if (-not (Test-Path -LiteralPath $file -PathType Leaf)) {
        "KNOWN_HOSTS ABSENT $file"
        continue
    }
    $match = @(& $keygen -F $sshHost -l -f $file)
    $status = $LASTEXITCODE
    "KNOWN_HOSTS LOOKUP exit=$status path=$file"
    if ($status -gt 1) { throw "ssh-keygen lookup failed for $file" }
    if ($status -eq 0) {
        $match
        $matchedFiles++
    }
}
"PIN_EXPECTED=at_least_one_matching_file PIN_OBSERVED_MATCHING_FILES=$matchedFiles"
