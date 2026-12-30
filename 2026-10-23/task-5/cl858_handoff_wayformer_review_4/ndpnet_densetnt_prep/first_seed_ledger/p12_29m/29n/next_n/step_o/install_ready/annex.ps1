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
  $annex=Join-Path $ownerRoot 'ACCESS_ND.md'
  $logOut=Join-Path $ownerRoot 'gate-output.txt'
  $ack=Join-Path $ownerRoot 'CLAIMS_ACCESS_ND.txt'
  $req=Join-Path $ownerRoot 'install55.sh'
  $rh=[NdpOChain]::Hold($req,$false)
  try{
   Confirm-PrivateObject $req $false
   Confirm-Public 'instance-slot-0001-empty' ([IO.Directory]::GetFileSystemEntries($domain).Length -eq 0)
   Confirm-Public 'unspent' (!(Test-Path (Join-Path $ownerRoot 'ND29O-SW01.consumed')))
   Confirm-Public 'request-pin' ((Get-FileHash $req).Hash -eq '994f1fe57b47214547c6b7d4183639c86f91e584e7b87fa698b6dd752c8ff374')
   if($Stage -eq 'Draft'){
    $gen=Join-Path $work 'attach.py'
    Confirm-Public 'attachment-program' ((Get-FileHash $gen).Hash -eq 'e9d4eac9027e34109b7e5d48e1d366ec6f949db61b551ce877265dcdd9d0be34')
    ConvertTo-Json -InputObject @($instance,$domain) -Compress | python -I -B -X utf8 $gen *> $null
    Confirm-Public 'draft-written' ($LASTEXITCODE -eq 0)
    Confirm-PrivateObject $annex $false
    Confirm-Public 'draft-separate-pin' ((Get-Content (Join-Path $ownerRoot 'draft.pin')) -eq (Get-FileHash $annex).Hash)
   }elseif($Stage -eq 'Gate'){
    $gate='cl958_reviewer_tools_v6\r3\gate_all.py'
    Confirm-Public 'v6' ((Get-FileHash $gate).Hash -eq '9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
    $expected=Get-Content (Join-Path $ownerRoot 'draft.pin')
    if((Test-Path $logOut) -or (Test-Path $ack)){throw 'occupied'}
    python -B -X utf8 $gate $annex --t5 (Get-Location).Path --expect-sha $expected *> $logOut
    $code=$LASTEXITCODE
    "v6 exit observed=$code expected=0"
    if($code -ne 0){throw 'gate'}
    foreach($object in @($annex,$ack,$logOut)){Confirm-PrivateObject $object $false}
    $lines=Get-Content $ack
    Confirm-Public 'access-no-refusals' ([bool](Select-String -LiteralPath $logOut -Pattern 'SUMMARY entries=\d+ refusals=0'))
    Confirm-Public 'v6-private-receipt' ($lines[-1] -ceq 'RESULT: PASS' -and $lines[1] -ceq ('draft sha256 after fill: '+(Get-FileHash $annex).Hash.ToLower()))
   }else{throw 'phase'}
  }finally{$rh.Dispose()}
 }
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
