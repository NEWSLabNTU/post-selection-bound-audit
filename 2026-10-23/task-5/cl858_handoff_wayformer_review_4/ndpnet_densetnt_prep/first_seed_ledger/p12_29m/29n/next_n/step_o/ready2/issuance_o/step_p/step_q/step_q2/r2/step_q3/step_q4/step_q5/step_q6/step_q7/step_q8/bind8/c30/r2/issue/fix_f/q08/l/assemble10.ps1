param([string]$Holder,[string]$Terms,[string]$TermsPin,[string]$Debit,[string]$DebitPin)
$ErrorActionPreference='Stop'
try{
 if((Get-FileHash $Holder).Hash -ne '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'){throw 'holder'}
 . $Holder
 $wrapperPin='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'

 Invoke-HeldAudit {
   param($original,$previous)
   $homeQ=[IO.Path]::GetDirectoryName($previous)
   $tagQ=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($sid+'|P12_ND_29Q_AUDIT10|control-supervise'))).Replace('-','').Substring(0,20)
   $domainQ=Join-Path $homeQ $tagQ
   $logQ=Join-Path $domainQ 'ssh_log'
   $instanceQ=Join-Path $domainQ 'ssh_log.py'
   $requestQ=Join-Path $domainQ 'scope.txt'
   $baseQ=Join-Path $domainQ 'binding'
   $guardQ=Join-Path $domainQ 'exclusive'
   $usedQ=Join-Path $domainQ 'P12_ND_29Q10.consumed'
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
       Confirm-Public 'request' ([IO.File]::ReadAllText($requestQ) -ceq 'NDPNet|control-supervise|P12_ND_29Q10|P12_ND_29Q_AUDIT10|1')
     }
     Confirm-QSupport
     Confirm-Public 'unused' ((!(Test-Path -LiteralPath $usedQ)) -and [IO.Directory]::GetFileSystemEntries($logQ).Length -eq 0)
     foreach($v8 in @('projection_30l.stage','mapped_29q06.json','two_original_29q06.json','ACCESS_Q.md','CLAIMS_ACCESS_Q.txt','ACCESS_Q8.md','CLAIMS_ACCESS_Q8.txt','review_30l.stage','keeper_30l.stage')){
       $p8=Join-Path $domainQ $v8
       Confirm-PrivateObject $p8 $false
       $h8=[NdpOChain]::Hold($p8,$false)
       $hs.Add($h8)
       [void][NdpOChain]::Id($h8,$false)
     }
     Confirm-Public 'no-command' (!(Test-Path -LiteralPath (Join-Path $domainQ 'request.sh')))
     $pQ=Join-Path $PSScriptRoot 'assemble10.py'
     Confirm-Public 'source' ((Get-FileHash $pQ).Hash -eq 'd096323b5d8eaa1668b57ecf8ddd5a5903f3193ac0db97361f37e626becfcd9c')
     $filesQ=@('holder.json','desk.json','review.json','registry.json')
     foreach($nameQ in ($filesQ+@('ACCESS_ISSUE.md','CLAIMS_ACCESS_ISSUE.txt'))){
       Confirm-Public 'new-file' (!(Test-Path -LiteralPath (Join-Path $domainQ $nameQ)))
     }
     $staticQ=Join-Path $domainQ 'ACCESS_ISSUE.static'
     Confirm-PrivateObject $staticQ $false
     $checkQ=[NdpOChain]::Hold($staticQ,$false)
     $hs.Add($checkQ)
     [void][NdpOChain]::Id($checkQ,$false)
     ConvertTo-Json -InputObject $domainQ -Compress | python -IB -X utf8 $pQ stage $Terms $TermsPin $Debit $DebitPin
     Confirm-Public 'assembly' ($LASTEXITCODE -eq 0)
     foreach($nameQ in $filesQ){
       $fQ=Join-Path $domainQ $nameQ
       Confirm-PrivateObject $fQ $false
       $checkQ=[NdpOChain]::Hold($fQ,$false)
       $hs.Add($checkQ)
       [void][NdpOChain]::Id($checkQ,$false)
     }
     Confirm-Public 'unused' ((!(Test-Path -LiteralPath $usedQ)) -and [IO.Directory]::GetFileSystemEntries($logQ).Length -eq 0 -and !(Test-Path -LiteralPath (Join-Path $domainQ 'request.sh')))
     Confirm-QSupport
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
