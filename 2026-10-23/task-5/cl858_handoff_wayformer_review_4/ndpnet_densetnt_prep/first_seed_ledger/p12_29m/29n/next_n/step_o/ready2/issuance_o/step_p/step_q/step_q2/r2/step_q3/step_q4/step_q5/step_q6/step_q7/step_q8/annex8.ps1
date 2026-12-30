param([string]$Holder)
$ErrorActionPreference='Stop'
$rootSW=$PSScriptRoot
$genQ=Join-Path $rootSW 'access8_r2.py'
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
     $docQ=Join-Path $domainQ 'ACCESS_Q8.md'
     $ackQ=Join-Path $domainQ 'CLAIMS_ACCESS_Q8.txt'
     $outQ=Join-Path $domainQ 'gate8.txt'
     $pinQ=Join-Path $domainQ 'draft8.pin'
     foreach($v8 in @('mapped_29q06.json','two_original_29q06.json','ACCESS_Q.md','CLAIMS_ACCESS_Q.txt')){
       $p8=Join-Path $domainQ $v8
       Confirm-PrivateObject $p8 $false
       $h8=[NdpOChain]::Hold($p8,$false)
       $hs.Add($h8)
       [void][NdpOChain]::Id($h8,$false)
     }
     Confirm-Public 'no-command' (!(Test-Path -LiteralPath (Join-Path $domainQ 'request.sh')))
     foreach($file in @($docQ,$ackQ,$outQ,$pinQ,"$docQ.nowfill")){Confirm-Public 'fresh' (!(Test-Path -LiteralPath $file))}
     function Test-NdAnnex($phase){
        Confirm-Public 'generator' ((Get-FileHash $genQ).Hash -eq '2a8c03e666b688e80827a1ba05e1b40bbaeb9527e797fe94e8d649657dad21e2')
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
     Confirm-Public 'bound' ([bool](Select-String -LiteralPath $outQ -Pattern 'SUMMARY bound=12 refusals=0'))
     Test-NdAnnex 'readback'
     Confirm-QSupport
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
