$ErrorActionPreference = 'Stop'
$stage = Split-Path -Parent $PSScriptRoot
$t5 = Split-Path -Parent $stage
$plan = Join-Path $stage 'ACCEPTANCE_PLAN_CL788_SUPP06_RANK_RATES.md'
$receipt = Join-Path $stage 'CLAIMS_ACCEPTANCE_PLAN_CL788_SUPP06_RANK_RATES.txt'
$developmentSource = Join-Path $t5 'cl133_dev_to_241_and_783/deploy/code/base_dataset_provenance_cl133.py'
$trainPlan = Join-Path $t5 'cl447_wayformer_train_h5_build/evidence/s14/real/real/plan.json'

Get-Content -LiteralPath $receipt -Encoding utf8 | Select-String -Pattern '^C22 ', '^claim C22', '^line 12:', '^RESULT:'
$draftLines = @(Get-Content -LiteralPath $plan -Encoding utf8)
Write-Output ('draft line 12: ' + $draftLines[11])
$sourceLines = @(Get-Content -LiteralPath $developmentSource -Encoding utf8)
foreach ($number in @(627, 628, 629, 630)) {
    Write-Output ('development source line ' + $number + ': ' + $sourceLines[$number - 1])
}

$planSha = (Get-FileHash -LiteralPath $trainPlan).Hash.ToLowerInvariant()
$binding = (Get-Content -LiteralPath $trainPlan -Encoding utf8 -Raw | ConvertFrom-Json).provenance_base_dataset
$sourceSha = (Get-FileHash -LiteralPath $developmentSource).Hash.ToLowerInvariant()
Write-Output ('train plan observed SHA-256 ' + $planSha)
Write-Output ('training provenance_base_dataset ' + $binding.sha256)
Write-Output ('development provenance base observed SHA-256 ' + $sourceSha)
Write-Output ('provenance base digests match ' + ($binding.sha256 -ceq $sourceSha))
