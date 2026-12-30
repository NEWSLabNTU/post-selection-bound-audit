param([string]$Holder)
$ErrorActionPreference='Stop'
$rootSW=$PSScriptRoot
$genQ=Join-Path $rootSW 'access_q.py'
$gateQ='cl958_reviewer_tools_v6\r3\gate_all.py'
try{
 if((Get-FileHash $Holder).Hash -ne '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'){throw 'holder'}
 . $Holder
 $wrapperPin='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
 $requestPin='1d131d439c1d6ff8cbab8120d9e288870998c178d0943c27d8d3ecf00c79d59c'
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
     $docQ=Join-Path $domainQ 'ACCESS_Q_R2.md'
     $ackQ=Join-Path $domainQ 'CLAIMS_ACCESS_Q_R2.txt'
     $outQ=Join-Path $domainQ 'gateR2.txt'
     $pinQ=Join-Path $domainQ 'draftR2.pin'
     foreach($file in @($docQ,$ackQ,$outQ,$pinQ,"$docQ.nowfill")){Confirm-Public 'fresh' (!(Test-Path -LiteralPath $file))}
     function Test-NdAnnex($phase){
        Confirm-Public 'generator' ((Get-FileHash $genQ).Hash -eq 'a7abcbe2a8c263b774897d7b77632d653ad78fe03431d639cb322214f214b6b1')
        ConvertTo-Json -InputObject @($domainQ,$homeQ) -Compress | python -I -B -X utf8 $genQ $phase
        Confirm-Public $phase ($LASTEXITCODE -eq 0)
     }
     Test-NdAnnex 'draft'
     Confirm-PrivateObject $docQ $false
     $wantQ=Get-Content -LiteralPath $pinQ
     Confirm-Public 'draft' ((Get-FileHash $docQ).Hash -eq $wantQ)
     Confirm-Public 'gate' ((Get-FileHash $gateQ).Hash -eq '9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
     python -B -X utf8 $gateQ $docQ --t5 (Get-Location).Path --expect-sha $wantQ *> $outQ
     $codeQ=$LASTEXITCODE
     "v6 observed=$codeQ expected=0"
     if($codeQ -ne 0){throw 'gate'}
     foreach($file in @($docQ,$ackQ,$outQ,$pinQ,"$docQ.nowfill")){Confirm-PrivateObject $file $false}
     Confirm-Public 'access' ([bool](Select-String -LiteralPath $outQ -Pattern 'SUMMARY entries=\d+ refusals=0'))
     Confirm-Public 'bound' ([bool](Select-String -LiteralPath $outQ -Pattern 'SUMMARY bound=10 refusals=0'))
     Test-NdAnnex 'readback'
     Confirm-QSupport
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
