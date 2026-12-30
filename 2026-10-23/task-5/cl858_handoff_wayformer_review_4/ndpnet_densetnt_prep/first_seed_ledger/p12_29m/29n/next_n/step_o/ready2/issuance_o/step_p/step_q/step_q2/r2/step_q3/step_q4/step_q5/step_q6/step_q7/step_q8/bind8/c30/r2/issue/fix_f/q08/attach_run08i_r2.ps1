param([string]$Holder,[string]$PrePin)
$ErrorActionPreference='Stop'
try{
 if((Get-FileHash $Holder).Hash -ne '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'){throw 'holder'}
 . $Holder
 $wrapperPin='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'

 Invoke-HeldAudit {
   param($original,$previous)
   $homeQ=[IO.Path]::GetDirectoryName($previous)
   $tagQ=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($sid+'|P12_ND_29Q_AUDIT08|control-supervise'))).Replace('-','').Substring(0,20)
   $domainQ=Join-Path $homeQ $tagQ
   $logQ=Join-Path $domainQ 'ssh_log'
   $instanceQ=Join-Path $domainQ 'ssh_log.py'
   $requestQ=Join-Path $domainQ 'scope.txt'
   $baseQ=Join-Path $domainQ 'binding'
   $guardQ=Join-Path $domainQ 'exclusive'
   $usedQ=Join-Path $domainQ 'P12_ND_29Q08.consumed'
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
       Confirm-Public 'request' ([IO.File]::ReadAllText($requestQ) -ceq 'NDPNet|control-supervise|P12_ND_29Q08|P12_ND_29Q_AUDIT08|1')
     }
     Confirm-QSupport
     Confirm-Public 'unused' ((!(Test-Path -LiteralPath $usedQ)) -and [IO.Directory]::GetFileSystemEntries($logQ).Length -eq 0)
     foreach($v8 in @('mapped_29q06.json','two_original_29q06.json','ACCESS_Q.md','CLAIMS_ACCESS_Q.txt','ACCESS_Q8.md','CLAIMS_ACCESS_Q8.txt','review_30i2.stage','keeper_30i2.stage')){
       $p8=Join-Path $domainQ $v8
       Confirm-PrivateObject $p8 $false
       $h8=[NdpOChain]::Hold($p8,$false)
       $hs.Add($h8)
       [void][NdpOChain]::Id($h8,$false)
     }
     Confirm-Public 'no-command' (!(Test-Path -LiteralPath (Join-Path $domainQ 'request.sh')))
     $gateQ='cl958_reviewer_tools_v6\r3\gate_all.py'
     $genQ=Join-Path $PSScriptRoot 'annex_run08i_r2.py'
     $docQ=Join-Path $domainQ 'ACCESS_ISSUE.md'
     $ackQ=Join-Path $domainQ 'CLAIMS_ACCESS_ISSUE.txt'
     $pinQ=Join-Path $domainQ 'draftF.pin'
     $outQ=Join-Path $domainQ 'gateF.txt'
     $copyQ=Join-Path $domainQ 'command.guard'
     function Test-NdFFile($pF){
        Confirm-PrivateObject $pF $false
        $handleF=[NdpOChain]::Hold($pF,$false)
        $hs.Add($handleF)
        [void][NdpOChain]::Id($handleF,$false)
     }
     foreach($name in @('ACCESS_ISSUE.static','holder.json','review.json','desk.json','registry.json')){
        Test-NdFFile (Join-Path $domainQ $name)
     }
     $witQ=Join-Path $domainQ 'role_binding.guard'
     Test-NdFFile $copyQ
     Test-NdFFile $witQ
     $formerQ=@($docQ,$ackQ,$outQ,$pinQ,"$docQ.nowfill")
     $snapQ=@{}
     function Get-OldFIdentity($fileF){
       Confirm-PrivateObject $fileF $false
       $infoF=Get-Item -LiteralPath $fileF -Force
       if(($infoF.Attributes -band [IO.FileAttributes]::ReparsePoint) -or $infoF.PSIsContainer -or $infoF.DirectoryName -cne $domainQ -or $infoF.FullName -cne $fileF){throw 'path'}
       $handleF=[NdpOChain]::Hold($fileF,$false)
       try{return ([NdpOChain]::Id($handleF,$false)+'|'+(Get-FileHash -LiteralPath $fileF).Hash+'|'+(Get-Acl -LiteralPath $fileF).Sddl)}
       finally{$handleF.Dispose()}
     }
     Confirm-Public 'absolute' ([IO.Path]::IsPathFullyQualified($domainQ) -and [IO.Path]::GetFullPath($domainQ) -ceq $domainQ)
     foreach($oldQ in $formerQ){
       Confirm-Public 'archive-free' (!(Test-Path -LiteralPath ($oldQ+'.reject1')))
       $snapQ[$oldQ]=@(Get-OldFIdentity $oldQ)[-1]
     }
     Confirm-Public 'first-refusal' ((Get-Content -LiteralPath $ackQ -Tail 1) -ceq 'RESULT: REFUSE' -and (Get-Content -LiteralPath $ackQ -Head 2)[1] -ceq ('draft sha256 after fill: '+(Get-FileHash -LiteralPath $docQ).Hash.ToLower()) -and (Select-String -LiteralPath $outQ -Pattern '^P10 line 7\b' -Quiet) -and (Select-String -LiteralPath $outQ -Pattern '^line 7: expectation without claim' -Quiet))
     Confirm-QSupport
     Confirm-Public 'unused' ((!(Test-Path -LiteralPath $usedQ)) -and [IO.Directory]::GetFileSystemEntries($logQ).Length -eq 0 -and !(Test-Path -LiteralPath (Join-Path $domainQ 'request.sh')))
     foreach($oldQ in $formerQ){
       $destQ=$oldQ+'.reject1'
       if((Test-Path -LiteralPath $destQ) -or @(Get-OldFIdentity $oldQ)[-1] -cne $snapQ[$oldQ]){throw 'changed'}
       Rename-Item -LiteralPath $oldQ -NewName ([IO.Path]::GetFileName($destQ)) -ErrorAction Stop
       Test-NdFFile $destQ
       Confirm-Public 'preserved' (@(Get-OldFIdentity $destQ)[-1] -ceq $snapQ[$oldQ])
     }
     foreach($file in $formerQ){
        Confirm-Public 'fresh' (!(Test-Path -LiteralPath $file))
     }
     function Test-NdFPage($phase){
        Confirm-Public 'generator' ((Get-FileHash $genQ).Hash -eq '850a4e2f45939ee1b35256c55cff2485cd0e7d53ef5a3f8c33f49c568987a9ac')
        ConvertTo-Json -InputObject $domainQ -Compress | python -I -B -X utf8 $genQ $phase $PrePin
        Confirm-Public $phase ($LASTEXITCODE -eq 0)
     }
     Test-NdFPage 'draft'
     Test-NdFFile $pinQ
     Confirm-PrivateObject $docQ $false
     $wantQ=Get-Content -LiteralPath $pinQ
     Confirm-Public 'draft-id' ((Get-FileHash $docQ).Hash -eq $wantQ)
     Confirm-Public 'gate' ((Get-FileHash $gateQ).Hash -eq '9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
     python -B -X utf8 $gateQ $docQ --t5 (Get-Location).Path --expect-sha $wantQ *> $outQ
     $codeQ=$LASTEXITCODE
     "v6 observed=$codeQ expected=0"
     if($codeQ -ne 0){throw 'gate'}
     foreach($file in @($docQ,$ackQ,$outQ,"$docQ.nowfill")){Test-NdFFile $file}
     Confirm-Public 'access' ([bool](Select-String -LiteralPath $outQ -Pattern 'SUMMARY entries=\d+ refusals=0'))
     Confirm-Public 'bound' ([bool](Select-String -LiteralPath $outQ -Pattern 'SUMMARY bound=37 refusals=0'))
     Test-NdFPage 'readback'
     Confirm-Public 'unused' ((!(Test-Path -LiteralPath $usedQ)) -and [IO.Directory]::GetFileSystemEntries($logQ).Length -eq 0 -and !(Test-Path -LiteralPath (Join-Path $domainQ 'request.sh')))
     $script:issueF=@{AccessSha=(Get-FileHash $docQ).Hash.ToLower();AccessReceiptSha=(Get-FileHash $ackQ).Hash.ToLower()}
     Confirm-QSupport
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
