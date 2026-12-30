param([string]$Holder)
$ErrorActionPreference='Stop'
$rootSW=$PSScriptRoot
$genQ=Join-Path $rootSW 'access6.py'
$gateQ='cl958_reviewer_tools_v6\r3\gate_all.py'
try{
 if((Get-FileHash $Holder).Hash -ne '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'){throw 'holder'}
 . $Holder
 $wrapperPin='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'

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
     $docQ=Join-Path $domainQ 'ACCESS_Q.md'
     $ackQ=Join-Path $domainQ 'CLAIMS_ACCESS_Q.txt'
     $outQ=Join-Path $domainQ 'gate.txt'
     $pinQ=Join-Path $domainQ 'draft.pin'
     foreach($v in @($docQ,$outQ,$pinQ)){
       Confirm-PrivateObject $v $false
       $hd=[NdpOChain]::Hold($v,$false)
       $hs.Add($hd)
       [void][NdpOChain]::Id($hd,$false)
     }
     $readOnly=@([IO.File]::ReadAllLines($docQ)|Where-Object {$_ -like 'READ | 241 | *'})
     $fail=@([IO.File]::ReadAllLines($outQ)|Where-Object {$_ -like 'REFUSE RUN *'})
     foreach($row in $fail){
        for($j=0;$j -lt $readOnly.Count;$j++){
          $word=$readOnly[$j].Split('|')[2].Trim()
          if($row.Contains('READ-only '+$word+' on 241')){"target ordinal $j"}
        }
     }
     foreach($item in @($docQ,$outQ,$pinQ,$ackQ,"$docQ.nowfill")){ "created="+(Test-Path -LiteralPath $item) }
     "unchanged="+((Get-FileHash $docQ).Hash -eq [IO.File]::ReadAllText($pinQ))
     Confirm-QSupport
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
