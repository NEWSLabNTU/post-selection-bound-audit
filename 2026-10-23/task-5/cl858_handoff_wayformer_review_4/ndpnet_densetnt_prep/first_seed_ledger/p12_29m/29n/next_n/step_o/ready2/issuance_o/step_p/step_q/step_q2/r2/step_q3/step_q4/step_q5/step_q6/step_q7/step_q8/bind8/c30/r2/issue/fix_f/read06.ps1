param([string]$Holder,[string]$OrderName,[string]$OrderSha,[string]$ReceiptSha,[switch]$Issue)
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
     $srcF=Join-Path $PSScriptRoot 'observe06.sh'
     $expectedF='12f339302fecac9e6d6861a56a5a4ea473cac462272cf4e08e344157ee88e448'
     $srcHandleF=[NdpOChain]::Hold($srcF,$false)
     $hs.Add($srcHandleF)
     [void][NdpOChain]::Id($srcHandleF,$false)
     Confirm-Public 'bound-read' ((Get-FileHash -LiteralPath $srcF).Hash -eq $expectedF)
     $doneF=Join-Path $domainQ 'ND06_ADMIN02.consumed'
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
     Confirm-Public 'consumed-business' ($markF.Count -eq 9 -and $markF[2] -ceq 'P12_ND_29Q06' -and $markF[3] -ceq 'P12_ND_29Q_AUDIT06' -and $markF[4] -eq 1 -and $markF[6] -ceq '247ef05414fefbb0f25561c23b3d67b287a7712feb6c2a79d18de5471dce039f' -and $markF[8] -ceq $oldF.request_sha256)
     Confirm-Public 'one-final' ($idx1F.Count -eq 1 -and $oldF.n -eq 1 -and $oldF.rc -eq 1 -and $oldF.host -ceq '10.4.42.241' -and $oldF.end -and ($oldF|ConvertTo-Json -Compress) -ceq (($idx1F[0]|ConvertFrom-Json -DateKind String)|ConvertTo-Json -Compress))
     Confirm-Public 'unused-admin' (([IO.Directory]::GetFileSystemEntries($logQ).Length -eq 2) -and !(Test-Path -LiteralPath $twoF) -and !(Test-Path -LiteralPath $doneF))
     if($Issue){
       if($OrderName -cnotmatch '^[A-Za-z0-9_-]+\.md$' -or $OrderSha -cnotmatch '^[a-f0-9]{64}$' -or $ReceiptSha -cnotmatch '^[a-f0-9]{64}$'){throw 'args'}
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
       $lineF=@($textF|Where-Object {$_.TrimStart().StartsWith('ND06_ADMIN |')})
       Confirm-Public 'one-row' ($lineF.Count -eq 1 -and $lineF[0] -ceq 'ND06_ADMIN | P12_ND_29Q06 | P12_ND_29Q_AUDIT06 | 2 | 241 | 60')
       foreach($itemF in @($PSCommandPath,$srcF,$Holder)){
          $relF='T5\'+[IO.Path]::GetRelativePath((Get-Location).Path,[IO.Path]::GetFullPath($itemF))
          $bindingF=' | exec | '+$relF+' | '+(Get-FileHash $itemF).Hash.ToLower()
          Confirm-Public 'exec' (@($textF|Where-Object {$_.EndsWith($bindingF)}).Count -eq 1)
       }
       Confirm-QSupport
       Write-ExclusiveBytes $doneF ([Text.Encoding]::UTF8.GetBytes("ND06_ADMIN|2|$OrderSha|$ReceiptSha|$expectedF"))
       & python -I -B -X utf8 $instanceQ '10.4.42.241' --script $srcF --timeout 60 *> $null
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
       Confirm-Public 'request-match' ($mF.request_sha256 -ceq $expectedF -and [IO.File]::ReadAllText((Join-Path $twoF 'request.txt')) -ceq [IO.File]::ReadAllText($srcF).Replace([string][char]10,[string][char]13+[char]10))
       Confirm-Public 'return' ($mF.rc -eq 0 -and (Get-FileHash $soF).Hash -eq $mF.stdout_sha256 -and (Get-FileHash $seF).Hash -eq $mF.stderr_sha256 -and [IO.File]::ReadAllBytes($seF).Length -eq 0)
       $obsF=[IO.File]::ReadAllText($soF)|ConvertFrom-Json -AsHashtable
       $wantedF='work','programs','view','foreground','reserved','began','limits','hold','end'
       if($obsF.Count -ne 9){throw 'unexpected'}
       foreach($keyF in $wantedF){if($obsF[$keyF] -isnot [bool]){throw 'type'}}
       "02 start=$($mF.start) end=$($mF.end) rc=0"
       foreach($keyF in $wantedF){"$keyF=$($obsF[$keyF])"}
     }
     Confirm-QSupport
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
