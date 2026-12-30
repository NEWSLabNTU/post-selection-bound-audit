$ErrorActionPreference='Stop';$t='cl_mainline_coord_resume_20261226\takeover';$a="$t\P12_AND_DEV08_EXECUTORS_29N.md";$b="$t\CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt";$root="cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger";$prior="$root\p12_29m";$last="$prior\29n";$n2="$prior\29n2";$o="$prior\joint_n";$p='cl1329_keyan11\primary_29a';$pins=@{};Get-Content $a |ForEach-Object {if($_ -match '^C(\d+) \| sha \| T5\\(.+) \| ([a-f0-9]{64})$'){$pins[[int]$Matches[1]]=$Matches[2]}};function Read-NdpLines($f,$pat){Select-String -LiteralPath $f -Pattern $pat|ForEach-Object {"$($_.LineNumber) "+$_.Line}};$link="$p\p12_29h\link_h";$i="$link\29i";$next="$i\next";function Show-Part($f,$nums){$s=Get-Content $f;foreach($n in $nums){if($n -le $s.Count){"$n "+$s[$n-1]}}};$d='cl1329_keyan11\deep_1225\deep_02.py';$w='cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\n0_ledger_r4.py';$main='cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py';$r9=Join-Path (Split-Path $main) 'r9_input.py';$reader=Join-Path (Split-Path (Split-Path $main)) 'cl1084_g\candidate\reader_r2.py';$prim=Join-Path (Split-Path $main) 'primitives.py';$fit="$t\p12_f029_29m\f029.py";$job="$t\p12_f029_29m\r2\job29r2.py";$refs=Join-Path (Split-Path $main) 'ledger_refs.json';$exp="$root\cl1169_export";$delivery="$exp\DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md";$adm="$root\cl1330\NDP_CL1330.md";
function Confirm-Same($name,$actual,$want) {
 "$name observed=$actual expected=$want"
 if($actual -cne $want){throw $name}
}
function Confirm-Receipt($md,$claim,$sha){
 $lines=Get-Content $claim
 Confirm-Same $claim $lines[-1] 'RESULT: PASS'
 Confirm-Same $md $lines[1] "draft sha256 after fill: $sha"
}
$h='37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6'
Confirm-Same $b (Get-FileHash $b).Hash.ToLower() 'f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0'
Confirm-Same $a (Get-FileHash $a).Hash.ToLower() $h
Confirm-Receipt $a $b $h
$ids=13,27,1800,3875,4038,5800,5806,5843,5864,5867,5878,5917,5918,5919,5920,5921,5922,5923,5924
foreach($id in $ids){
 $f=$pins[$id]
 $lines=@(Get-Content $a|Where-Object {$_ -like "C$id | sha | *"})
 Confirm-Same "C$id" $lines.Count 1
 Confirm-Same $f (Get-FileHash $f).Hash.ToLower() ($lines[0].Split(' ')[-1])
}
foreach($id in 5923){Confirm-Receipt $pins[$id] $pins[($id+1)] (Get-FileHash $pins[$id]).Hash.ToLower()}
foreach($r in Get-Content $pins[27]){$s,$v=$r -split '\s+';Confirm-Same $s (Get-FileHash "C:\Users\12254\.codex\skills\$s\SKILL.md").Hash.ToLower() $v}

Confirm-Receipt $pins[5878] "$t\CLAIMS_PRIMARY_BIND_AND_PREP_29N.txt" (Get-FileHash $pins[5878]).Hash.ToLower()
Confirm-Same 'prior receipt' (Get-FileHash "$t\CLAIMS_PRIMARY_BIND_AND_PREP_29N.txt").Hash.ToLower() 'd5696f6f4cf82a1d0365e4faf484eedbe0adcff98cee331ad13ac43b4f387fbb'
Confirm-Receipt $pins[5806] "$t\CLAIMS_DISPATCH_PRIMARY_29N.txt" (Get-FileHash $pins[5806]).Hash.ToLower()
Confirm-Receipt $pins[5864] "$last\CLAIMS_HANDOFF_NDP_P12_29N.txt" (Get-FileHash $pins[5864]).Hash.ToLower()
