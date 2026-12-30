param([string]$Holder)
$ErrorActionPreference='Stop'
$fx=$PSScriptRoot
$wF=Join-Path $fx 'c'
$attachF=Join-Path $fx 'attach_run10.ps1'
$entryF=Join-Path $wF 'dispatch10.ps1'
$orderF='cl_mainline_coord_resume_20261226\takeover\ND_RUN_30L.md'
$ackF='cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_RUN_30L.txt'
$mdF='60cfff6e2b0e427c6982e265e098ffbd7db9ffd8e386a00d8331ef4b72ead9d1'
$rcptF='1fd6b783369244667319fa90ebc51bdecd31a9f45673387f10ab380fb050f76a'
$script:issueF=$null
function Confirm-PhaseF {
  foreach($p in @(@($entryF,'74eeea199b3ee89620327fae080eca97be61b7d44883098ee04741b5ddb69553'),
    @($attachF,'b5eacb2391fea1bf0460674372ec1b4838fe6726454f659371d5c1fecd52e519'),
    @((Join-Path $fx 'annex_run10.py'),'1005d66bd1bf9ca6b3b9df8eed453bb955c5d39dd00f584395c8a27a5d4e93a1'),
    @($orderF,$mdF),@($ackF,$rcptF))){
    if((Get-FileHash -LiteralPath $p[0]).Hash -ne $p[1]){throw 'pin'}
  }
}
try{
  Confirm-PhaseF
  . $attachF -Holder $Holder -PrePin 'c95cf7cc30a003c39dac5aef3ae7bcdc26495f3e4be9c8df438dd5afffedc6fa'
  Confirm-PhaseF
  if($script:issueF.Count -ne 2 -or $script:issueF.AccessSha -cnotmatch '^[a-f0-9]{64}$' -or $script:issueF.AccessReceiptSha -cnotmatch '^[a-f0-9]{64}$'){throw 'private'}
  . $entryF
  $fArgs=$script:issueF
  '30L attachment accepted. Entering original guarded function '+[DateTimeOffset]::Now.ToString('o')
  Invoke-Nd29Q10Custody -OrderName 'ND_RUN_30L.md' -OrderSha $mdF -ReceiptSha $rcptF @fArgs -Issue
  '30L guarded function exited '+[DateTimeOffset]::Now.ToString('o')
  Confirm-PhaseF
}catch{
  "STOP "+[DateTimeOffset]::Now.ToString('o')+" line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)"
  exit 1
}
