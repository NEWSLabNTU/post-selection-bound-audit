$ErrorActionPreference='Stop'
$t="cl_mainline_coord_resume_20261226\takeover"
$a="$t\DISPATCH_PARALLEL_28J.md"
$b="$t\CLAIMS_DISPATCH_PARALLEL_28J.txt"
$r=Get-Content -LiteralPath $b
function Confirm-NdpHash($path,$expected){
    $h=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    "$path expected=$expected observed=$h"
    if($h -cne $expected){throw "identity: $path"}
}
Confirm-NdpHash $b 'e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408'
Confirm-NdpHash $a '50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8'
"expected=RESULT: PASS observed=$($r[-1])"
"expected=dispatch digest observed=$($r[1])"
if($r[-1] -cne 'RESULT: PASS' -or $r[1] -cne "draft sha256 after fill: $((Get-FileHash $a).Hash.ToLowerInvariant())"){throw 'receipt'}

foreach($line in Get-Content $a){
    if($line -match '^C(?:27|1800|3180|3300|3310|3352|3400) \| sha \| T5\\(.+) \| ([a-f0-9]{64})$'){
        Confirm-NdpHash $Matches[1] $Matches[2]
    }
}
Confirm-NdpHash 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md' 'e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd'
foreach($pair in @(
@("$t\RECEIPT_AUX_28I",'dade7b868d2a20020048a587162d9272b47f9b9a7b71fc7c653cc879a86ee30c'),
@("$t\FOUR_DECISIONS_28I_r3",'7524e1956693caf4ceefa3883a1ca668df2696e8520a11dbec24171dd44f9fb6'),
@("$t\ndp_ready_28i\HANDOFF_NDP_READY_28I",'56e8f10f6aae39c844734d9ec69865af51fffbd3d98fd9270d488c1d537214e4'))){
    $file=Join-Path (Split-Path $pair[0]) ('CLAIMS_'+(Split-Path $pair[0] -Leaf)+'.txt')
    Confirm-NdpHash $file $pair[1]
    $q=Get-Content $file
    $h=(Get-FileHash ($pair[0]+'.md')).Hash.ToLowerInvariant()
    "expected=$h PASS observed=$($q[1]) $($q[-1])"
    if($q[1] -cne "draft sha256 after fill: $h" -or $q[-1] -cne 'RESULT: PASS'){throw 'receipt'}
}
Confirm-NdpHash "$t\ndp_ready_28i\ready.py" '8c6b591ef95ccbb239e68608876cd70e4fe3abc4361ae85b5ae61b07c5f0990a'
