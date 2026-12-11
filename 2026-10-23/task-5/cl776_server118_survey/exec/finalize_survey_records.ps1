$ErrorActionPreference = 'Stop'
$records = Join-Path $PSScriptRoot 'records'
$inventory = Join-Path $records 'survey_script_hashes.tsv'
$agentCheck = Join-Path $records 'item4_local_agent_exit.txt'
$scan = Join-Path $records 'survey_codex_scan.txt'
$diskTop = Join-Path $records 'item1_largest_first_level_directories.txt'
$candidateLog = Join-Path $env:USERPROFILE '.codex\sessions\2026\11\29'
$sessions = @(Get-ChildItem -LiteralPath $candidateLog -File -Filter ('*' + $env:CODEX_THREAD_ID + '.jsonl'))
if ($sessions.Count -ne 1) { throw 'Could not bind the current Codex transcript' }
foreach ($file in @($inventory, $agentCheck, $scan, $diskTop)) {
    if (Test-Path -LiteralPath $file) { throw "Record already exists: $file" }
}

$scripts = Get-ChildItem -LiteralPath $PSScriptRoot -File | Where-Object { $_.Extension -in @('.ps1','.py','.sh') } | Sort-Object Name
"SHA256`tSCRIPT" | Set-Content -LiteralPath $inventory -Encoding utf8
$scripts | Get-FileHash -Algorithm SHA256 | ForEach-Object { "{0}`t{1}" -f $_.Hash.ToLowerInvariant(), $_.Path } |
    Add-Content -LiteralPath $inventory -Encoding utf8

$gitAgentPath = 'C:\Program Files\Git\usr\bin\ssh-agent.exe'
$agents = @(Get-Process -Name ssh-agent -ErrorAction SilentlyContinue)
$gitCount = @($agents | Where-Object { $_.Path -eq $gitAgentPath }).Count
$unknownCount = @($agents | Where-Object { -not $_.Path }).Count
@("OBSERVED_AT=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))", "Git-agent processes expected=0 observed=$gitCount path_unknown=$unknownCount") |
    Tee-Object -FilePath $agentCheck

$walk = Get-Content -LiteralPath (Join-Path $records 'item1_disk_use_r2.txt') -Encoding UTF8
foreach ($mountPoint in @('/', '/mnt/renegade')) {
    $inWalk = $false
    $prefix = '^' + [regex]::Escape($mountPoint.TrimEnd('/') + '/') + '[^/]+$'
    $entries = foreach ($line in $walk) {
        if ($line.StartsWith("DU_BEGIN $mountPoint TIME ")) { $inWalk = $true; continue }
        if ($line.StartsWith("DU_END $mountPoint TIME ")) { break }
        if ($inWalk -and $line -match '^(\d+)\t(/.+)$') {
            $bytes = [long]$Matches[1]
            $path = $Matches[2]
            if ($path -match $prefix) { [pscustomobject]@{ Directory=$path; Bytes=$bytes } }
        }
    }
    @("FILESYSTEM $mountPoint", "directory`tbytes") | Add-Content -LiteralPath $diskTop -Encoding utf8
    $entries | Sort-Object Bytes -Descending | Select-Object -First 5 | ForEach-Object { "{0}`t{1}" -f $_.Directory,$_.Bytes } |
        Add-Content -LiteralPath $diskTop -Encoding utf8
}

$scanner = Join-Path $PSScriptRoot 'audit_stop_session_r2.ps1'
$digest = (Get-FileHash -Algorithm SHA256 -LiteralPath $scanner).Hash.ToLowerInvariant()
if ($digest -cne '61fa5910e86601d771d2de6a0cfbfac234519d1c9007c2ee9616cc9538ac0c8b') { throw 'Scanner digest mismatch' }
& $scanner -SessionPath $sessions[0].FullName | Tee-Object -FilePath $scan | Where-Object { $_ -match '^(SOURCE|DESTRUCTIVE_|MANUAL_)' }
