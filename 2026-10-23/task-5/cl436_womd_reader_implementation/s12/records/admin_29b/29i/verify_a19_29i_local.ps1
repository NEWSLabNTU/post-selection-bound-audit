# Static only. Never invoke the sender or create an attempt marker.
$ErrorActionPreference = 'Stop'
$prior = Split-Path -Parent $PSScriptRoot
$workspace = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../../../../..')).Path
$old = Join-Path $prior 'send_a19_29b_once.ps1'
$new = Join-Path $PSScriptRoot 'send_a19_29i_once.ps1'

function Compare-Value($label, $observed, $expected) {
    "$label observed=$observed expected=$expected"
    if ($observed -cne $expected) {
        throw $label
    }
}

function Path-Hash($path) {
    (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
}

function Same-LaunchSemantics($text, $original) {
    $restored = $text.Replace('explicit 29I site release', 'explicit 29B site release')
    $restored = $restored.Replace("'../a19_241_admin_read_once.sh'", "'a19_241_admin_read_once.sh'")
    $restored = $restored.Replace("'../../../../..'", "'../../../..'")
    $restored = $restored.Replace("'records/PC_A19_29I_ATTEMPT.txt'", "'records/PC_A19_29B_ATTEMPT.txt'")
    $restored -ceq $original
}

Compare-Value 'prior_sender_hash' (Path-Hash $old) '117ef1f9c125bd1c4e4b34b04fa9be47cd7a74d3527526d59fffc4175eaedbd6'
Compare-Value 'prior_marker_hash' (Path-Hash (Join-Path $prior 'records/PC_A19_29B_ATTEMPT.txt')) '03cfc3eecb722f951ed15e550c737ff429d1e1970864a9511ad9e1295366f7c5'
Compare-Value 'prior_terminal_hash' (Path-Hash (Join-Path $prior 'records/A19_29B_TERMINAL_12763.json')) '5b709643449dc82aa314e5bffcfbf21897d49a9e1e25e5271481ae5e39277ae0'
Compare-Value 'same_wire_request' (Path-Hash (Join-Path $PSScriptRoot '../a19_241_admin_read_once.sh')) '26c8b7f397f2bef840173ef78400c6ff59045c3b7032eb759c7a43714305c775'
Compare-Value 'same_wrapper' (Path-Hash (Join-Path $workspace 'cl131_post_seed2_tools/phase_b/ssh_log.py')) 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
$og = Get-Content -LiteralPath $old -Raw -Encoding utf8
$edit = Get-Content -LiteralPath $new -Raw -Encoding utf8
Compare-Value 'only_declared_changes' (Same-LaunchSemantics $edit $og) $true
Compare-Value 'altered_timeout_rejected' (Same-LaunchSemantics $edit.Replace('--timeout 40','--timeout 41') $og) $false
Compare-Value 'no_new_marker' (Test-Path -LiteralPath (Join-Path $PSScriptRoot 'records/PC_A19_29I_ATTEMPT.txt')) $false
$tokens = $null
$issues = $null
$null = [System.Management.Automation.Language.Parser]::ParseFile($new, [ref]$tokens, [ref]$issues)
Compare-Value 'sender_syntax' $issues.Count 0
