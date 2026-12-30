param([string]$Holder,[string]$OrderName,[string]$OrderSha,[string]$ReceiptSha,[switch]$Issue)
$ErrorActionPreference='Stop'
try{
 if((Get-FileHash $Holder).Hash -ne '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'){throw 'holder'}
 . $Holder
 $wrapperPin='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'

 Invoke-HeldAudit {
   param($original,$previous)
   $homeQ=[IO.Path]::GetDirectoryName($previous)
   $tagQ=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($sid+'|P12_ND_29Q_AUDIT07|control-supervise'))).Replace('-','').Substring(0,20)
   $domainQ=Join-Path $homeQ $tagQ
   $logQ=Join-Path $domainQ 'ssh_log'
   $instanceQ=Join-Path $domainQ 'ssh_log.py'
   $requestQ=Join-Path $domainQ 'scope.txt'
   $baseQ=Join-Path $domainQ 'binding'
   $guardQ=Join-Path $domainQ 'exclusive'
   $usedQ=Join-Path $domainQ 'P12_ND_29Q07.consumed'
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
       Confirm-Public 'request' ([IO.File]::ReadAllText($requestQ) -ceq 'NDPNet|control-supervise|P12_ND_29Q07|P12_ND_29Q_AUDIT07|1')
     }
     Confirm-QSupport
     $srcF=Join-Path $PSScriptRoot 'observe07.sh'
     $expectedF='4d644d05f1d3d6bff3747695813a138dfd2ebd4ce895da07fbd11e4142edd3ae'
     $srcHandleF=[NdpOChain]::Hold($srcF,$false)
     $hs.Add($srcHandleF)
     [void][NdpOChain]::Id($srcHandleF,$false)
     Confirm-Public 'bound-read' ((Get-FileHash -LiteralPath $srcF).Hash -eq $expectedF)
     $doneF=Join-Path $domainQ 'ND07_ADMIN02.consumed'
     $idxF=Join-Path $logQ 'index.jsonl'
     $oneF=Join-Path $logQ '0001_10.4.42.241'
     $twoF=Join-Path $logQ '0002_10.4.42.241'
     foreach($leafF in @($oneF,$idxF,$usedQ,(Join-Path $oneF 'meta.json'))){
       Confirm-PrivateObject $leafF $false
       if(([IO.File]::GetAttributes($leafF) -band [IO.FileAttributes]::ReparsePoint) -ne 0){throw 'link'}
     }
     $oldF=[IO.File]::ReadAllText((Join-Path $oneF 'meta.json'))|ConvertFrom-Json -DateKind String
     $idx1F=[IO.File]::ReadAllLines($idxF)
     $markF=[IO.File]::ReadAllText($usedQ)|ConvertFrom-Json
     Confirm-Public 'consumed-business' ($markF.Count -eq 9 -and $markF[2] -ceq 'P12_ND_29Q07' -and $markF[3] -ceq 'P12_ND_29Q_AUDIT07' -and $markF[4] -eq 1 -and $markF[6] -ceq 'fcaa3fc340d36114ae967cecf4217eccd2f36def397b3a7fda63a6ecb9cc5df1' -and $markF[8] -ceq $oldF.request_sha256)
     Confirm-Public 'one-final' ($idx1F.Count -eq 1 -and $oldF.n -eq 1 -and $oldF.rc -eq 1 -and $oldF.host -ceq '10.4.42.241' -and $oldF.end -and ($oldF|ConvertTo-Json -Compress) -ceq (($idx1F[0]|ConvertFrom-Json -DateKind String)|ConvertTo-Json -Compress))
     Confirm-Public 'unused-admin' (([IO.Directory]::GetFileSystemEntries($logQ).Length -eq 2) -and !(Test-Path -LiteralPath $twoF) -and !(Test-Path -LiteralPath $doneF))
     function Hold-Read07($leaf){
       $p=Join-Path $domainQ $leaf
       Confirm-PrivateObject $p $false
       $item=[NdpOChain]::Hold($p,$false)
       $hs.Add($item)
       [void][NdpOChain]::Id($item,$false)
     }
     Hold-Read07 'gate_admin07.txt'
     foreach($l in (Get-Content -LiteralPath (Join-Path $domainQ 'gate_admin07.txt') -Encoding UTF8)){
       if($l -match '^(SUMMARY entries=\d+ refusals=\d+|SUMMARY bound=\d+ refusals=\d+|flags: \d+|RESULT: (REFUSE|PASS))$'){$Matches[1]}
       elseif($l -match '^(P\d+) line (\d+):'){"$($Matches[1]) line $($Matches[2])"}
       elseif($l -match '^REFUSE (C\d+) .*has newer siblings:'){"superseded "+$Matches[1]}
       elseif($l -match '^REFUSE RUN .*names READ-only'){'access run readonly conflict'}
       elseif($l -match '^REFUSE RUN .*under no WRITE or READ'){'access run uncovered path'}
       elseif($l -match '^REFUSE RUN script not found'){'access script missing'}
       elseif($l -match '^REFUSE'){'other access refusal'}
       elseif($l -match '^line (\d+): (code assertion without claim|expectation without claim|line reference without claim|digest|typed time|tag|status of another line)'){"line "+$Matches[1]+" "+$Matches[2]}
       elseif($l -match '^(C\d+) (REFUSED|ERROR|UNKNOWN KIND)'){$Matches[1]+' '+$Matches[2]}
       elseif($l -match '^claim (C\d+) failed'){'claim failure '+$Matches[1]}
       elseif($l -match '^(P\d+)(?:[: ]|$)'){$Matches[1]}
       elseif($l -match '^([A-Za-z]+Error):'){$Matches[1]}
     }
     Confirm-QSupport
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'LOCAL_DIAG_COMPLETE'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}