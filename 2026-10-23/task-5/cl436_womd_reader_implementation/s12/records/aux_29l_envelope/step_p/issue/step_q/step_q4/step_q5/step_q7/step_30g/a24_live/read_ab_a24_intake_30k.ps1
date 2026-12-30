# Acceptance: the bound replacement receipt has the exact seven true booleans,
# zero exit and empty stderr. A changed receipt or visible key refuses the check.
# The local once marker is reported as present or absent without opening it.
# This readback does not run the checker, installer, sender or worker.
$ErrorActionPreference = 'Stop'
$proof = Join-Path $PSScriptRoot 'records'
$known = [ordered]@{
    'visible_review_241.stdout.txt' = '18c28ffa69b9b7bb34588b21037b03c5de8fa6ed1f2469cbc93f365238661495'
    'visible_review_241.stderr.txt' = 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
    'visible_review_241.exit.txt' = '13bf7b3039c63bf5a50491fa3cfd8eb4e699d1ba1436315aef9cbe5711530354'
}
foreach ($name in $known.Keys) {
    $path = Join-Path $proof $name
    if ((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() -cne $known[$name]) {
        throw 'Original visible receipt binding differs'
    }
}
$lines = Get-Content -LiteralPath (Join-Path $proof 'visible_review_241.stdout.txt')
$exitCode = (Get-Content -LiteralPath (Join-Path $proof 'visible_review_241.exit.txt') -Raw).Trim()
if ($lines.Count -ne 2 -or $lines[1] -cne 'RESULT: PASS' -or $exitCode -cne '0') {
    throw 'Original visible receipt verdict differs'
}
$expected = @(
    'original_manifest_matches', 'axis_source_matches_original', 'ordinary_stage_matches',
    'install_payload_matches', 'historical_status_reference_present',
    'three_seed_writer_bindings_match', 'current_authority_holds_preserved'
)
$values = $lines[0] | ConvertFrom-Json
if (($values.PSObject.Properties.Name -join ',') -cne ($expected -join ',')) {
    throw 'Original visible receipt keys differ'
}
foreach ($entry in $values.PSObject.Properties) {
    if ($entry.Value -isnot [bool] -or -not $entry.Value) {
        throw 'Original visible receipt is not entirely true'
    }
}
[pscustomobject][ordered]@{
    visible_receipt_matches = $true
    local_marker_present = Test-Path -LiteralPath (Join-Path $proof 'PC_A24_AB_30G_01_ATTEMPT.txt')
} | ConvertTo-Json -Compress
