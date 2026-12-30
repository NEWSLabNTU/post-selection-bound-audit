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
     $py8=Join-Path $rootSW 'recover8.py'
     $twoQ=Join-Path $domainQ 'two_original_29q06.json'
     $mapQ=Join-Path $domainQ 'mapped_29q06.json'
     Confirm-Public 'no-preexisting' (!(Test-Path -LiteralPath $mapQ))
     Confirm-PrivateObject $twoQ $false
     $proofHandle=[NdpOChain]::Hold($twoQ,$false)
     $hs.Add($proofHandle)
     [void][NdpOChain]::Id($proofHandle,$false)
     $roots8=@($domainQ)
     foreach($j8 in 0,1){
       $salt8=@('|ND29Q3|support-only','|ND29Q5|side-only')[$j8]
       $leaf8=@('support_only.sh','side_only.sh')[$j8]
       $tag8=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($sid+$salt8))).Replace('-','').Substring(0,20)
       $old8=Join-Path $homeQ $tag8
       $roots8+=$old8
       $log8=Join-Path $old8 'ssh_log'
       $mutex8=Join-Path $old8 'exclusive'
       $wrapper8=Join-Path $old8 'ssh_log.py'
       $script8=Join-Path $old8 $leaf8
       $base8=Join-Path $old8 'binding'
       $call8=Join-Path $log8 '0001_10.4.42.241'
       $ids8=@()
       foreach($p8 in @($old8,$log8,$mutex8,$wrapper8,$script8,$base8,$call8,(Join-Path $log8 'index.jsonl'),(Join-Path $call8 'meta.json'),(Join-Path $call8 'request.txt'),(Join-Path $call8 'stdout.txt'),(Join-Path $call8 'stderr.txt'))){
          $is8=$p8 -in @($old8,$log8,$call8)
          if($p8 -eq $call8){
            $ac8=Get-Acl -LiteralPath $p8
            $ru8=$ac8.GetAccessRules($true,$true,[Security.Principal.SecurityIdentifier])
            Confirm-Public 'inherited-only-owner' ($ac8.GetOwner([Security.Principal.SecurityIdentifier]).Value -ceq $sid -and $ru8.Count -eq 1 -and $ru8[0].IdentityReference.Value -ceq $sid -and $ru8[0].AccessControlType -eq 'Allow' -and $ru8[0].FileSystemRights -eq 'FullControl')
          }else{Confirm-PrivateObject $p8 $is8}
          if($p8 -eq $mutex8){
            if(([IO.File]::GetAttributes($p8) -band [IO.FileAttributes]::ReparsePoint) -ne 0){throw 'link'}
            $h8=[IO.File]::Open($p8,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::None)
          }else{$h8=[NdpOChain]::Hold($p8,$is8)}
          $hs.Add($h8)
          if($p8 -eq $mutex8){$id8=[NdpOChain]::Id($h8.SafeFileHandle,$is8)}else{$id8=[NdpOChain]::Id($h8,$is8)}
          if($ids8.Count -lt 5){$ids8+=$id8}
       }
       Confirm-Public 'same-original' ([IO.File]::ReadAllText($base8) -ceq ((@($ids)+$ids8) -join [char]10) -and (Get-FileHash -LiteralPath $wrapper8).Hash -eq $wrapperPin)
     }
     Confirm-Public 'verifier' ((Get-FileHash $py8).Hash -eq '03d8f35226e536f4998d300c9611cb5650879a3b13b2c50916060b5330bc793a')
     ConvertTo-Json -InputObject $roots8 -Compress | python -IB -X utf8 $py8
     Confirm-Public 'mapped' ($LASTEXITCODE -eq 0)
     Confirm-Public 'verifier-post' ((Get-FileHash $py8).Hash -eq '03d8f35226e536f4998d300c9611cb5650879a3b13b2c50916060b5330bc793a')
     Confirm-PrivateObject $mapQ $false
     Confirm-QSupport
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
