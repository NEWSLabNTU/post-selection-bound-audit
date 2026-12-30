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
     function Hold-AdminI($itemI){
       Confirm-PrivateObject $itemI $false
       $hI=[NdpOChain]::Hold($itemI,$false)
       $hs.Add($hI)
       [void][NdpOChain]::Id($hI,$false)
     }
     $cmdI=Join-Path $domainQ 'request.sh'
     $indexI=Join-Path $logQ 'index.jsonl'
     $oneI=Join-Path $logQ '0001_10.4.42.241'
     $consI=Test-Path -LiteralPath $usedQ
     $reqI=Test-Path -LiteralPath $cmdI
     $loggedI=Test-Path -LiteralPath $indexI
     $calledI=Test-Path -LiteralPath $oneI
     "consumed=$consI request=$reqI call=$calledI index=$loggedI"
     if($consI -and $reqI){
       Hold-AdminI $usedQ
       Hold-AdminI $cmdI
       $mkI=[IO.File]::ReadAllText($usedQ)|ConvertFrom-Json
       $hashI=(Get-FileHash -LiteralPath $cmdI).Hash.ToLower()
       Confirm-Public 'mark' ($mkI.Count -eq 9 -and $mkI[2] -ceq 'P12_ND_29Q08' -and $mkI[3] -ceq 'P12_ND_29Q_AUDIT08' -and $mkI[4] -eq 1 -and $mkI[6] -ceq 'e24b7bd8c66f10de0bd0894f9c21e6ff8acfc459dc051b5d9117cabd88a6e49f' -and $mkI[8] -ceq $hashI)
       if($loggedI -and $calledI){
         Confirm-PrivateObject $oneI $false
         $hI=[NdpOChain]::Hold($oneI,$true)
         $hs.Add($hI)
         [void][NdpOChain]::Id($hI,$true)
         Hold-AdminI $indexI
         foreach($fileI in @('meta.json','request.txt','stdout.txt','stderr.txt')){Hold-AdminI (Join-Path $oneI $fileI)}
         $mI=[IO.File]::ReadAllText((Join-Path $oneI 'meta.json'))|ConvertFrom-Json -DateKind String
         $rowsI=[IO.File]::ReadAllLines($indexI)
         Confirm-Public 'meta' ($rowsI.Count -eq 1 -and $mI.n -eq 1 -and $mI.host -ceq '10.4.42.241' -and $mI.request_sha256 -ceq $hashI -and ($mI|ConvertTo-Json -Compress) -ceq (($rowsI[0]|ConvertFrom-Json -DateKind String)|ConvertTo-Json -Compress))
         if($mI.rc -isnot [long] -and $mI.rc -cne 'timeout'){throw 'rc'}
         foreach($vI in @($mI.start,$mI.end)){if($vI -cnotmatch '^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[+-]\d\d:\d\d$'){throw 'time'}}
         "01 start=$($mI.start) end=$($mI.end) rc=$($mI.rc)"
         foreach($sI in 'stdout','stderr'){
           $fileI=Join-Path $oneI ($sI+'.txt')
           Confirm-Public ($sI+'-bound') ((Get-FileHash -LiteralPath $fileI).Hash.ToLower() -ceq $mI.($sI+'_sha256'))
           "$sI empty=$((Get-Item -LiteralPath $fileI).Length -eq 0)"
         }
       }elseif(!$loggedI -and !$calledI){
         Confirm-Public 'empty-log' ([IO.Directory]::GetFileSystemEntries($logQ).Length -eq 0)
         $helperI=Join-Path $PSScriptRoot 'locate08i_offset.py'
         $pinI='8e01ab991aaf52831d03fc2f3a6e14d3b5c7ca360f52073b0313f0431b8f1866'
         if((Get-FileHash $helperI).Hash -ne $pinI){throw 'helper'}
         ConvertTo-Json -InputObject $domainQ -Compress | python -IB -X utf8 $helperI
         if($LASTEXITCODE -or (Get-FileHash $helperI).Hash -ne $pinI){throw 'helper'}
       }
     }
     Confirm-QSupport

   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'LOCAL_DIAG_COMPLETE'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
