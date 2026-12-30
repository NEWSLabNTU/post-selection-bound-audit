$ErrorActionPreference='Stop'
$t="cl_mainline_coord_resume_20261226\takeover"
$a="$t\DISPATCH_NDP_OCCUPANCY_28J.md"
$b="$t\CLAIMS_DISPATCH_NDP_OCCUPANCY_28J.txt"
$r=Get-Content -LiteralPath $b
function Confirm-NdpHash($path,$expected){
    $h=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    "$path expected=$expected observed=$h"
    if($h -cne $expected){throw "identity: $path"}
}
Confirm-NdpHash $b '0dd4b77a8e6b3244aba769928ed7f0cacbb752f9ea1aa9cd442da549a6e485a7'
Confirm-NdpHash $a '5f2e90ff24ee6351503a75ebc952631bd455db24b9f810de97bf6499947f0327'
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
"expected=15 observed=$k"
if($k -ne 15){throw 'source count'}

foreach($base in "$t\DISPATCH_PARALLEL_28J","$t\aux_np_28j\HANDOFF_NDP_28J"){
   $rc=Get-Content (Join-Path (Split-Path $base) ('CLAIMS_'+(Split-Path $base -Leaf)+'.txt'))
   $expected=(Get-FileHash "$base.md").Hash.ToLowerInvariant()
   "expected=$expected PASS observed=$($rc[1]) $($rc[-1])"
   if($rc[-1] -cne 'RESULT: PASS' -or $rc[1] -cne "draft sha256 after fill: $expected"){throw 'receipt'}
}
