param([string]$Holder)
$ErrorActionPreference='Stop'
$fx=$PSScriptRoot
$wF=$fx
$attachF=Join-Path $fx 'attach_run08i_r2.ps1'
$entryF=Join-Path $wF 'dispatch08i.ps1'
$orderF='cl_mainline_coord_resume_20261226\takeover\ND_RUN_30I.md'
$ackF='cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_RUN_30I.txt'
$mdF='e24b7bd8c66f10de0bd0894f9c21e6ff8acfc459dc051b5d9117cabd88a6e49f'
$rcptF='b83811c92c56992eefcfe92eaf4dc9e88924c4e3baeca2f10a3f9896eda58cbe'
$script:issueF=$null
function Confirm-PhaseF {
  foreach($p in @(@($entryF,'79460a3e7b69f47234ea3aa1777517ce7142bceffa35eb1d17c8816459e722b1'),
    @($attachF,'a969997b2f4a698711158fb0c1e684cef5274682e62648dfe2545619baf98497'),
    @((Join-Path $fx 'annex_run08i_r2.py'),'850a4e2f45939ee1b35256c55cff2485cd0e7d53ef5a3f8c33f49c568987a9ac'),
    @($orderF,$mdF),@($ackF,$rcptF))){
    if((Get-FileHash -LiteralPath $p[0]).Hash -ne $p[1]){throw 'pin'}
  }
}
try{
  Confirm-PhaseF
  . $attachF -Holder $Holder -PrePin 'bcf9db6b02cbc46edfb3dfdc59705c4239913be39d8a7ad805de867a80f0fc70'
  Confirm-PhaseF
  if($script:issueF.Count -ne 2 -or $script:issueF.AccessSha -cnotmatch '^[a-f0-9]{64}$' -or $script:issueF.AccessReceiptSha -cnotmatch '^[a-f0-9]{64}$'){throw 'private'}
  . $entryF
  $fArgs=$script:issueF
  '30I attachment accepted. Entering original guarded function '+[DateTimeOffset]::Now.ToString('o')
  Invoke-Nd29Q08Custody -OrderName 'ND_RUN_30I.md' -OrderSha $mdF -ReceiptSha $rcptF @fArgs -Issue
  '30I guarded function exited '+[DateTimeOffset]::Now.ToString('o')
  Confirm-PhaseF
}catch{
  "STOP "+[DateTimeOffset]::Now.ToString('o')+" line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)"
  exit 1
}
