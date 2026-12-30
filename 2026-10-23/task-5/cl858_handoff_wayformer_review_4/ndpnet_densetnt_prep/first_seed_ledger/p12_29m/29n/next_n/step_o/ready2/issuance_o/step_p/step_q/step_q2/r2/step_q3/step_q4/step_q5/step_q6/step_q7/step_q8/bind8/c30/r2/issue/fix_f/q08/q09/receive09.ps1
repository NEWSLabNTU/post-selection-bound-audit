param([string]$Holder)
$ErrorActionPreference='Stop'
$fx=$PSScriptRoot
$wF=Join-Path $fx 'candidate_30J'
$attachF=Join-Path $fx 'attach_run09.ps1'
$entryF=Join-Path $wF 'dispatch09.ps1'
$orderF='cl_mainline_coord_resume_20261226\takeover\ND_RUN_30J.md'
$ackF='cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_RUN_30J.txt'
$mdF='d725fdc2c815bbce48fa59b922e893ce4327c99b712d7c4a8e4e032ce9caf4c4'
$rcptF='cc7be3e96be4906fce8bdc3b508c03e3fb43255b97c87ad016ac5d5db7fdb280'
$script:issueF=$null
function Confirm-PhaseF {
  foreach($p in @(@($entryF,'4d225d795302bbb32fa48c3663b5c58c4c8ce9e11f231a952cb053869429765f'),
    @($attachF,'4d18ee8e31036dbc7fc4b0484c98add2fe056b257773f3aad77f330be0b44c16'),
    @((Join-Path $fx 'annex_run09.py'),'9413b341269da259f1beb60b1f1a45002a580f77d9b976d21ce0aa88271fcad3'),
    @($orderF,$mdF),@($ackF,$rcptF))){
    if((Get-FileHash -LiteralPath $p[0]).Hash -ne $p[1]){throw 'pin'}
  }
}
try{
  Confirm-PhaseF
  . $attachF -Holder $Holder -PrePin 'ebdeb5bd5566f648f90d48e184139b8379b8f7a87d21859c94b52a12d1ad9486'
  Confirm-PhaseF
  if($script:issueF.Count -ne 2 -or $script:issueF.AccessSha -cnotmatch '^[a-f0-9]{64}$' -or $script:issueF.AccessReceiptSha -cnotmatch '^[a-f0-9]{64}$'){throw 'private'}
  . $entryF
  $fArgs=$script:issueF
  '30J attachment accepted. Entering original guarded function '+[DateTimeOffset]::Now.ToString('o')
  Invoke-Nd29Q09Custody -OrderName 'ND_RUN_30J.md' -OrderSha $mdF -ReceiptSha $rcptF @fArgs -Issue
  '30J guarded function exited '+[DateTimeOffset]::Now.ToString('o')
  Confirm-PhaseF
}catch{
  "STOP "+[DateTimeOffset]::Now.ToString('o')+" line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)"
  exit 1
}
