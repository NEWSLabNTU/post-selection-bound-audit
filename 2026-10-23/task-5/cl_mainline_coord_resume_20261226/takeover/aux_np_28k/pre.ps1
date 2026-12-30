$ErrorActionPreference='Stop'
$t="cl_mainline_coord_resume_20261226\takeover"
$a="$t\DISPATCH_TO_EXECUTION_28K.md"
$b="$t\CLAIMS_DISPATCH_TO_EXECUTION_28K.txt"
$r=Get-Content -LiteralPath $b
function Confirm-NdpHash($path,$expected){
    $h=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    "$path expected=$expected observed=$h"
    if($h -cne $expected){throw "identity: $path"}
}
Confirm-NdpHash $b 'ea3f11576b1ba08cc3ba825a4c79c79fdac76dad94534a85896c306bcd11f446'
Confirm-NdpHash $a '68965e22036ef95dd59f14bcb2d71d5ada4c5a29821b99f2dde7792032fee433'
"expected=RESULT: PASS observed=$($r[-1])"
"expected=dispatch digest observed=$($r[1])"
if($r[-1] -cne 'RESULT: PASS' -or $r[1] -cne "draft sha256 after fill: $((Get-FileHash $a).Hash.ToLowerInvariant())"){throw 'receipt'}

foreach($line in Get-Content $a){
    if($line -match '^C(?:13|27|1800|3352|3401|3420|3492|3495|3500|3530|3532|3553|3600) \| sha \| T5\\(.+) \| ([a-f0-9]{64})$'){
        Confirm-NdpHash $Matches[1] $Matches[2]
    }
}
foreach($pair in @(
@("$t\aux_np_28j\HANDOFF_NDP_28J",'3d8c041d296e20488d62c1c28a84b477c64647828c4fbce43f69f951c141a208'),
@("$t\aux_np_28j_occupancy\HANDOFF_OCCUPANCY_28J",'751e3d5a2bc501492a6f8b8ca873bbcb79b68ec6f789582c237da3b11de2b786'))){
    $file=Join-Path (Split-Path $pair[0]) ('CLAIMS_'+(Split-Path $pair[0] -Leaf)+'.txt')
    Confirm-NdpHash $file $pair[1]
    $q=Get-Content $file
    $h=(Get-FileHash ($pair[0]+'.md')).Hash.ToLowerInvariant()
    "expected=$h PASS observed=$($q[1]) $($q[-1])"
    if($q[1] -cne "draft sha256 after fill: $h" -or $q[-1] -cne 'RESULT: PASS'){throw 'receipt'}
}
Confirm-NdpHash "$t\aux_np_28j_occupancy\bridge_occupancy.py" '7c6ec73bfbdfaee2df6d4bb78b6eaa49af2304c476afd85bd22b9364aa51dfe8'
