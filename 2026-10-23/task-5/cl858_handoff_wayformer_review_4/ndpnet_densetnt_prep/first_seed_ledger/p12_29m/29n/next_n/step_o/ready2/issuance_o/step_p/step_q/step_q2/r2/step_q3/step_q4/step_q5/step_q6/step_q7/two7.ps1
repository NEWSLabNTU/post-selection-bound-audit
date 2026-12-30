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
     $tableQ=Join-Path (Get-Location).Path ((Get-Content -LiteralPath (Join-Path "$((Get-Location).Path)\cl_mainline_coord_resume_20261226\takeover" 'ND_TWO_BYTES_29Q7.md') -Encoding UTF8|Where-Object {$_ -like 'C7926 | sha | *'}).Split('|')[2].Trim().Substring(3))
     Confirm-Public 'bill' ((Get-FileHash -LiteralPath $tableQ).Hash -eq '8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790')
     $tableLines=[IO.File]::ReadAllLines($tableQ)
     $billNames=@('reference_n','landing_pin')
     $rootQ=[IO.DirectoryInfo]::new($rootSW)
     for($i=0;$i -lt 15;$i++){$rootQ=$rootQ.Parent}
     $loaderQ=Join-Path $rootQ.FullName '29n2\load_n2.py'
     Confirm-Public 'loader' ((Get-FileHash -LiteralPath $loaderQ).Hash -eq 'fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7')
     $sourceQ=[IO.File]::ReadAllText($loaderQ)
     $destQ=Join-Path $domainQ 'two_original_29q06.json'
     Confirm-Public 'private-receipt-free' (!(Test-Path -LiteralPath $destQ))
     function Test-NdByteMatch($digest,$pin){return ($digest -ceq $pin)}
     $savedQ=[Collections.Generic.List[object]]::new()
     foreach($index in 0,1){
       $stem=$billNames[$index]
       $fields=$tableLines[47+2*$index].Split([char]9)
       $abs=[IO.Path]::GetFullPath([IO.Path]::Combine((Get-Location).Path,$fields[2]))
       $sub=@('29n','29n2')[$index]
       $anchor=@('N','D')[$index]
       $matchesQ=[regex]::Matches($sourceQ,"(?m)^ '$stem':\($anchor,'([a-f0-9]{64})'\),")
       Confirm-Public 'exact-slot' ($matchesQ.Count -eq 1 -and $fields[0] -ceq 'private' -and $fields[1] -ceq 'binding' -and $abs -ceq (Join-Path $rootQ.FullName "$sub\$stem.py"))
       $expectedQ=$matchesQ[0].Groups[1].Value
       $dirQ=[IO.DirectoryInfo]::new([IO.Path]::GetDirectoryName($abs))
       while($null -ne $dirQ){
         $hQ=[NdpOChain]::Hold($dirQ.FullName,$true)
         $hs.Add($hQ)
         [void][NdpOChain]::Id($hQ,$true)
         $dirQ=$dirQ.Parent
       }
       $sourceHandle=[NdpOChain]::Hold($abs,$false)
       $hs.Add($sourceHandle)
       $identQ=[NdpOChain]::Id($sourceHandle,$false)
       $permQ=(Get-Acl -LiteralPath $abs).Sddl
       $streamQ=[IO.File]::Open($abs,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::Read)
       $hs.Add($streamQ)
       $sizeQ=$streamQ.Length
       Confirm-Public 'readable' ($streamQ.CanRead -and !$streamQ.CanWrite -and $permQ -and $sizeQ -gt 0 -and [NdpOChain]::Id($streamQ.SafeFileHandle,$false) -ceq $identQ)
       $observedQ=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($streamQ)).Replace('-','').ToLowerInvariant()
       Confirm-Public 'original-byte-lock' (Test-NdByteMatch $observedQ $expectedQ)
       Confirm-Public 'single-mutation' (!(Test-NdByteMatch $observedQ ('x'+$expectedQ.Substring(1))))
       Confirm-Public 'stable' ($streamQ.Position -eq $sizeQ -and $sizeQ -eq $streamQ.Length -and (Get-Acl -LiteralPath $abs).Sddl -ceq $permQ -and [NdpOChain]::Id($streamQ.SafeFileHandle,$false) -ceq $identQ)
       $savedQ.Add([ordered]@{role="$stem.py";bytes=$sizeQ;pin=$expectedQ;id=$identQ;access=$permQ})
     }
     Confirm-QSupport
     Confirm-Public 'two-originals' ($savedQ.Count -eq 2 -and $savedQ[0].id -cne $savedQ[1].id)
     $proofQ=ConvertTo-Json -Depth 6 -Compress -InputObject ([ordered]@{attempt='P12_ND_29Q06';authority='ND_TWO_BYTES_29Q7';owner=$sid;generation='6805ece0022b80b8dc0a27312779ba356f84b7f4b439a11dfb8fa526909aed57';at=[DateTimeOffset]::Now.ToString('o');originals=$savedQ.ToArray()})
     Write-ExclusiveBytes $destQ ([Text.Encoding]::UTF8.GetBytes($proofQ))
     Confirm-PrivateObject $destQ $false
     Confirm-Public 'receipt' ([IO.File]::ReadAllText($destQ) -ceq $proofQ)
     foreach($itemQ in $savedQ){ "$($itemQ.role) authenticated bytes=$($itemQ.bytes)" }
     Confirm-QSupport
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
