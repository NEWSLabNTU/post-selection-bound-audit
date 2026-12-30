param([string]$RunnerHash)
$ErrorActionPreference='Stop'
$expect=[ordered]@{
 'run.ps1'=$RunnerHash
 'PLAN_JOINT.md'='48181dceff995ca446abb73937b59e930a70592773628dd269684bcb02b32e62'
 'REQUEST_241_NDP_ADMIN.sh'='34fa55a99f61002d80669e6d8207c9e9fff25a656c9068c4edd75835ec3bed93'
 'single_n.py'='98f31a20eb5c9c76fb4ae78fd860acc933e253ea0d2c7d0af8522e9de327ba2a'
 'verify_joint.py'='b660f64604682ba8416d8ae22fa70c8fe526cd29f5c321b23ebed54b16cee3cf'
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
 python -I -B -X utf8 -u "$PSScriptRoot\verify_joint.py" *> $out
 $rc=$LASTEXITCODE
 "exit observed=$rc expected=0"
 if($rc -ne 0){throw 'verify'}
}finally{Confirm-NdpCheckFiles}
