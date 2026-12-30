param([string]$Holder)
$ErrorActionPreference='Stop'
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
     Confirm-Public 'used' (Test-Path -LiteralPath $usedQ)
     $auditF=Join-Path $PSScriptRoot 'review_f.py'
     Confirm-Public 'reader' ((Get-FileHash $auditF).Hash -eq '982f7490b57df19fc0bc73f1aa649433eeb16d40b33316d42523eff1bf58b01b')
     $callF=Join-Path $logQ '0001_10.4.42.241'
     # The per-call leaf is created by the wrapper under the pinned, protected log. Check its inherited sole-owner ACL and exact directory identity. The audit root remains protected.
if(Test-Path -LiteralPath $callF){
  Confirm-PrivateObject $callF $false
  $aF=Get-Acl -LiteralPath $callF
  $rF=$aF.GetAccessRules($true,$true,[Security.Principal.SecurityIdentifier])
  Confirm-Public 'dedicated-child' ([int]$rF[0].InheritanceFlags -eq 3 -and ($aF.AreAccessRulesProtected -or $rF[0].IsInherited))
  $dirF=[NdpOChain]::Hold($callF,$true)
  $hs.Add($dirF)
  [void][NdpOChain]::Id($dirF,$true)
}
     foreach($pF in @($usedQ,(Join-Path $domainQ 'command.guard'),(Join-Path $domainQ 'request.sh'),(Join-Path $logQ 'index.jsonl'))+@('meta.json','request.txt','stdout.txt','stderr.txt'|ForEach-Object {Join-Path $callF $_})){
        if(Test-Path -LiteralPath $pF){
           Confirm-PrivateObject $pF $false
           $hF=[NdpOChain]::Hold($pF,$false)
           $hs.Add($hF)
           [void][NdpOChain]::Id($hF,$false)
        }
     }
     ConvertTo-Json -InputObject $domainQ -Compress | python -IB -X utf8 $auditF
     Confirm-Public 'inspection' ($LASTEXITCODE -eq 0)
     Confirm-Public 'reader' ((Get-FileHash $auditF).Hash -eq '982f7490b57df19fc0bc73f1aa649433eeb16d40b33316d42523eff1bf58b01b')
     Confirm-QSupport
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
