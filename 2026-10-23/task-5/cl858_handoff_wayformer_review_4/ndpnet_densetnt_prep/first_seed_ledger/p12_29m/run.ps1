param([string]$RunnerHash)
$ErrorActionPreference='Stop'
$expect=[ordered]@{
 'run.ps1'=$RunnerHash
 'ndp_m.py'='16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3'
 'verify_m.py'='4ec80b70583caee15058fa3de86ddbbde432e8c2e84e3525b022eda103569046'
 'DESIGN.md'='f3d2e5ccfff1e8da03a11262000a62e2cc2e027956303566c752204745877cb4'
 'PLAN.md'='6bd74a7b1b4cdf6227d187beb4c9111aa3ce4d6014b8fa37225303d8686d72f8'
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
 python -I -B -X utf8 -u "$PSScriptRoot\verify_m.py" *> $out
 $rc=$LASTEXITCODE
 "exit observed=$rc expected=0"
 if($rc -ne 0){throw 'verify'}
}finally{Confirm-NdpCheckFiles}
