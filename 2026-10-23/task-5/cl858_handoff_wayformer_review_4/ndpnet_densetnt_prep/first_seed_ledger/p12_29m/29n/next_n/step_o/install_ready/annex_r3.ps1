param([ValidateSet('Draft','Gate')][string]$Stage)
$ErrorActionPreference='Stop'
$work=$PSScriptRoot
$hold=Join-Path (Split-Path $work) 'preflight\hold.ps1'
if((Get-FileHash $hold).Hash -ne '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'){throw 'hold'}
. $hold
try{
 Invoke-HeldAudit {
  param($instance,$domain)
  $ownerRoot=Split-Path $instance
  $annex=Join-Path $ownerRoot 'ACCESS_ND_R3.md'
  $logOut=Join-Path $ownerRoot 'gate-r3.txt'
  $ack=Join-Path $ownerRoot 'CLAIMS_ACCESS_ND_R3.txt'
  $req=Join-Path $ownerRoot 'install55.sh'
  $rh=[NdpOChain]::Hold($req,$false)
  try{
   Confirm-PrivateObject $req $false
   Confirm-Public 'instance-slot-0001-empty' ([IO.Directory]::GetFileSystemEntries($domain).Length -eq 0)
   Confirm-Public 'unspent' (!(Test-Path (Join-Path $ownerRoot 'ND29O-SW01.consumed')))
   Confirm-Public 'request-pin' ((Get-FileHash $req).Hash -eq '994f1fe57b47214547c6b7d4183639c86f91e584e7b87fa698b6dd752c8ff374')
   if($Stage -eq 'Draft'){
    foreach($f0 in @('ACCESS_ND.md','CLAIMS_ACCESS_ND.txt','gate-output.txt','ACCESS_ND_R2.md','CLAIMS_ACCESS_ND_R2.txt')){Confirm-PrivateObject (Join-Path $ownerRoot $f0) $false}
    $gen=Join-Path $work 'bind_check.py'
    Confirm-Public 'attachment-program' ((Get-FileHash $gen).Hash -eq '737a285a6b753a5d316f0e17222cf004232ece5a3c105431c10760f06745decb')
    ConvertTo-Json -InputObject @($instance,$domain) -Compress | python -I -B -X utf8 $gen *> $null
    Confirm-Public 'draft-written' ($LASTEXITCODE -eq 0)
    Confirm-PrivateObject $annex $false
    Confirm-PrivateObject (Join-Path $ownerRoot 'private-r3.diff') $false
    Confirm-Public 'draft-separate-pin' ((Get-Content (Join-Path $ownerRoot 'r3.pin')) -eq (Get-FileHash $annex).Hash)
   }elseif($Stage -eq 'Gate'){
    $gate='cl958_reviewer_tools_v6\r3\gate_all.py'
    Confirm-Public 'v6' ((Get-FileHash $gate).Hash -eq '9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
    $expected=Get-Content (Join-Path $ownerRoot 'r3.pin')
    if((Test-Path $logOut) -or (Test-Path $ack)){throw 'occupied'}
    python -B -X utf8 $gate $annex --t5 (Get-Location).Path --expect-sha $expected *> $logOut
    $code=$LASTEXITCODE
    "v6 exit observed=$code expected=0"
    if($code -ne 0){throw 'gate'}
    foreach($object in @($annex,$ack,$logOut)){Confirm-PrivateObject $object $false}
    $lines=Get-Content $ack
    $gen=Join-Path $work 'bind_check.py'
    Confirm-Public 'readback-code' ((Get-FileHash $gen).Hash -eq '737a285a6b753a5d316f0e17222cf004232ece5a3c105431c10760f06745decb')
    ConvertTo-Json -InputObject @($instance,$domain) -Compress | python -I -B -X utf8 $gen readback *> $null
    Confirm-Public 'held-request-and-exec-full-digests' ($LASTEXITCODE -eq 0)
    Confirm-Public 'access-47' ([bool](Select-String -LiteralPath $logOut -Pattern 'SUMMARY entries=47 refusals=0'))
    Confirm-Public 'bound-13' ([bool](Select-String -LiteralPath $logOut -Pattern 'SUMMARY bound=13 refusals=0'))
    Confirm-Public 'old-refusal-retained' ((Get-Content (Join-Path $ownerRoot 'CLAIMS_ACCESS_ND.txt') -Tail 1) -ceq 'RESULT: REFUSE')
    Confirm-Public 'access-no-refusals' ([bool](Select-String -LiteralPath $logOut -Pattern 'SUMMARY entries=\d+ refusals=0'))
    Confirm-Public 'v6-private-receipt' ($lines[-1] -ceq 'RESULT: PASS' -and $lines[1] -ceq ('draft sha256 after fill: '+(Get-FileHash $annex).Hash.ToLower()))
   }else{throw 'phase'}
  }finally{$rh.Dispose()}
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
