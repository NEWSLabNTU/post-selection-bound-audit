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
     $logF=Join-Path $domainQ 'gateF.txt'
     $docF=Join-Path $domainQ 'ACCESS_ISSUE.md'
     foreach($fileF in @($docF,$logF)){
       Confirm-PrivateObject $fileF $false
       $hF=[NdpOChain]::Hold($fileF,$false)
       $hs.Add($hF)
       [void][NdpOChain]::Id($hF,$false)
     }
     foreach($lineF in (Get-Content -LiteralPath $logF -Encoding utf8)){
       if($lineF -match '^P10 line (\d+): expectation needs'){"P10 line "+$Matches[1]}
     }
     $pageF=Get-Content -LiteralPath $docF -Encoding utf8
     $valsF=@()
     foreach($nF in 247..251){
       $sF=$pageF[$nF-1]
       $kF='unclassified'
       if($sF -match '^(READ|WRITE) \| 241 \| '){$kF=$Matches[1]}
       if($sF -cmatch '\b([a-f0-9]{64})\b'){
         $vF=$Matches[1];$valsF+=$vF
         $countF=@($pageF|Where-Object {$_ -cmatch ('^C\d+ \| (sha|exec) \| .+ \| '+$vF+'$')}).Count
         "line=$nF role=$kF matching-declarations=$countF"
       }
     }
     'distinct references='+@($valsF|Sort-Object -Unique).Count
     Confirm-QSupport
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
