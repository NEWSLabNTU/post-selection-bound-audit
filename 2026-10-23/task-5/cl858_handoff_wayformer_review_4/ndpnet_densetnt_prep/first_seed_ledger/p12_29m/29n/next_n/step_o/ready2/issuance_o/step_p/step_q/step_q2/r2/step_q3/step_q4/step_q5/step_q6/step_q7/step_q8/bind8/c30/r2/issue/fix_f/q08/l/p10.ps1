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
     foreach($leaf in 'role_binding.guard','ACCESS_ISSUE.md','CLAIMS_ACCESS_ISSUE.txt'){Hold-Read10 $leaf}
     foreach($leaf in 'observe10.bound.sh','ACCESS_ADMIN10.md','CLAIMS_ACCESS_ADMIN10.txt','gate_admin10.txt','ACCESS_ADMIN10.md.nowfill'){Confirm-Public 'vacant' (!(Test-Path -LiteralPath (Join-Path $domainQ $leaf)))}
     $reader10=Join-Path $PSScriptRoot 'a10.py'
     function Confirm-Admin10($phase){
        Confirm-Public 'builder' ((Get-FileHash $reader10).Hash -eq '13d797f8e2892281c8899fef2d4aabc2162e27fd5ea576b99a79d4afb07a1b2c')
        ConvertTo-Json -InputObject $domainQ -Compress | python -IB -X utf8 $reader10 $phase
        Confirm-Public 'page' ($LASTEXITCODE -eq 0)
     }
     Confirm-Admin10 'draft'
     Hold-Read10 'observe10.bound.sh'
     $docQ=Join-Path $domainQ 'ACCESS_ADMIN10.md'
     $outQ=Join-Path $domainQ 'gate_admin10.txt'
     Confirm-PrivateObject $docQ $false
     $gateQ='cl958_reviewer_tools_v6\r3\gate_all.py'
     Confirm-Public 'gate' ((Get-FileHash $gateQ).Hash -eq '9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
     $wantQ=(Get-FileHash $docQ).Hash.ToLower()
     python -B -X utf8 $gateQ $docQ --t5 (Get-Location).Path --expect-sha $wantQ *> $outQ
     $codeQ=$LASTEXITCODE
     "v6 observed=$codeQ expected=0"
     if($codeQ -ne 0){throw 'gate'}
     foreach($leaf in 'ACCESS_ADMIN10.md','CLAIMS_ACCESS_ADMIN10.txt','gate_admin10.txt','ACCESS_ADMIN10.md.nowfill'){Hold-Read10 $leaf}
     Confirm-Public 'access' ([bool](Select-String -LiteralPath $outQ -Pattern 'SUMMARY entries=\d+ refusals=0'))
     Confirm-Public 'bound' ([bool](Select-String -LiteralPath $outQ -Pattern 'SUMMARY bound=8 refusals=0'))
     Confirm-Admin10 'verify'
     Confirm-QSupport
   }finally{
     if($null -ne $guardHeld){$guardHeld.Dispose()}
     foreach($handle in $hs){$handle.Dispose()}
   }
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}