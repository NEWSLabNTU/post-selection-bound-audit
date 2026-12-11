param()
$ErrorActionPreference = 'Stop'
$handoffRoot = Split-Path -Parent $PSScriptRoot
$sealPath = Join-Path $handoffRoot 'CONTRACT_SEAL.json'
$seal = Get-Content -LiteralPath $sealPath -Raw | ConvertFrom-Json
$failures = @()
foreach ($entry in $seal.files) {
    $target = [System.IO.Path]::GetFullPath((Join-Path $handoffRoot $entry.path))
    $rootPrefix = $handoffRoot.TrimEnd([System.IO.Path]::DirectorySeparatorChar) + [System.IO.Path]::DirectorySeparatorChar
    if (-not $target.StartsWith($rootPrefix, [System.StringComparison]::OrdinalIgnoreCase)) {
        $failures += "Outside handoff: $($entry.path)"
        continue
    }
    if (-not (Test-Path -LiteralPath $target -PathType Leaf)) {
        $failures += "Missing: $($entry.path)"
        continue
    }
    $actual = (Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -ne $entry.sha256) { $failures += "Changed: $($entry.path)" }
}
if ($failures.Count -gt 0) {
    $failures | ForEach-Object { Write-Output $_ }
    exit 1
}
Write-Output "PASS: $($seal.files.Count) sealed files match. This is an integrity check, not a runtime permission boundary."

