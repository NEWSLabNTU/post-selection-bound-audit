param()
$ErrorActionPreference = 'Stop'

$handoffRoot = Split-Path -Parent $PSScriptRoot
$sealPath = Join-Path $handoffRoot 'CONTRACT_SEAL.json'
$files = Get-ChildItem -LiteralPath $handoffRoot -Recurse -File |
    Where-Object { $_.Name -notlike 'CONTRACT_SEAL*.json' } |
    Sort-Object FullName

$entries = foreach ($file in $files) {
    $relative = [System.IO.Path]::GetRelativePath($handoffRoot, $file.FullName).Replace('\', '/')
    [ordered]@{
        path = $relative
        sha256 = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    }
}

$seal = [ordered]@{
    contract_id = 'SF-OBS-BOUNDARY-20261026-v1'
    created_date = '2026-10-26'
    updated_at = (Get-Date).ToString('yyyy-MM-ddTHH:mm:ssK')
    scope = 'Delivery snapshot including documentation, reviewed upstream text copies, project-local queue hardening evidence, engineering smoke/preflight, bounded local P0 capture, read-only laboratory server/data-boundary evidence, and one explicitly authorized schema-only preflight with immediate impact checks. This is change detection, not enforcement, a runtime permission boundary, or an upstream signature.'
    files = @($entries)
}

$json = $seal | ConvertTo-Json -Depth 5
[System.IO.File]::WriteAllText($sealPath, $json + [Environment]::NewLine, [System.Text.UTF8Encoding]::new($false))
Write-Output "SEALED: $($entries.Count) files"
