$ErrorActionPreference = 'Stop'
$workspace = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$records = Join-Path $PSScriptRoot 'records'
$pin118 = Join-Path $records 'known_hosts_118_ed25519'
$pin142 = Join-Path $workspace 'cl471_wayformer_training\remote\known_hosts_142'
$pin243 = Join-Path $workspace 'cl722_mtr_trial_dispatch\direct_agent_constraints_20261128.known_hosts'
$pin241 = Join-Path $env:USERPROFILE '.ssh\known_hosts'
$routePins = Join-Path $records 'route_agent_known_hosts'
if (Test-Path -LiteralPath $routePins) { throw 'Route pin file already exists' }

$keys = @(
    @{ Address='10.2.15.118'; File=$pin118; Hash='af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb'; Key='hI8/RsnBbftyHSshZznWKY1nEh5Ny48m0xpG/EEesHc' },
    @{ Address='10.2.15.142'; File=$pin142; Hash='c2899cd6df9496d780e8c91f740d4ee85efb7cb357d60ac305a2e39df9d7ad6e'; Key='3J1VDNYB3TwJg0v5FvQhzBtOtig/77ZcaWfZmYVAHZI' },
    @{ Address='10.4.42.243'; File=$pin243; Hash='941edbe4caf9903cd186d2d52372206b4ad0246c369bb6246c7530a93344228f'; Key='byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc' },
    @{ Address='10.4.42.241'; File=$pin241; Hash='21407779f91d686d1b5b11e74f11bfcd915ffe8347b16e7873665543289f550d'; Key='VbNtGgPHejm9HI23Eso75wYpexqQh5m6hvj1izW1cW8' }
)
$lines = @(
    foreach ($hostKey in $keys) {
        $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath $hostKey.File).Hash.ToLowerInvariant()
        Write-Host "PIN_SOURCE host=$($hostKey.Address) path=$($hostKey.File) expected=$($hostKey.Hash) observed=$actual"
        if ($actual -cne $hostKey.Hash) { throw 'Route pin source digest mismatch' }
        $pattern = '^' + [regex]::Escape($hostKey.Address) + ' ssh-ed25519 [A-Za-z0-9+/=]+$'
        $found = @(Get-Content -LiteralPath $hostKey.File | Where-Object { $_.Trim() -cmatch $pattern })
        if ($found.Count -ne 1) { throw "Expected one ED25519 pin for $($hostKey.Address)" }
        $found[0].Trim() -split ' ' | Select-Object -Last 1 | ForEach-Object {
            $sha = [System.Security.Cryptography.SHA256]::HashData([Convert]::FromBase64String($_))
            $fingerprint = [Convert]::ToBase64String($sha).TrimEnd('=')
            Write-Host "FINGERPRINT host=$($hostKey.Address) expected=$($hostKey.Key) observed=$fingerprint"
            if ($fingerprint -cne $hostKey.Key) { throw 'Route pin fingerprint mismatch' }
        }
        $found[0].Trim()
    }
)
[IO.File]::WriteAllText($routePins, ($lines -join "`n") + "`n", [Text.Encoding]::ASCII)
"PINSET=$routePins SHA256=$((Get-FileHash -Algorithm SHA256 -LiteralPath $routePins).Hash.ToLowerInvariant())"
