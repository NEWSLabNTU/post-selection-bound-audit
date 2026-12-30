$ErrorActionPreference='Stop';$t='cl_mainline_coord_resume_20261226\takeover';$a="$t\P12_ND_ORIGINAL_KIT_29O.md";$b="$t\CLAIMS_P12_ND_ORIGINAL_KIT_29O.txt";$h='f58e97f7b918c26d284e2c517f5d90d2197a2ae2678b2760c67f6f6ced2380b3';$bh='8cba639f3c6c489490ccc0d6640a0d4c99b38e4a9ab7b39a3086861944a6c483';$o='cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready';if((Get-FileHash $b).Hash -ne $bh -or (Get-Content $b -Tail 1) -cne 'RESULT: PASS' -or (Get-Content $b -Head 2)[1] -cne "draft sha256 after fill: $h" -or (Get-FileHash $a).Hash -ne $h){throw 'order'};$p=Split-Path $o;$j='cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o';$o="$p\ready2";$r="$t\records";$u=$o;$o="$u\landing_o";$l=$o;$o="$u\issuance_o";
function Compare-Kit($k,$x,$y){"$k observed=$x expected=$y";if($x -cne $y){throw 'mismatch'}}
Compare-Kit 'order' (Get-FileHash $a).Hash.ToLower() $h
Compare-Kit 'receipt' (Get-FileHash $b).Hash.ToLower() $bh
Compare-Kit 'fill' (Get-Content $b -Head 2)[1] "draft sha256 after fill: $h"
Compare-Kit 'result' (Get-Content $b -Tail 1) 'RESULT: PASS'
foreach($pair in @(@($a,'^C\d+ \| sha \| ',22),@("$l\HANDOFF_FIRST_USE.md",'^C(1227|1228|1247|1248|1249|1321|1323|6283) \| sha \| ',8),@("$u\HANDOFF_ND_READY2.md",'^C(1211|6626) \| sha \| ',2),@("$p\preflight\HANDOFF_NDP_PREFLIGHT_29O.md",'^C(710|1214) \| sha \| ',2))){
 $rows=@(Get-Content $pair[0]|Where-Object {$_ -match $pair[1]})
 Compare-Kit 'size' $rows.Count $pair[2]
 foreach($row in $rows){
  $f=$row.Split('|')
  Compare-Kit $f[0].Trim() (Get-FileHash -LiteralPath $f[2].Trim().Substring(3)).Hash.ToLower() $f[3].Trim()
  $row
 }
}
foreach($row in Get-Content "cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv"){
 $sn,$sv=$row -split '\s+'
 Compare-Kit $sn (Get-FileHash "C:\Users\12254\.codex\skills\$sn\SKILL.md").Hash.ToLower() $sv
}
Compare-Kit 'prior' (Get-Content "$l\CLAIMS_HANDOFF_FIRST_USE.txt" -Tail 1) 'RESULT: PASS'
Compare-Kit 'prior-fill' (Get-Content "$l\CLAIMS_HANDOFF_FIRST_USE.txt" -Head 2)[1] 'draft sha256 after fill: 8a296ebc388a60bb3a8741d545592869c8a88edbd68df4a9d8d2cd77c8c1f0db'
'RESULT: PASS'
