$ErrorActionPreference='Stop';$t='cl_mainline_coord_resume_20261226\takeover';$a="$t\P12_ND_AND_ADMISSION_29O.md";$b="$t\CLAIMS_P12_ND_AND_ADMISSION_29O.txt";$root="cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger";$prior="$root\p12_29m";$last="$prior\29n";$n2="$prior\29n2";$o="$prior\joint_n";$p='cl1329_keyan11\primary_29a';$h='b66844944ecf7ecda859e0f6bbb09dff5cfb5a39027e583facd1620907164243';$bh='dfa728a0007b6c92ee4a1b2e513e30c6e5916024af54d2ceb114e4e57cb29abd';if((Get-FileHash $b).Hash -ne $bh -or (Get-Content $b -Tail 1) -cne 'RESULT: PASS' -or (Get-Content $b -Head 2)[1] -cne "draft sha256 after fill: $h" -or (Get-FileHash $a).Hash -ne $h){throw 'dispatch'};$pins=@{};Get-Content $a |ForEach-Object {if($_ -match '^C(\d+) \| sha \| T5\\(.+) \| ([a-f0-9]{64})$'){$pins[[int]$Matches[1]]=$Matches[2]}};function Read-NdpLines($f,$pat){Select-String -LiteralPath $f -Pattern $pat|ForEach-Object {"$($_.LineNumber) "+$_.Line}};$link="$p\p12_29h\link_h";$i="$link\29i";$next="$i\next";function Show-Part($f,$nums){$s=Get-Content $f;foreach($n in $nums){if($n -le $s.Count){"$n "+$s[$n-1]}}};$d='cl1329_keyan11\deep_1225\deep_02.py';$w='cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\n0_ledger_r4.py';$main='cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py';$r9=Join-Path (Split-Path $main) 'r9_input.py';$reader=Join-Path (Split-Path (Split-Path $main)) 'cl1084_g\candidate\reader_r2.py';$prim=Join-Path (Split-Path $main) 'primitives.py';$fit="$t\p12_f029_29m\f029.py";$job="$t\p12_f029_29m\r2\job29r2.py";$refs=Join-Path (Split-Path $main) 'ledger_refs.json';$exp="$root\cl1169_export";$delivery="$exp\DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md";$adm="$root\cl1330\NDP_CL1330.md";$wrap='cl131_post_seed2_tools\phase_b\ssh_log.py';$log='cl131_post_seed2_tools\phase_b\ssh_log\12825_10.4.42.241';$j=$o;$o="$j\teacher_r3";$r=$o;$o="$last\ready_n";$ab=Join-Path (Split-Path $root) 'post_checkpoint_executor';$rv="$ab\REVIEW_WOMD_AB_R5.md";$prod="$ab\work\DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_COMPLETE_r5.md";$scope="$ab\DISPATCH_WOMD_NATIVE_INPUTS_AND_SHARED_ACTIONS_r2.md";$k="$t\aux_np_28k\HANDOFF_NDP_28K.md";$part="$ab\work\DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_PARTIAL_r2.md";$ready=$o;$o="$last\runtime_n";$rt=$o;$o="$last\next_n";$co="$i\29k\29n\runtime";$q='cl993_ndpnet_densetnt_seed08_ledger_criticalpath';$contract="$q\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md";$dense="$q\p12_29m\dense_m.py";$b2='cl1329_keyan11\b2_1226\b2_item4b_01.py';$x="$root\cl1118_inputs";$fin="$x\DELIVERY_NDP08_LEDGER_FINAL_20261214.md";$prev=$o;$o="$prev\step_o";$keeper=$o;$o="$keeper\preflight";
function Confirm-Same($name,$actual,$want) {
 "$name observed=$actual expected=$want"
 if($actual -cne $want){throw $name}
}
function Confirm-Receipt($md,$claim,$sha){
 $lines=Get-Content $claim
 Confirm-Same $claim $lines[-1] 'RESULT: PASS'
 Confirm-Same $md $lines[1] "draft sha256 after fill: $sha"
}
Confirm-Same $b (Get-FileHash $b).Hash.ToLower() $bh
Confirm-Same $a (Get-FileHash $a).Hash.ToLower() $h
Confirm-Receipt $a $b $h
$ids=13,27,1800,4038,4818,4819,4824,4825,4848,5800,6196,6248,6249,6250,6252,6253,6283,6284,6304,6309,6310
foreach($id in $ids){
 $f=$pins[$id]
 $lines=@(Get-Content $a|Where-Object {$_ -like "C$id | sha | *"})
 Confirm-Same "C$id" $lines.Count 1
 Confirm-Same $f (Get-FileHash $f).Hash.ToLower() ($lines[0].Split(' ')[-1])
}
foreach($id in 6248,6252,6309){Confirm-Receipt $pins[$id] $pins[($id+1)] (Get-FileHash $pins[$id]).Hash.ToLower()}
foreach($skillRow in Get-Content $pins[27]){$s,$v=$skillRow -split '\s+';Confirm-Same $s (Get-FileHash "C:\Users\12254\.codex\skills\$s\SKILL.md").Hash.ToLower() $v}

$m="$keeper\HANDOFF_KEEPER_29O.md";$c="$keeper\CLAIMS_HANDOFF_KEEPER_29O.txt"
Confirm-Same 'keeper receipt' (Get-FileHash $c).Hash.ToLower() '221e25b422c7117a6a48de063aece8c410b288c486cb0019b29b10dd122d4b43'
Confirm-Same 'keeper' (Get-FileHash $m).Hash.ToLower() '893c31cbed8e9934215d724bd56f25b922a41584814485bb4ea260e0fcb91794'
Confirm-Receipt $m $c (Get-FileHash $m).Hash.ToLower()
'RESULT: PASS'
