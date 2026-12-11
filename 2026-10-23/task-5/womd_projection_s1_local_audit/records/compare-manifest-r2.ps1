$ErrorActionPreference = 'Stop'
$root = 'cl436_womd_reader_implementation/s12'
$record = "$root/records/cl298_after_ssh/report12_candidate_and_originals"
$manifest = @{}
foreach ($line in (Get-Content -LiteralPath "$record/CODE_SHA256SUMS_CL436_dev33.txt" -Encoding UTF8)) {
    if ($line -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Malformed manifest line' }
    if ($manifest.ContainsKey($Matches[2])) { throw 'Duplicate manifest member' }
    $manifest.Add($Matches[2], $Matches[1])
}
function Assert-ManifestMatch($name, $expected, $observed) {
    Write-Output "$name | expected $expected | observed $observed"
    if ($observed -cne $expected) { throw "Mismatch: $name" }
}
Assert-ManifestMatch 'Manifest members excluding archive row' 97 ($manifest.Count - 1)
$candidate = Get-Content -LiteralPath "$record/FREEZE_CANDIDATE_CL436_dev33_CODEX.md" -Raw -Encoding UTF8
$archiveClaim = [regex]::Match($candidate, '(?m)^C05 \| sha \| [^\r\n]+/dev33\.tar \| ([a-f0-9]{64})$')
Assert-ManifestMatch 'Archive digest stated by candidate' $archiveClaim.Groups[1].Value $manifest['dev33.tar']
$members = 'item12', 'joint_main', 'projection_bindings', 'projection_sign', 'projection_sign_joint', 'seed_main'
foreach ($module in $members) {
    $member = "womdr/$module.py"
    $hash = (Get-FileHash -LiteralPath "$root/stage/dev33/$member").Hash.ToLowerInvariant()
    Assert-ManifestMatch $member $manifest[$member] $hash
}
$bindingText = Get-Content -LiteralPath "$root/stage/dev33/womdr/projection_bindings.py" -Raw -Encoding UTF8
$bindings = [regex]::Matches($bindingText, "'((?:governing/projection_sign|frozen|cl298|womdr)/[^']+)'(?:,|:)\s*'([a-f0-9]{64})'")
Assert-ManifestMatch 'Release binding count' 9 $bindings.Count
foreach ($pair in $bindings) {
    $member = $pair.Groups[1].Value
    Assert-ManifestMatch "Binding $member" $manifest[$member] $pair.Groups[2].Value
}
