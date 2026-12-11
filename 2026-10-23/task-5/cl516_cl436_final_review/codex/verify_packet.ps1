# Read-only integrity checks for the inputs used in the CL516 review.
$ErrorActionPreference = 'Stop'
$reviewRoot = Split-Path -Parent $PSScriptRoot
$workspace = Split-Path -Parent $reviewRoot
$packetRoot = Join-Path $workspace 'cl436_womd_reader_implementation'
$stageRoot = Join-Path $packetRoot 's10/stage/dev32'

function Compare-ReviewDigest([string]$Path, [string]$Expected) {
    $actual = (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -cne $Expected) { throw "Digest mismatch at $Path. Computed $actual" }
    [pscustomobject]@{ Path = $Path; SHA256 = $actual }
}

$promptFile = Join-Path $reviewRoot 'PROMPT_FINAL_DIFF_REVIEW_CL436_DEV32.md'
Compare-ReviewDigest $promptFile '05689e2ae8d82318f9bf9c32a0887472b8210ba7b21a64da2d9f218e17f56a7a'
$promptText = Get-Content -LiteralPath $promptFile -Encoding UTF8 -Raw
$rows = [regex]::Matches($promptText, '(?m)^\| `([^`]+)`[^|]*\| `([a-f0-9]{64})` \|')
if ($rows.Count -ne 29) { throw 'Unexpected packet table length' }
foreach ($row in $rows) {
    $member = $row.Groups[1].Value
    $root = if ($member -match '^(womdr|frozen|cl298|standin|governing)\\') { $stageRoot } else { $packetRoot }
    Compare-ReviewDigest (Join-Path $root $member) $row.Groups[2].Value
}

$hostSpec = Join-Path $workspace 'cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md'
Compare-ReviewDigest $hostSpec '6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12'

$manifest = Get-Content -LiteralPath (Join-Path $packetRoot 'CODE_SHA256SUMS_CL436_dev32.txt')
$sourceFiles = @(
    'womdr/preflight.py'
    'womdr/inputs.py'
    'womdr/provider.py'
    'womdr/common.py'
    'womdr/items18.py'
    'womdr/entry.py'
    'womdr/environment.py'
    'womdr/census.py'
    'womdr/scoring.py'
    'standin/harness.py'
    'standin/cohort.py'
    'standin/harness_supp.py'
    'standin/entry_counted.py'
)
foreach ($member in $sourceFiles) {
    $row = @($manifest | Where-Object { $_.EndsWith("  $member") })
    if ($row.Count -ne 1) { throw "Expected one manifest entry for $member" }
    Compare-ReviewDigest (Join-Path $stageRoot $member) $row[0].Substring(0, 64)
}
