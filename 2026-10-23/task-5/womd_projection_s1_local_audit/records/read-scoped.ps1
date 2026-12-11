param([ValidateSet('identity','sources')][string]$Mode)
$ErrorActionPreference = 'Stop'
$dispatch = 'DISPATCH_WOMD_PROJECTION_S1_LOCAL_AUDIT_r2.md'
$claims = Get-Content -LiteralPath $dispatch -Encoding UTF8 | Where-Object { $_ -match '^C\d\d \| sha \|' }
$entries = foreach ($claim in $claims) {
    $id, $kind, $path, $expected = $claim -split ' \| '
    if ($id -eq 'C01') { continue }
    [pscustomobject]@{ Id = $id; Path = $path; Expected = $expected }
}
if ($Mode -eq 'identity') {
    foreach ($entry in $entries) {
        $observed = (Get-FileHash -LiteralPath $entry.Path -Algorithm SHA256).Hash.ToLowerInvariant()
        Write-Output "$($entry.Id) expected $($entry.Expected) observed $observed $($entry.Path)"
        if ($observed -cne $entry.Expected) { throw "Digest mismatch for $($entry.Id)" }
    }
} else {
    foreach ($entry in $entries) {
        $observed = (Get-FileHash -LiteralPath $entry.Path -Algorithm SHA256).Hash.ToLowerInvariant()
        if ($observed -cne $entry.Expected) { throw "Digest mismatch for $($entry.Id)" }
        Write-Output "=== $($entry.Id) $($entry.Path) ==="
        $line = 0
        Get-Content -LiteralPath $entry.Path -Encoding UTF8 | ForEach-Object {
            $line++
            '{0,4} {1}' -f $line, $_
        }
    }
}
