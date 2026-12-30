param([string]$Holder)
$ErrorActionPreference='Stop'
$rootSW=$PSScriptRoot
$genQ=Join-Path $rootSW 'access7.py'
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
     Confirm-Public 'absolute' ([IO.Path]::IsPathRooted($domainQ) -and [IO.Path]::GetFullPath($domainQ) -ceq $domainQ)
     Confirm-Public 'no-issue' (!(Test-Path -LiteralPath (Join-Path $domainQ 'request.sh')) -and !(Test-Path -LiteralPath $ackQ) -and !(Test-Path -LiteralPath "$docQ.nowfill"))
     Confirm-Public 'first-pin' ((Get-FileHash -LiteralPath $docQ).Hash -eq [IO.File]::ReadAllText($pinQ))
     Confirm-Public 'first-failure' ([bool](Select-String -LiteralPath $outQ -Pattern 'SUMMARY entries=186 refusals=2'))
     $preserved=@()
     function Get-Q7Identity($p){
       $h7=[NdpOChain]::Hold($p,$false)
       try{return [NdpOChain]::Id($h7,$false)}finally{$h7.Dispose()}
     }
     foreach($p in @($docQ,$outQ,$pinQ)){
       $newName='first_refused_'+[IO.Path]::GetFileName($p)
       $next=Join-Path $domainQ $newName
       Confirm-Public 'same-parent' ([IO.Path]::GetDirectoryName($p) -ceq $domainQ -and [IO.Path]::GetDirectoryName($next) -ceq $domainQ -and !(Test-Path -LiteralPath $next))
       Confirm-PrivateObject $p $false
       $preserved+=[pscustomobject]@{From=$p;To=$next;Leaf=$newName;Id=(Get-Q7Identity $p);Pin=(Get-FileHash -LiteralPath $p).Hash;Acl=(Get-Acl -LiteralPath $p).Sddl}
     }
     Confirm-QSupport
     foreach($v in $preserved){
       Confirm-Public 'pre-rename' ((Get-Q7Identity $v.From) -ceq $v.Id -and (Get-FileHash -LiteralPath $v.From).Hash -ceq $v.Pin -and !(Test-Path -LiteralPath $v.To))
       Rename-Item -LiteralPath $v.From -NewName $v.Leaf -ErrorAction Stop
       Confirm-PrivateObject $v.To $false
       Confirm-Public 'preserved-id-sha-acl' ((Get-Q7Identity $v.To) -ceq $v.Id -and (Get-FileHash -LiteralPath $v.To).Hash -ceq $v.Pin -and (Get-Acl -LiteralPath $v.To).Sddl -ceq $v.Acl)
     }
     foreach($file in @($docQ,$ackQ,$outQ,$pinQ,"$docQ.nowfill")){Confirm-Public 'fresh' (!(Test-Path -LiteralPath $file))}
     function Test-NdAnnex($phase){
        Confirm-Public 'generator' ((Get-FileHash $genQ).Hash -eq 'e0dd5b06845c4e4dca7742da174592fd2ec60d8f1ad7f195f12469a78a4510fc')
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
