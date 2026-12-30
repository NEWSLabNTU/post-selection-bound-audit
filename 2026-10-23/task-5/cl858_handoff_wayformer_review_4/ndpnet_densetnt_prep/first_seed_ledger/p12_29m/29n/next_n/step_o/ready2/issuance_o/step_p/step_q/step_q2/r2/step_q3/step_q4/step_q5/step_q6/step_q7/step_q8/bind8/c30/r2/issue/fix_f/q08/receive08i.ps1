param([string]$Holder)
$ErrorActionPreference='Stop'
$fx=$PSScriptRoot
$wF=$fx
$attachF=Join-Path $fx 'attach_run08i.ps1'
$entryF=Join-Path $wF 'dispatch08i.ps1'
$orderF='cl_mainline_coord_resume_20261226\takeover\ND_RUN_30I.md'
$ackF='cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_RUN_30I.txt'
$mdF='e24b7bd8c66f10de0bd0894f9c21e6ff8acfc459dc051b5d9117cabd88a6e49f'
$rcptF='b83811c92c56992eefcfe92eaf4dc9e88924c4e3baeca2f10a3f9896eda58cbe'
$script:issueF=$null
function Confirm-PhaseF {
  foreach($p in @(@($entryF,'79460a3e7b69f47234ea3aa1777517ce7142bceffa35eb1d17c8816459e722b1'),
    @($attachF,'fa9383b680711ebc3d0f3a0926993b657933d51daee9debcb30fd50613338747'),
    @((Join-Path $fx 'annex_run08i.py'),'42acde4783ceac0744c04bd8b096d00d99633a021046d6c085434d87a0b14fa8'),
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
