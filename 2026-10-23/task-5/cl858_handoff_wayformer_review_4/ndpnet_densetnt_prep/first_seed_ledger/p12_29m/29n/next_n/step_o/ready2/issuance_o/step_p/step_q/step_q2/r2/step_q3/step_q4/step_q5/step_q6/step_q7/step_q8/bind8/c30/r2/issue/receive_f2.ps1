param([string]$Holder)
$ErrorActionPreference='Stop'
$fx=$PSScriptRoot
$wF=[IO.DirectoryInfo]::new($fx).Parent.Parent.Parent.FullName
$attachF=Join-Path $fx 'attach_f2.ps1'
$entryF=Join-Path $wF 'dispatch_live_e.ps1'
$orderF='cl_mainline_coord_resume_20261226\takeover\ND_RUN_30F_r3.md'
$ackF='cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_RUN_30F_r3.txt'
$mdF='247ef05414fefbb0f25561c23b3d67b287a7712feb6c2a79d18de5471dce039f'
$rcptF='9c701f0ac66c5112734046af20e5e1f5ba49078a4a4f1e4e4e1aecac68015c77'
$script:issueF=$null
function Confirm-PhaseF {
  foreach($p in @(@($entryF,'78f696c30dae2c29c55ac14d3be894c30a6b88dd92cc247c961b3317620b6c10'),
    @($attachF,'fd11ec9fad001269eb91756c75ce15d4801e6bac29e9b0115887778e4dab6080'),
    @((Join-Path $fx 'annex_f2.py'),'a4394bff700f32820bb068f54265325e5202b739dce971ca109a81b8fc63697e'),
    @($orderF,$mdF),@($ackF,$rcptF))){
    if((Get-FileHash -LiteralPath $p[0]).Hash -ne $p[1]){throw 'pin'}
  }
}
try{
  Confirm-PhaseF
  . $attachF -Holder $Holder
  Confirm-PhaseF
  if($script:issueF.Count -ne 2 -or $script:issueF.AccessSha -cnotmatch '^[a-f0-9]{64}$' -or $script:issueF.AccessReceiptSha -cnotmatch '^[a-f0-9]{64}$'){throw 'private'}
  . $entryF
  $fArgs=$script:issueF
  '30F attachment accepted. Entering original guarded function '+[DateTimeOffset]::Now.ToString('o')
  Invoke-Nd29Q06Custody -OrderName 'ND_RUN_30F_r3.md' -OrderSha $mdF -ReceiptSha $rcptF @fArgs -Issue
  '30F guarded function exited '+[DateTimeOffset]::Now.ToString('o')
  Confirm-PhaseF
}catch{
  "STOP "+[DateTimeOffset]::Now.ToString('o')+" line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)"
  exit 1
}
