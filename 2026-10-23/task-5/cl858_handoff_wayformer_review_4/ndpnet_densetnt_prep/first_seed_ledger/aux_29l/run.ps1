param([string]$RunnerHash)
$ErrorActionPreference='Stop'
$expect=[ordered]@{
 'run.ps1'=$RunnerHash
 'ndp29l.py'='a3f8cb3b2a90dff9c7759de52388689495bfa5e2c39d781893c3fded33771c64'
 'verify.py'='354383e8ed9cc380e23296f51fa3024261362b7cf78cf60c3a2343f1dce1d500'
 'PLAN.md'='178dca019dc02e8917c8a78c75bd7c827ad25b65a02188bf96c6d7431786f8bd'
}
function Confirm-NdpCheckFiles {
 foreach($k in $expect.Keys){
   $obs=(Get-FileHash -LiteralPath "$PSScriptRoot\$k").Hash.ToLowerInvariant()
   "$k observed=$obs expected=$($expect[$k])"
   if($obs -cne $expect[$k]){throw 'pin'}
 }
}
$out="$PSScriptRoot\records\first.txt"
if(Test-Path -LiteralPath $out){throw 'prior run'}
Confirm-NdpCheckFiles
try{
 python -I -B -X utf8 -u "$PSScriptRoot\verify.py" *> $out
 $rc=$LASTEXITCODE
 "exit observed=$rc expected=0"
 if($rc -ne 0){throw 'verify'}
}finally{Confirm-NdpCheckFiles}
