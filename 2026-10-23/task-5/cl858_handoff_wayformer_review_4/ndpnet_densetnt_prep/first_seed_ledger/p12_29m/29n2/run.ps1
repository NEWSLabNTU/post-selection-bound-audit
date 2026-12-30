param([string]$RunnerHash)
$ErrorActionPreference='Stop'
$expect=[ordered]@{
 'run.ps1'=$RunnerHash
 'PLAN2.md'='23d38bdcb755166d0de00c73478f996845726a119f781d387e9ae14d35cd8aff'
 'locate_n2.py'='6c06b597213ff2773c55287c5412a695ec376b402bb1b4ab93cdffb489fc6aa9'
 'owner_n2.py'='6ac8c9676f912fcf08d5fc32078f57c3082d7e8d2271612f61a2edacd1ffab55'
 'load_n2.py'='fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7'
 'verify2.py'='e169873e029545447c5370cce5e40a641da15f649b97e0c0ae148c7e58b6a479'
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
 python -I -B -X utf8 -u "$PSScriptRoot\verify2.py" *> $out
 $rc=$LASTEXITCODE
 "exit observed=$rc expected=0"
 if($rc -ne 0){throw 'verify'}
}finally{Confirm-NdpCheckFiles}
