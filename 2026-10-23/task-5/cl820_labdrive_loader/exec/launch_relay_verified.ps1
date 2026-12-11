[CmdletBinding()]
param([switch]$CheckOnly)

$ErrorActionPreference = 'Stop'
$pinnedFiles = [ordered]@{
    'relay_subset.py' = 'ED39E7F1F9427E80BF5D1023BB735F18931CAC45A4A711D1126E5D3BDC3F9F8C'
    'read_subset_142.py' = '60D405250C2AE424EC1BE55EF149D16ECDEFFE570401AA965F919499E975D091'
    'receive_subset_118.py' = 'A1A082079E3D6CEB8F57C2E02EA11CC8970D6C32CD5007E9E326581661F839F4'
    'records/sample1024_bindings.json' = 'A2919E7716E7A62E8FAFF926664437DFCB17B821795798FF88DC7063EA34D3B7'
}
$observedHashes = @{}
foreach ($name in $pinnedFiles.Keys) {
    $actual = (Get-FileHash -LiteralPath (Join-Path $PSScriptRoot $name) -Algorithm SHA256).Hash
    $expected = $pinnedFiles[$name]
    $digestMatches = $expected -cmatch '^[0-9A-F]{64}$' -and $actual -ceq $expected
    [ordered]@{ path = $name; sha256 = $actual; expected_sha256 = $expected; match = $digestMatches } |
        ConvertTo-Json -Compress
    if (-not $digestMatches) {
        throw "Frozen file digest differs: $name"
    }
    $observedHashes[$name] = $actual.ToLowerInvariant()
}
$record = Join-Path $PSScriptRoot 'records/transfer_142_to_118.txt'
$exists = Test-Path -LiteralPath $record
[ordered]@{ relay_record_present = $exists; expected = $false; check_only = [bool]$CheckOnly } |
    ConvertTo-Json -Compress
if ($exists) {
    throw 'Transfer record already exists'
}
if ($CheckOnly) {
    return
}
$relayArguments = @(
    '--source-sha', $observedHashes['read_subset_142.py'],
    '--receive-sha', $observedHashes['receive_subset_118.py'],
    '--binding-sha', $observedHashes['records/sample1024_bindings.json']
)
& python -B (Join-Path $PSScriptRoot 'relay_subset.py') @relayArguments
if ($LASTEXITCODE -ne 0) {
    throw "Verified transfer exited $LASTEXITCODE"
}
