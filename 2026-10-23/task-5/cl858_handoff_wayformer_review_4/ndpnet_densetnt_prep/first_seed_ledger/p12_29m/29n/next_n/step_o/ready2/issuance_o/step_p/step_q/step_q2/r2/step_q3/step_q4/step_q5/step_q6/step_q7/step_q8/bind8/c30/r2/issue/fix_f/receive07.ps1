param([string]$Holder)
$ErrorActionPreference='Stop'
$fx=$PSScriptRoot
$wF=[IO.DirectoryInfo]::new($fx).Parent.Parent.Parent.Parent.FullName
$attachF=Join-Path $fx 'attach_run07.ps1'
$entryF=Join-Path $wF 'dispatch07h.ps1'
$orderF='cl_mainline_coord_resume_20261226\takeover\ND_RUN_30H.md'
$ackF='cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_RUN_30H.txt'
$mdF='fcaa3fc340d36114ae967cecf4217eccd2f36def397b3a7fda63a6ecb9cc5df1'
$rcptF='0573a43b804192e118d5a7c6364a123f7526db88382ba3ed42a4a136f7c120a3'
$script:issueF=$null
function Confirm-PhaseF {
  foreach($p in @(@($entryF,'c4d4659f2d5d6c4d6dac15f1c2b8b5e99171b424c4abf26035426b9f69b99b6e'),
    @($attachF,'6c9675c512b9ef8cba9a650e289785e45bfb17178d9104c457aa3426eaa8c1bf'),
    @((Join-Path $fx 'annex_run07.py'),'a117ec5c0f98ac111bb4172cc895a25c69f1fe3471b539102dd3b81bdb4bf2a9'),
    @($orderF,$mdF),@($ackF,$rcptF))){
    if((Get-FileHash -LiteralPath $p[0]).Hash -ne $p[1]){throw 'pin'}
  }
}
try{
  Confirm-PhaseF
  . $attachF -Holder $Holder -PrePin 'c1352278b3559a6cfed491a0aa4663f72dd47d50a5dfab227c246c7a4f9d9ff3'
  Confirm-PhaseF
  if($script:issueF.Count -ne 2 -or $script:issueF.AccessSha -cnotmatch '^[a-f0-9]{64}$' -or $script:issueF.AccessReceiptSha -cnotmatch '^[a-f0-9]{64}$'){throw 'private'}
  . $entryF
  $fArgs=$script:issueF
  '30H attachment accepted. Entering original guarded function '+[DateTimeOffset]::Now.ToString('o')
  Invoke-Nd29Q07Custody -OrderName 'ND_RUN_30H.md' -OrderSha $mdF -ReceiptSha $rcptF @fArgs -Issue
  '30H guarded function exited '+[DateTimeOffset]::Now.ToString('o')
  Confirm-PhaseF
}catch{
  "STOP "+[DateTimeOffset]::Now.ToString('o')+" line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)"
  exit 1
}
