param([string]$Holder,[string]$OrderName,[string]$OrderSha,[string]$ReceiptSha,[switch]$Issue)
$ErrorActionPreference='Stop'
try{
 if((Get-FileHash $Holder).Hash -ne '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'){throw 'holder'}
 . $Holder
 $wrapperPin='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'

 Invoke-HeldAudit {
   param($original,$previous)
   $homeQ=[IO.Path]::GetDirectoryName($previous)
   $tagQ=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($sid+'|P12_ND_29Q_AUDIT10|control-supervise'))).Replace('-','').Substring(0,20)
   $domainQ=Join-Path $homeQ $tagQ
   $logQ=Join-Path $domainQ 'ssh_log'
   $instanceQ=Join-Path $domainQ 'ssh_log.py'
   $requestQ=Join-Path $domainQ 'scope.txt'
   $baseQ=Join-Path $domainQ 'binding'
   $guardQ=Join-Path $domainQ 'exclusive'
   $usedQ=Join-Path $domainQ 'P12_ND_29Q10.consumed'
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
       Confirm-Public 'request' ([IO.File]::ReadAllText($requestQ) -ceq 'NDPNet|control-supervise|P12_ND_29Q10|P12_ND_29Q_AUDIT10|1')
     }
     Confirm-QSupport
     $srcF=Join-Path $PSScriptRoot 'o10.sh'
     $expectedF='08dfe399ef950ada2c92b4a18eb9b24b4cfcc09d79a3a061e0dd7df4b1eece5f'
     $srcHandleF=[NdpOChain]::Hold($srcF,$false)
     $hs.Add($srcHandleF)
     [void][NdpOChain]::Id($srcHandleF,$false)
     Confirm-Public 'bound-read' ((Get-FileHash -LiteralPath $srcF).Hash -eq $expectedF)
     $doneF=Join-Path $domainQ 'ND10_ADMIN02.consumed'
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
     Confirm-Public 'consumed-business' ($markF.Count -eq 9 -and $markF[2] -ceq 'P12_ND_29Q10' -and $markF[3] -ceq 'P12_ND_29Q_AUDIT10' -and $markF[4] -eq 1 -and $markF[6] -ceq '60cfff6e2b0e427c6982e265e098ffbd7db9ffd8e386a00d8331ef4b72ead9d1' -and $markF[8] -ceq $oldF.request_sha256)
     Confirm-Public 'one-final' ($idx1F.Count -eq 1 -and $oldF.n -eq 1 -and $oldF.rc -eq 1 -and $oldF.host -ceq '10.4.42.241' -and $oldF.end -and ($oldF|ConvertTo-Json -Compress) -ceq (($idx1F[0]|ConvertFrom-Json -DateKind String)|ConvertTo-Json -Compress))
     Confirm-Public 'unused-admin' (([IO.Directory]::GetFileSystemEntries($logQ).Length -eq 2) -and !(Test-Path -LiteralPath $twoF) -and !(Test-Path -LiteralPath $doneF))
     function Hold-Read10($leaf){
       $p=Join-Path $domainQ $leaf
       Confirm-PrivateObject $p $false
       $item=[NdpOChain]::Hold($p,$false)
       $hs.Add($item)
       [void][NdpOChain]::Id($item,$false)
     }
     foreach($leaf in 'role_binding.guard','ACCESS_ISSUE.md','CLAIMS_ACCESS_ISSUE.txt','observe10.bound.sh','ACCESS_ADMIN10.md','CLAIMS_ACCESS_ADMIN10.txt'){Hold-Read10 $leaf}
     foreach($name in 'ACCESS_ISSUE','ACCESS_ADMIN10'){
       $md=Join-Path $domainQ ($name+'.md')
       $ack=[io.file]::ReadAllLines((Join-Path $domainQ ('CLAIMS_'+$name+'.txt')))
       Confirm-Public 'page' ($ack[1] -ceq ('draft sha256 after fill: '+(Get-FileHash $md).Hash.ToLower()) -and $ack[-1] -ceq 'RESULT: PASS')
     }
     $tokenF=(Get-FileHash (Join-Path $domainQ 'role_binding.guard')).Hash.ToLower()
     $oldPage=[io.file]::ReadAllLines((Join-Path $domainQ 'ACCESS_ISSUE.md'))
     Confirm-Public 'witness' (@($oldPage|Where-Object {$_.StartsWith('C37 | sha | ') -and $_.EndsWith(' | '+$tokenF)}).Count -eq 1)
     $exactF=Join-Path $domainQ 'observe10.bound.sh'
     $bodyF=[io.file]::ReadAllText($srcF).Replace('__BOUND_CHANNEL_SHA__',$tokenF)
     $actualF=(Get-FileHash $exactF).Hash.ToLower()
     $pageF=[io.file]::ReadAllLines((Join-Path $domainQ 'ACCESS_ADMIN10.md'))
     Confirm-Public 'exact' ([io.file]::ReadAllText($exactF) -ceq $bodyF -and [io.file]::ReadAllBytes($exactF).Length -eq $bodyF.Length -and @($pageF|Where-Object {$_.StartsWith('C3 | exec | ') -and $_.EndsWith(' | '+$actualF)}).Count -eq 1)
     if($Issue){
       if($OrderName -cne 'ND10_ADMIN_30L.md' -or $OrderName -cnotmatch '^[A-Za-z0-9_-]+\.md$' -or $OrderSha -cnotmatch '^[a-f0-9]{64}$' -or $ReceiptSha -cnotmatch '^[a-f0-9]{64}$'){throw 'args'}
       $mainF=Join-Path (Get-Location).Path 'cl_mainline_coord_resume_20261226\takeover'
       $ordF=Join-Path $mainF $OrderName
       $ackF=Join-Path $mainF ('CLAIMS_'+[IO.Path]::GetFileNameWithoutExtension($OrderName)+'.txt')
       foreach($itemF in @($ordF,$ackF,$PSCommandPath)){
         $hF=[NdpOChain]::Hold($itemF,$false)
         $hs.Add($hF)
         [void][NdpOChain]::Id($hF,$false)
       }
       $textF=[IO.File]::ReadAllLines($ordF)
       $receiptF=[IO.File]::ReadAllLines($ackF)
       Confirm-Public 'order' ((Get-FileHash $ordF).Hash -eq $OrderSha -and (Get-FileHash $ackF).Hash -eq $ReceiptSha -and $receiptF[1] -ceq "draft sha256 after fill: $OrderSha" -and $receiptF[-1] -ceq 'RESULT: PASS')
       $lineF=@($textF|Where-Object {$_.TrimStart().StartsWith('ND10_ADMIN |')})
       Confirm-Public 'one-row' ($lineF.Count -eq 1 -and $lineF[0] -ceq 'ND10_ADMIN | P12_ND_29Q10 | P12_ND_29Q_AUDIT10 | 2 | 241 | 60')
       foreach($itemF in @($PSCommandPath,$srcF,$Holder)){
          $relF='T5\'+[IO.Path]::GetRelativePath((Get-Location).Path,[IO.Path]::GetFullPath($itemF))
          $bindingF=' | exec | '+$relF+' | '+(Get-FileHash $itemF).Hash.ToLower()
          Confirm-Public 'exec' (@($textF|Where-Object {$_.EndsWith($bindingF)}).Count -eq 1)
       }
       Confirm-QSupport
       Write-ExclusiveBytes $doneF ([Text.Encoding]::UTF8.GetBytes("ND10_ADMIN|2|$OrderSha|$ReceiptSha|$expectedF|$actualF"))
       & python -I -B -X utf8 $instanceQ '10.4.42.241' --script $exactF --timeout 60 *> $null
       $rcF=$LASTEXITCODE
       Confirm-QSupport
       Confirm-Public 'wrapper' ($rcF -eq 0)
       foreach($leafF in @($twoF,$idxF)+@('request.txt','stdout.txt','stderr.txt','meta.json'|ForEach-Object {Join-Path $twoF $_})){
          Confirm-PrivateObject $leafF $false
          if(([IO.File]::GetAttributes($leafF) -band [IO.FileAttributes]::ReparsePoint) -ne 0){throw 'link'}
       }
       $idx2F=[IO.File]::ReadAllLines($idxF)
       $mF=[IO.File]::ReadAllText((Join-Path $twoF 'meta.json'))|ConvertFrom-Json -DateKind String
       Confirm-Public 'two-final' ($idx2F.Count -eq 2 -and $idx2F[0] -ceq $idx1F[0] -and $mF.n -eq 2 -and $mF.host -ceq '10.4.42.241' -and $mF.start -and $mF.end -and ($mF|ConvertTo-Json -Compress) -ceq (($idx2F[1]|ConvertFrom-Json -DateKind String)|ConvertTo-Json -Compress))
       $soF=Join-Path $twoF 'stdout.txt'
       $seF=Join-Path $twoF 'stderr.txt'
       Confirm-Public 'request-match' ($mF.request_sha256 -ceq $actualF -and [IO.File]::ReadAllText((Join-Path $twoF 'request.txt')) -ceq $bodyF.Replace([string][char]10,[string][char]13+[char]10))
       Confirm-Public 'return' ($mF.rc -eq 0 -and (Get-FileHash $soF).Hash -eq $mF.stdout_sha256 -and (Get-FileHash $seF).Hash -eq $mF.stderr_sha256 -and [IO.File]::ReadAllBytes($seF).Length -eq 0)
       $obsF=[IO.File]::ReadAllText($soF)|ConvertFrom-Json -AsHashtable
       $wantedF='foreground','journal','reserved','began','limits','hold','end','scope','probe','before','popen','spawn','ready','bound','child_end','exit','after','accepted','complete','stopped'
       if($obsF.Count -ne 23){throw 'unexpected'}
       foreach($keyF in $wantedF){if($obsF[$keyF] -isnot [bool]){throw 'type'}}
       if($obsF.phase -isnot [string] -or $obsF.phase -cnotin 'none','before','bound','read','last','after'){throw 'phase'}
       if($obsF.first -isnot [string] -or $obsF.first -cnotin 'none','deny_probe','deny_popen','deny_ready','deny_end','deny_imports','deny_wrap','deny_account','deny_role','deny_terminal','deny_unlisted','deny_forbidden','deny_other','channel','transition','terminal','physical','deny','undrained','hold','protocol-failed','rejected','close-failed','aborted-close','channel-failed','transition-failed','other'){throw 'category'}
       $allowedF=@('none')
       foreach($kindF in 'no-name','noncanonical','proc-unclassified','software-root','software-direct','software-ancestor','software-other','interpreter-search','interpreter-library','other'){
         $allowedF+=@('parent:'+$kindF+':36:252:309')
         $allowedF+=@('child:'+$kindF+':36:252:325')
       }
       if($obsF.location -isnot [string] -or $obsF.location -cnotin $allowedF -or ($obsF.location -cne 'none' -and $obsF.first -cne 'deny_imports')){throw 'location'}
       "02 start=$($mF.start) end=$($mF.end) rc=0"
       foreach($keyF in ($wantedF+@('phase','first','location'))){"$keyF=$($obsF[$keyF])"}
     }
     Confirm-QSupport
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
