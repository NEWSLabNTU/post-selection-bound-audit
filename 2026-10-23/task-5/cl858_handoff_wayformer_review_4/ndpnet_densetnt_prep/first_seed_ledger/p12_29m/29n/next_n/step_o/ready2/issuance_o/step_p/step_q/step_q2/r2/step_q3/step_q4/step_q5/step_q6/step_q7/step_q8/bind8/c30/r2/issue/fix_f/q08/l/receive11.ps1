param([string]$Holder)
$ErrorActionPreference='Stop'
$fx=$PSScriptRoot
$wF=Join-Path $fx 'e'
$attachF=Join-Path $fx 'attach_run11.ps1'
$entryF=Join-Path $wF 'dispatch11.ps1'
$orderF='cl_mainline_coord_resume_20261226\takeover\ND_RUN_30M_r2.md'
$ackF='cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_RUN_30M_r2.txt'
$mdF='871ba35c1311176342cfd1e5fea80885b088371055c1a546f6ec8e8a82c04aad'
$rcptF='cc7789611b034220d648035e42693a1f8762b492fa9a1795954363e69c20b8e2'
$script:issueF=$null
function Confirm-PhaseF {
  foreach($p in @(@($entryF,'4431c8fb86da6ba8fb84769d90e0cdf5d8ef33e5d5cdfaa4a8a7ceaea51db48d'),
    @($attachF,'59d597ac14973a49298d836e20ac4a3d34f32a9df400afb37b1817bb287f1dea'),
    @((Join-Path $fx 'annex_run11.py'),'6102fe7a7036e64db4806a952ceb06fd57d8e81dfc7147f0a0f3988edbcbd3c7'),
    @($orderF,$mdF),@($ackF,$rcptF))){
    if((Get-FileHash -LiteralPath $p[0]).Hash -ne $p[1]){throw 'pin'}
  }
}
try{
  Confirm-PhaseF
  . $attachF -Holder $Holder -PrePin '6fd4b111b680d47c027ace3cf74fdc7909ba53cb1e84865b22e6a829bec1e894'
  Confirm-PhaseF
  if($script:issueF.Count -ne 2 -or $script:issueF.AccessSha -cnotmatch '^[a-f0-9]{64}$' -or $script:issueF.AccessReceiptSha -cnotmatch '^[a-f0-9]{64}$'){throw 'private'}
  . $entryF
  $fArgs=$script:issueF
  '30M attachment accepted. Entering original guarded function '+[DateTimeOffset]::Now.ToString('o')
  Invoke-Nd29Q11Custody -OrderName 'ND_RUN_30M_r2.md' -OrderSha $mdF -ReceiptSha $rcptF @fArgs -Issue
  '30M guarded function exited '+[DateTimeOffset]::Now.ToString('o')
  Confirm-PhaseF
}catch{
  "STOP "+[DateTimeOffset]::Now.ToString('o')+" line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)"
  exit 1
}
