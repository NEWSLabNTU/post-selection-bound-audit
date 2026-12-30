# New trusted PowerShell, original custodian only. Dot-source after external pin check.
$ErrorActionPreference='Stop'
$ndSupportDir=$PSScriptRoot
function Invoke-Nd29Q06 {
 [CmdletBinding()]
 param([string]$OrderName,[string]$OrderSha,[string]$ReceiptSha,[string]$AccessSha,[string]$AccessReceiptSha,[switch]$Issue)
 $ErrorActionPreference='Stop'
 $topQ=[IO.DirectoryInfo]::new($ndSupportDir)
 for($i=0;$i -lt 10;$i++){$topQ=$topQ.Parent}
 $scriptHold=Join-Path $topQ.FullName 'preflight\hold.ps1'
 $entryQ=Join-Path $ndSupportDir 'pack6_r2.py'
 $wrapperPin='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'

 if((Get-FileHash -LiteralPath $scriptHold).Hash -ne '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'){throw 'holder'}
 . $scriptHold
 $python=(Get-Command python -CommandType Application|Select-Object -First 1).Source
 function Read-QStage($op,$rc){
   if((Get-FileHash -LiteralPath $entryQ).Hash -ne 'dbd1d7dbea391e684bf4ef1a22d83b8cd2b0c20f75fcfb40d4032f37b0953bff'){throw 'binder'}
   $argsQ=ConvertTo-Json -InputObject @($op,$OrderName,$OrderSha,$ReceiptSha,$requestQ,$rc,@($AccessSha,$AccessReceiptSha)) -Compress
   $resultQ=$argsQ | & $python -I -B -X utf8 $entryQ
   if($LASTEXITCODE -ne 0){throw 'receipt'}
   return $resultQ
 }
 Invoke-HeldAudit {
   param($original,$previous)
   $homeQ=[IO.Path]::GetDirectoryName($previous)
   $tagQ=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($sid+'|P12_ND_29Q_AUDIT06|control-supervise'))).Replace('-','').Substring(0,20)
   $domainQ=Join-Path $homeQ $tagQ
   $logQ=Join-Path $domainQ 'ssh_log'
   $instanceQ=Join-Path $domainQ 'ssh_log.py'
   $requestQ=Join-Path $domainQ 'scope.txt'
   $baseQ=Join-Path $domainQ 'binding'
   $guardQ=Join-Path $domainQ 'exclusive'
   $usedQ=Join-Path $domainQ 'P12_ND_29Q06.consumed'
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
       Confirm-Public 'request' ([IO.File]::ReadAllText($requestQ) -ceq 'NDPNet|control-supervise|P12_ND_29Q06|P12_ND_29Q_AUDIT06|1')
     }
     Confirm-QSupport
     Confirm-Public 'unused' ((!(Test-Path -LiteralPath $usedQ)) -and [IO.Directory]::GetFileSystemEntries($logQ).Length -eq 0)
     if($Issue){
       foreach($item in @('ACCESS_Q.md','CLAIMS_ACCESS_Q.txt','ACCESS_ISSUE.md','CLAIMS_ACCESS_ISSUE.txt','holder.json','review.json','desk.json','registry.json')){
         $f=Join-Path $domainQ $item
         Confirm-PrivateObject $f $false
         $hs.Add([NdpOChain]::Hold($f,$false))
       }
       $reply=Read-QStage 'before' $null
       if($reply -cnotmatch '^(\d+) ([0-9a-f]{64})
       Confirm-QSupport
       if(([IO.Directory]::GetFileSystemEntries($logQ).Length -ne 0) -or [DateTimeOffset]::UtcNow.ToUnixTimeSeconds() -ge [long]$untilQ){throw 'changed'}
       $markQ=ConvertTo-Json -InputObject @('NDPNet','control-supervise','P12_ND_29Q06','P12_ND_29Q_AUDIT06',1,$OrderName,$OrderSha,$ReceiptSha,$requestPin) -Compress
       Write-ExclusiveBytes $usedQ ([Text.Encoding]::UTF8.GetBytes($markQ))
       if([DateTimeOffset]::UtcNow.ToUnixTimeSeconds() -ge [long]$untilQ){throw 'expired'}
       & $python -I -B -X utf8 $instanceQ '10.4.42.241' --script $cmdQ --timeout 172800 *> $null
       $rcQ=$LASTEXITCODE
       if((Read-QStage 'after' $rcQ) -cne 'ND_FOREGROUND_RETURNED'){throw 'post'}
       Confirm-QSupport
       Write-Output 'ND_FOREGROUND_RETURNED'
     }
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
}){throw 'window'}
       $untilQ=$Matches[1]
       $requestPin=$Matches[2]
       $cmdQ=Join-Path $domainQ 'request.sh'
       Confirm-PrivateObject $cmdQ $false
       $hs.Add([NdpOChain]::Hold($cmdQ,$false))
       if((Get-FileHash -LiteralPath $cmdQ).Hash -ne $requestPin){throw 'command'}
       Confirm-QSupport
       $markQ=ConvertTo-Json -InputObject @('NDPNet','support8','P12_ND_29Q06','ND29Q3-local',1,$OrderName,$OrderSha,$ReceiptSha,$requestPin) -Compress
       Write-ExclusiveBytes $usedQ ([Text.Encoding]::UTF8.GetBytes($markQ))
       if([DateTimeOffset]::UtcNow.ToUnixTimeSeconds() -ge [long]$untilQ){throw 'expired'}
       & $python -I -B -X utf8 $instanceQ '10.4.42.241' --script $requestQ --timeout 180 *> $null
       $rcQ=$LASTEXITCODE
       if((Read-QStage 'after' $rcQ) -cne 'ND_FOREGROUND_RETURNED'){throw 'post'}
       Confirm-QSupport
       Write-Output 'ND_FOREGROUND_RETURNED'
     }
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
}
