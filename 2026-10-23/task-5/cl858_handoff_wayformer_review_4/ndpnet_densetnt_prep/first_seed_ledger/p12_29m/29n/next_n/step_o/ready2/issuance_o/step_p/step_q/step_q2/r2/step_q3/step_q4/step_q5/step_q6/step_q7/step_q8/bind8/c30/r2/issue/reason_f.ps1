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
     Confirm-Public 'unused' ((!(Test-Path -LiteralPath $usedQ)) -and [IO.Directory]::GetFileSystemEntries($logQ).Length -eq 0)
     foreach($v8 in @('mapped_29q06.json','two_original_29q06.json','ACCESS_Q.md','CLAIMS_ACCESS_Q.txt','ACCESS_Q8.md','CLAIMS_ACCESS_Q8.txt','review_30c.stage','keeper_30c.stage')){
       $p8=Join-Path $domainQ $v8
       Confirm-PrivateObject $p8 $false
       $h8=[NdpOChain]::Hold($p8,$false)
       $hs.Add($h8)
       [void][NdpOChain]::Id($h8,$false)
     }
     Confirm-Public 'no-command' (!(Test-Path -LiteralPath (Join-Path $domainQ 'request.sh')))
     $outQ=Join-Path $domainQ 'gateF.txt'
     Confirm-PrivateObject $outQ $false
     $fhF=[NdpOChain]::Hold($outQ,$false)
     $hs.Add($fhF)
     [void][NdpOChain]::Id($fhF,$false)
     $linesF=Get-Content -LiteralPath $outQ -Encoding UTF8
     foreach($lineF in $linesF){
       if($lineF -match '^(SUMMARY entries=\d+ refusals=\d+|SUMMARY bound=\d+ refusals=\d+|flags: \d+|RESULT: (REFUSE|PASS))$'){$Matches[1]}
       elseif($lineF -match '^REFUSE (C\d+) .*has newer siblings:'){"superseded "+$Matches[1]}
       elseif($lineF -match '^REFUSE RUN .*names READ-only'){'access run readonly conflict'}
       elseif($lineF -match '^REFUSE RUN .*under no WRITE or READ'){'access run uncovered path'}
       elseif($lineF -match '^REFUSE RUN script not found'){'access script missing'}
       elseif($lineF -match '^REFUSE'){'other access refusal'}
       elseif($lineF -match '^line (\d+): (code assertion without claim|expectation without claim|line reference without claim|digest|typed time|tag|status of another line)'){"line "+$Matches[1]+" "+$Matches[2]}
       elseif($lineF -match '^(C\d+) (REFUSED|ERROR|UNKNOWN KIND)'){$Matches[1]+' '+$Matches[2]}
       elseif($lineF -match '^claim (C\d+) failed'){'claim failure '+$Matches[1]}
       elseif($lineF -match '^(P\d+)(?:[: ]|$)'){$Matches[1]}
       elseif($lineF -match '^([A-Za-z]+Error):'){$Matches[1]}
     }
     Confirm-Public 'still-unused' ((!(Test-Path -LiteralPath $usedQ)) -and [IO.Directory]::GetFileSystemEntries($logQ).Length -eq 0 -and !(Test-Path -LiteralPath (Join-Path $domainQ 'request.sh')))
     Confirm-QSupport
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
