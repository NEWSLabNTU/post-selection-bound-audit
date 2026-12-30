# New trusted PowerShell, original custodian only. Dot-source after external pin check.
$ErrorActionPreference='Stop'
$ndSupportDir=$PSScriptRoot
function Invoke-NdSupport8 {
 [CmdletBinding()]
 param([string]$OrderName,[string]$OrderSha,[string]$ReceiptSha,[switch]$Issue)
 $ErrorActionPreference='Stop'
 $topQ=[IO.DirectoryInfo]::new($ndSupportDir)
 for($i=0;$i -lt 7;$i++){$topQ=$topQ.Parent}
 $scriptHold=Join-Path $topQ.FullName 'preflight\hold.ps1'
 $entryQ=Join-Path $ndSupportDir 'support_bind_r2.py'
 $wrapperPin='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
 $requestPin='1d131d439c1d6ff8cbab8120d9e288870998c178d0943c27d8d3ecf00c79d59c'
 if((Get-FileHash -LiteralPath $scriptHold).Hash -ne '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'){throw 'holder'}
 . $scriptHold
 $python=(Get-Command python -CommandType Application|Select-Object -First 1).Source
 function Read-QStage($op,$rc){
   if((Get-FileHash -LiteralPath $entryQ).Hash -ne 'c411fa53085c27407e95f756e0844ffdf42f9dca2ae9916b09cd1f6cd6e0209f'){throw 'binder'}
   $argsQ=ConvertTo-Json -InputObject @($op,$OrderName,$OrderSha,$ReceiptSha,$requestQ,$rc) -Compress
   $resultQ=$argsQ | & $python -I -B -X utf8 $entryQ
   if($LASTEXITCODE -ne 0){throw 'receipt'}
   return $resultQ
 }
 Invoke-HeldAudit {
   param($original,$previous)
   $homeQ=[IO.Path]::GetDirectoryName($previous)
   $tagQ=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($sid+'|ND29Q3|support-only'))).Replace('-','').Substring(0,20)
   $domainQ=Join-Path $homeQ $tagQ
   $logQ=Join-Path $domainQ 'ssh_log'
   $instanceQ=Join-Path $domainQ 'ssh_log.py'
   $requestQ=Join-Path $domainQ 'support_only.sh'
   $baseQ=Join-Path $domainQ 'binding'
   $guardQ=Join-Path $domainQ 'exclusive'
   $usedQ=Join-Path $domainQ 'ND29Q3-SW01.consumed'
   $guardHeld=$null
   $hs=[Collections.Generic.List[object]]::new()
   $keysQ=[Collections.Generic.List[string]]::new()
   try{
     foreach($file in @($domainQ,$logQ,$guardQ,$instanceQ,$requestQ,$baseQ)){
       $isDir=$file -in @($domainQ,$logQ)
       Confirm-PrivateObject $file $isDir
       if($file -eq $guardQ){
         if(([IO.File]::GetAttributes($file) -band [IO.FileAttributes]::ReparsePoint) -ne 0){throw 'link'}
         $guardHeld=[IO.File]::Open($file,[IO.FileMode]::Open,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None)
         $keysQ.Add([NdpOChain]::Id($guardHeld.SafeFileHandle,$false))
       }else{
         $handle=[NdpOChain]::Hold($file,$isDir)
         $hs.Add($handle)
         $identity=[NdpOChain]::Id($handle,$isDir)
         if($file -ne $baseQ){$keysQ.Add($identity)}
       }
     }
     function Confirm-QSupport {
       Confirm-Chain
       $txtQ=(@($ids)+@($keysQ)) -join [char]10
       Confirm-Public 'identity' ([IO.File]::ReadAllText($baseQ) -ceq $txtQ)
       Confirm-Public 'wrapper' ((Get-FileHash -LiteralPath $instanceQ).Hash -eq $wrapperPin)
       Confirm-Public 'request' ((Get-FileHash -LiteralPath $requestQ).Hash -eq $requestPin)
     }
     Confirm-QSupport
     Confirm-Public 'unused' ((!(Test-Path -LiteralPath $usedQ)) -and [IO.Directory]::GetFileSystemEntries($logQ).Length -eq 0)
     if($Issue){
       $untilQ=Read-QStage 'before' $null
       if($untilQ -notmatch '^\d+$'){throw 'window'}
       Confirm-QSupport
       $markQ=ConvertTo-Json -InputObject @('NDPNet','support8','ND29Q3-SW01','ND29Q3-local',1,$OrderName,$OrderSha,$ReceiptSha,$requestPin) -Compress
       Write-ExclusiveBytes $usedQ ([Text.Encoding]::UTF8.GetBytes($markQ))
       if([DateTimeOffset]::UtcNow.ToUnixTimeSeconds() -ge [long]$untilQ){throw 'expired'}
       & $python -I -B -X utf8 $instanceQ '10.4.42.241' --script $requestQ --timeout 180 *> $null
       $rcQ=$LASTEXITCODE
       if((Read-QStage 'after' $rcQ) -cne 'SUPPORT_READ_BACK'){throw 'post'}
       Confirm-QSupport
       Write-Output 'SUPPORT_READ_BACK'
     }
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
}
