$ErrorActionPreference = 'Stop'
$sshHost = '10.2.15.118'
$expectedFingerprint = 'SHA256:hI8/RsnBbftyHSshZznWKY1nEh5Ny48m0xpG/EEesHc'
$pinPath = Join-Path $PSScriptRoot 'records\known_hosts_118_ed25519'
$keyscan = (Get-Command ssh-keyscan -CommandType Application | Select-Object -First 1).Source
$keygen = (Get-Command ssh-keygen -CommandType Application | Select-Object -First 1).Source

if (Test-Path -LiteralPath $pinPath) { throw "Pin already exists: $pinPath" }
"OBSERVED_AT=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))"
"COMMAND=ssh-keyscan -T 8 -p 22 -t ed25519 $sshHost"
$scan = @(& $keyscan -T 8 -p 22 -t ed25519 $sshHost 2>&1)
$scanStatus = $LASTEXITCODE
$scan | ForEach-Object { "SCAN $_" }
$keyPattern = '^' + [regex]::Escape($sshHost) + ' ssh-ed25519 [A-Za-z0-9+/=]+$'
$hostKey = @($scan | ForEach-Object { "$_" } | Where-Object { $_ -cmatch $keyPattern } | Sort-Object -Unique)
"SCAN_EXIT expected=0 observed=$scanStatus KEY_COUNT expected=1 observed=$($hostKey.Count)"
if ($scanStatus -ne 0 -or $hostKey.Count -ne 1) { throw 'Could not establish one ED25519 host public key' }

$fingerprintOutput = @($hostKey[0] | & $keygen -l -E sha256 -f - 2>&1)
$fingerprintStatus = $LASTEXITCODE
$fingerprintOutput | ForEach-Object { "FINGERPRINT_RAW $_" }
$fingerprints = @([regex]::Matches(($fingerprintOutput -join "`n"), 'SHA256:[A-Za-z0-9+/]{43}') | ForEach-Object { $_.Value })
"FINGERPRINT expected=$expectedFingerprint observed=$($fingerprints -join ',')"
if ($fingerprintStatus -ne 0 -or $fingerprints.Count -ne 1 -or $fingerprints[0] -cne $expectedFingerprint) {
    throw 'The endpoint did not present the owner-supplied fingerprint'
}

$hostKey[0] | Set-Content -LiteralPath $pinPath -Encoding ASCII
"WORKSPACE_PIN=$pinPath SHA256=$((Get-FileHash -Algorithm SHA256 -LiteralPath $pinPath).Hash.ToLowerInvariant())"
