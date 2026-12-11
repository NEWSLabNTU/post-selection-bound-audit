$ErrorActionPreference = 'Stop'
$survey = Split-Path -Parent $PSScriptRoot
$workspace = Split-Path -Parent $survey
$sshDir = Join-Path $env:USERPROFILE '.ssh'
$rg = (Get-Command rg -CommandType Application | Select-Object -First 1).Source
$hostPattern = '(?i)newslab[-_. ]*118|server[-_. ]*118|(^|\s)(host|hostname)\s+118(\s|$)|\b\d{1,3}\.\d{1,3}\.\d{1,3}\.118\b'

"OBSERVED_AT=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))"
'EXPECTED=118 endpoint, account, and an existing pinned host key identifiable before SSH'
$configs = @(
    (Join-Path $sshDir 'config'),
    (Join-Path $env:ProgramData 'ssh\ssh_config')
)
foreach ($file in $configs) {
    if (Test-Path -LiteralPath $file -PathType Leaf) {
        "SSH_CONFIG PRESENT $file"
        & $rg --no-heading --line-number --ignore-case '^\s*(host|hostname|user|port|include|hostkeyalias|userknownhostsfile|globalknownhostsfile)\s' -- $file
        if ($LASTEXITCODE -gt 1) { throw "Config search failed: $file" }
    } else {
        "SSH_CONFIG ABSENT $file"
    }
}

$knownHosts = @(
    (Join-Path $sshDir 'known_hosts'),
    (Join-Path $sshDir 'known_hosts2'),
    (Join-Path $env:ProgramData 'ssh\ssh_known_hosts'),
    (Join-Path $env:ProgramData 'ssh\ssh_known_hosts2')
)
foreach ($file in $knownHosts) {
    if (Test-Path -LiteralPath $file -PathType Leaf) {
        "KNOWN_HOSTS PRESENT $file"
        $tokens = Get-Content -LiteralPath $file | ForEach-Object {
            $line = $_.Trim()
            if ($line -and -not $line.StartsWith('#')) {
                $fields = $line -split '\s+'
                if ($line.StartsWith('@')) { $fields[1] } else { $fields[0] }
            }
        }
        $visible = @($tokens | Where-Object { -not $_.StartsWith('|') })
        $hashed = @($tokens | Where-Object { $_.StartsWith('|') }).Count
        "KNOWN_HOSTS_MATCHES visible=$(@($visible | Where-Object { $_ -match $hostPattern -or $_ -eq '118' }).Count) hashed_entries=$hashed"
        $visible | Where-Object { $_ -match $hostPattern -or $_ -eq '118' } | ForEach-Object { "KNOWN_HOSTS_MATCH $_" }
        if ($hashed -gt 0) {
            $keygen = (Get-Command ssh-keygen -CommandType Application | Select-Object -First 1).Source
            foreach ($name in @('newslab-118-server', '118')) {
                $found = @(& $keygen -F $name -f $file | Where-Object { $_ -match '^# Host ' })
                if ($LASTEXITCODE -gt 1) { throw "Hashed-host lookup failed: $file" }
                "KNOWN_HOSTS_LOOKUP host=$name matching_entries=$($found.Count)"
            }
        }
    } else {
        "KNOWN_HOSTS ABSENT $file"
    }
}

$dirs = @('cl774_server118_handoff', 'cl722_mtr_trial_dispatch', 'cl114_new_servers_survey')
foreach ($dir in $dirs) {
    $path = Join-Path $workspace $dir
    "T5_SEARCH nonrecursive $path"
    & $rg --max-depth 1 --max-columns 320 --max-columns-preview --line-number --with-filename `
        -g '*.md' -g '*.txt' -g '!CLAIMS_*' -- $hostPattern $path
    if ($LASTEXITCODE -gt 1) { throw "T5 search failed: $path" }
}

$pinned142 = Join-Path $workspace 'cl471_wayformer_training\remote\known_hosts_142'
"T5_PINNED_142 118-token lookup $pinned142"
$hostTokens = Get-Content -LiteralPath $pinned142 | ForEach-Object { ($_ -split '\s+')[0] }
$hostTokens | Where-Object { $_ -match $hostPattern -or $_ -eq '118' } | ForEach-Object { "T5_PINNED_HOST_MATCH $_" }
