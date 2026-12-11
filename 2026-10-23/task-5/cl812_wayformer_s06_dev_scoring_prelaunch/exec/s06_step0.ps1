$ErrorActionPreference = 'Stop'
$taskDir = Split-Path -Parent $PSScriptRoot
$stem = 'SUPPLEMENT_06_CL812_RESUME_AND_STANDING_ENGINEERING_CLASSES'
$want = '9b7abe5ef158e7d5ebee934ff6389af5367e9c409d4d0393cacdc479fb16d50b'
$observed = (Get-FileHash -LiteralPath (Join-Path $taskDir ($stem+'.md'))).Hash.ToLowerInvariant()
$claims = Get-Content -Encoding utf8 -LiteralPath (Join-Path $taskDir ('CLAIMS_'+$stem+'.txt'))
"dispatch expected $want observed $observed; receipt $($claims[-1])"
if ($observed -ne $want -or $claims[-1] -ne 'RESULT: PASS' -or $claims -notcontains ('draft sha256 after fill: '+$want)) { throw 'dispatch identity differs' }
$pair = Get-Content -Raw -Encoding utf8 -LiteralPath (Join-Path $taskDir 'records/PAIR_ACCEPTANCE_241.json') | ConvertFrom-Json
if ($pair.status -ne 'pass' -or $pair.preopen_refusals -ne 27 -or $pair.residuals.T6.violations -ne 104 -or $pair.residuals.decomposition.violations -ne 1) { throw 'paired receipt differs' }
"pair status $($pair.status), refusals $($pair.preopen_refusals), residuals $($pair.residuals | ConvertTo-Json -Compress)"
foreach ($purpose in 'minimum_usability_gate','scoring') {
    $path = Join-Path $taskDir ('drafts/'+$purpose+'.unlock.DRAFT.json')
    $sha = (Get-FileHash -LiteralPath $path).Hash.ToLowerInvariant()
    "$purpose $((Get-Item -LiteralPath $path).Length) $sha"
}
