$ErrorActionPreference='Stop'
$t='cl_mainline_coord_resume_20261226\takeover'
$a="$t\DISPATCH_AUX_PARALLEL_29L.md"
$b="$t\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt"
function Confirm-NdpPin($name,$expected){
  $observed=(Get-FileHash -LiteralPath $name -Algorithm SHA256).Hash.ToLowerInvariant()
  "$name expected=$expected observed=$observed"
  if($expected -cne $observed){throw 'mismatch'}
}
$pin='4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41'
Confirm-NdpPin $b 'e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76'
Confirm-NdpPin $a $pin
$r=Get-Content -LiteralPath $b
"expected=RESULT: PASS observed=$($r[-1])"
"expected=$pin observed=$($r[1])"
if($r[-1] -cne 'RESULT: PASS' -or $r[1] -cne "draft sha256 after fill: $pin"){throw 'receipt'}
$ids=@(13,27,1800,3800,5100,5112,5114,5117,5119,5121,5123,5124,5125,5126,5127)
$n=0
foreach($line in Get-Content $a){
 if($line -match '^C(\d+) \| sha \| T5\\(.+) \| ([a-f0-9]{64})$' -and [int]$Matches[1] -in $ids){
    Confirm-NdpPin $Matches[2] $Matches[3]
    $n++
 }
}
"expected=$($ids.Count) observed=$n"
if($n -ne $ids.Count){throw 'count'}
