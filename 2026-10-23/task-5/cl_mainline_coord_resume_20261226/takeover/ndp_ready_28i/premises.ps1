$ErrorActionPreference='Stop'
$t="cl_mainline_coord_resume_20261226\takeover"
$a="$t\DISPATCH_NDP_AUX_READY_28I.md"
$b="$t\CLAIMS_DISPATCH_NDP_AUX_READY_28I.txt"
$r=Get-Content -LiteralPath $b
function Confirm-NdpHash($path,$expected){
    $h=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    "$path expected=$expected observed=$h"
    if($h -cne $expected){throw "identity: $path"}
}
Confirm-NdpHash $b 'fab75e66452b2accb85c7ccfc0ac0d1a1bb559961afb8d73d0ab7e3751621d2b'
Confirm-NdpHash $a '7c1410e17300cfabde4c678164fff8f34a7d092daf4fc5cc93b8f4e716926c01'
"expected=RESULT: PASS observed=$($r[-1])"
"expected=dispatch digest observed=$($r[1])"
if($r[-1] -cne 'RESULT: PASS' -or $r[1] -cne "draft sha256 after fill: $((Get-FileHash $a).Hash.ToLowerInvariant())"){throw 'receipt'}
$k=0
foreach($line in Get-Content -LiteralPath $a){
    if($line -match '^(C\d+) \| sha \| T5\\(.+) \| ([a-f0-9]{64})$'){
        $k++
        Confirm-NdpHash $Matches[2] $Matches[3]
    }
}
"expected=9 observed=$k"
if($k -ne 9){throw 'source count'}

