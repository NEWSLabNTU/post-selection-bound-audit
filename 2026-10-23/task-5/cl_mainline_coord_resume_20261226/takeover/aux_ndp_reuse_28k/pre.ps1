$ErrorActionPreference='Stop'
$t="cl_mainline_coord_resume_20261226\takeover"
$a="$t\DISPATCH_NDP_REUSE_28K.md"
$b="$t\CLAIMS_DISPATCH_NDP_REUSE_28K.txt"
$r=Get-Content -LiteralPath $b
function Confirm-NdpHash($path,$expected){
    $h=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    "$path expected=$expected observed=$h"
    if($h -cne $expected){throw "identity: $path"}
}
Confirm-NdpHash $b 'e8023b2c4aa6e208f3fe37557437714df0c51b6e85454040782cec21c3ccbb4a'
Confirm-NdpHash $a '0630b749482c409983ecf8bf2d1a000d57b96289eb30812990c95895a1f1d7f3'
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
"expected=13 observed=$k"
if($k -ne 13){throw 'source count'}
foreach($pair in @(
@("$t\aux_np_28j\HANDOFF_NDP_28J",'3d8c041d296e20488d62c1c28a84b477c64647828c4fbce43f69f951c141a208'),
@("$t\aux_np_28k\HANDOFF_NDP_28K",'7112d3e00d301bd579cbc2e3179e6d4f6c0c0c532f44f80e3384264965413c12'))){
    $file=Join-Path (Split-Path $pair[0]) ('CLAIMS_'+(Split-Path $pair[0] -Leaf)+'.txt')
    Confirm-NdpHash $file $pair[1]
    $q=Get-Content $file
    $h=(Get-FileHash ($pair[0]+'.md')).Hash.ToLowerInvariant()
    "expected=$h PASS observed=$($q[1]) $($q[-1])"
    if($q[1] -cne "draft sha256 after fill: $h" -or $q[-1] -cne 'RESULT: PASS'){throw 'receipt'}
}
Confirm-NdpHash "$t\aux_np_28j_occupancy\bridge_occupancy.py" '7c6ec73bfbdfaee2df6d4bb78b6eaa49af2304c476afd85bd22b9364aa51dfe8'
Confirm-NdpHash "$t\aux_np_28k\schedule.py" 'cb273c3c1faf452a2296ab964ef911a9316cdb0057715710210a0ee31189f922'
Confirm-NdpHash 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\n0_ledger_r4.py' 'b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461'
