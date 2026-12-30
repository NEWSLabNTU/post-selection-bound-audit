param([string]$Holder)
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
     foreach($v8 in @('review_30i.stage','keeper_30i.stage','mapped_29q06.json','two_original_29q06.json','ACCESS_Q.md','CLAIMS_ACCESS_Q.txt','ACCESS_Q8.md','CLAIMS_ACCESS_Q8.txt')){
       $p8=Join-Path $domainQ $v8
       Confirm-PrivateObject $p8 $false
       $h8=[NdpOChain]::Hold($p8,$false)
       $hs.Add($h8)
       [void][NdpOChain]::Id($h8,$false)
     }
     Confirm-Public 'no-command' (!(Test-Path -LiteralPath (Join-Path $domainQ 'request.sh')))
     foreach($name in @('review_30i2.stage','keeper_30i2.stage')){Confirm-Public 'free' (!(Test-Path -LiteralPath (Join-Path $domainQ $name)))}
     $proofQ=Get-Content -Raw -LiteralPath (Join-Path $domainQ 'two_original_29q06.json') -Encoding utf8|ConvertFrom-Json
     Confirm-Public 'ownership' ($proofQ.owner -ceq $sid -and $proofQ.originals.Count -eq 2)
     $billQ=Join-Path $env:T5_ROOT ((Get-Content -LiteralPath (Join-Path $env:T5_ROOT 'cl_mainline_coord_resume_20261226\takeover\ND_TWO_BYTES_29Q7.md') -Encoding UTF8|Where-Object {$_ -like 'C7926 | sha | *'}).Split('|')[2].Trim().Substring(3))
     Confirm-Public 'table' ((Get-FileHash -LiteralPath $billQ).Hash -eq '8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790')
     $rowsQ=[IO.File]::ReadAllLines($billQ)
     $pairQ=@()
     foreach($i in 0,1){
       $fields=$rowsQ[47+2*$i].Split([char]9)
       $att=$proofQ.originals[$i]
       $fileQ=[IO.Path]::GetFullPath([IO.Path]::Combine($env:T5_ROOT,$fields[2]))
       Confirm-Public 'slot' ($fields[0] -ceq 'private' -and $fields[1] -ceq 'binding' -and [IO.Path]::GetFileName($fileQ) -ceq $att.role)
       $dirQ=[IO.DirectoryInfo]::new([IO.Path]::GetDirectoryName($fileQ))
       while($null -ne $dirQ){
         $hQ=[NdpOChain]::Hold($dirQ.FullName,$true)
         $hs.Add($hQ)
         [void][NdpOChain]::Id($hQ,$true)
         $dirQ=$dirQ.Parent
       }
       $streamQ=[IO.File]::Open($fileQ,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::Read)
       $hs.Add($streamQ)
       Confirm-Public 'identity' ([NdpOChain]::Id($streamQ.SafeFileHandle,$false) -ceq $att.id -and $streamQ.Length -eq $att.bytes -and (Get-Acl -LiteralPath $fileQ).Sddl -ceq $att.access)
       $pairQ+=@([pscustomobject]@{file=$fileQ;stream=$streamQ;proof=$att})
     }
     $pyQ=Join-Path $PSScriptRoot 'custody08i.py'
     foreach($phase in 'independent','keeper'){
        Confirm-QSupport
        Confirm-Public 'pinned' ((Get-FileHash $pyQ).Hash -eq '9cdeb29d8fce9d37e4e163dfb35c1021a9090f056f62f89c58d3a8f335511acc')
        ConvertTo-Json -InputObject @($domainQ,$sid) -Compress | python -I -B -X utf8 $pyQ $phase
        Confirm-Public 'stage' ($LASTEXITCODE -eq 0)
        $fQ=Join-Path $domainQ $(if($phase -eq 'independent'){'review_30i2.stage'}else{'keeper_30i2.stage'})
        Confirm-PrivateObject $fQ $false
        $hf=[NdpOChain]::Hold($fQ,$false)
        $hs.Add($hf)
        [void][NdpOChain]::Id($hf,$false)
     }
     foreach($rQ in $pairQ){
       Confirm-Public 'stable' ([NdpOChain]::Id($rQ.stream.SafeFileHandle,$false) -ceq $rQ.proof.id -and $rQ.stream.Length -eq $rQ.proof.bytes -and (Get-Acl -LiteralPath $rQ.file).Sddl -ceq $rQ.proof.access)
     }
     Confirm-Public 'unused' ((!(Test-Path -LiteralPath $usedQ)) -and [IO.Directory]::GetFileSystemEntries($logQ).Length -eq 0)
     Confirm-QSupport
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
