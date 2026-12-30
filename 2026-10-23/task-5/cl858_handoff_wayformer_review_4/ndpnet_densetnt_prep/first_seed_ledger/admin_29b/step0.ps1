$ErrorActionPreference='Stop'
$t='cl_mainline_coord_resume_20261226\takeover'
$a="$t\ORDER_ONCE_BY_KEEPER_29B.md"
$b="$t\CLAIMS_ORDER_ONCE_BY_KEEPER_29B.txt"
function Confirm-AdminPin($name,$expected){
  $observed=(Get-FileHash -LiteralPath $name -Algorithm SHA256).Hash.ToLowerInvariant()
  "$name expected=$expected observed=$observed"
  if($expected -cne $observed){throw 'digest mismatch'}
}
$pin='54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647'
Confirm-AdminPin $b '81093421e158868cb79d59b4f8a3f3a89509ec2952a0ca258764cbd16833c9f1'
Confirm-AdminPin $a $pin
$r=Get-Content -LiteralPath $b
"expected=RESULT: PASS observed=$($r[-1])"
"expected=$pin observed=$($r[1])"
if($r[-1] -cne 'RESULT: PASS' -or $r[1] -cne "draft sha256 after fill: $pin"){throw 'receipt mismatch'}
$num=0
foreach($line in Get-Content -LiteralPath $a){
  if($line -match '^C\d+ \| sha \| T5\\(.+) \| ([a-f0-9]{64})$'){
    $num++
    Confirm-AdminPin $Matches[1] $Matches[2]
  }
}
"expected=8 observed=$num"
if($num -ne 8){throw 'count'}
