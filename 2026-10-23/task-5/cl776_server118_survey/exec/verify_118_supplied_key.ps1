$ErrorActionPreference = 'Stop'
$sshHost = '10.2.15.118'
$expected = 'SHA256:hI8/RsnBbftyHSshZznWKY1nEh5Ny48m0xpG/EEesHc'
$publicKey = 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIJexdua7WDsWc22RTXDiN0QUGj0YLmdy21oR2OLyY0tg'
$pinFile = Join-Path $PSScriptRoot 'records\known_hosts_118_ed25519'
$keygen = (Get-Command ssh-keygen -CommandType Application | Select-Object -First 1).Source

"OBSERVED_AT=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))"
'OWNER_TERMINAL hostname=newslab-118-server account=thsxw'
$raw = @($publicKey | & $keygen -l -E sha256 -f - 2>&1)
$status = $LASTEXITCODE
$raw | ForEach-Object { "FINGERPRINT_RAW $_" }
$matchesFound = @([regex]::Matches(($raw -join "`n"), 'SHA256:[A-Za-z0-9+/]{43}') | ForEach-Object { $_.Value })
"FINGERPRINT expected=$expected observed=$($matchesFound -join ',') KEYGEN_EXIT=$status"
if ($status -ne 0 -or $matchesFound.Count -ne 1 -or $matchesFound[0] -cne $expected) {
    throw 'The public key supplied by the owner did not match the previous fingerprint'
}

$pinEntry = "$sshHost $publicKey"
if (Test-Path -LiteralPath $pinFile) {
    $current = @(Get-Content -LiteralPath $pinFile)
    if ($current.Count -ne 1 -or $current[0] -cne $pinEntry) { throw 'Existing pin differs from the verified key' }
} else {
    $pinEntry | Set-Content -LiteralPath $pinFile -Encoding ASCII
}
"WORKSPACE_PIN=$pinFile SHA256=$((Get-FileHash -Algorithm SHA256 -LiteralPath $pinFile).Hash.ToLowerInvariant())"
