$ErrorActionPreference='Stop';$t='cl_mainline_coord_resume_20261226\takeover';$a="$t\PRIMARY_HANDOFF_BOUNDARIES_29O.md";$b="$t\CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt";$h='5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23';$bh='8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054';$o='cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready';if((Get-FileHash $b).Hash -ne $bh -or (Get-Content $b -Tail 1) -cne 'RESULT: PASS' -or (Get-Content $b -Head 2)[1] -cne "draft sha256 after fill: $h" -or (Get-FileHash $a).Hash -ne $h){throw 'order'};$p=Split-Path $o;$j='cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o';$o="$p\ready2";$r="$t\records";$u=$o;$o="$u\landing_o";
function Compare-Boundary($k,$x,$y){"$k observed=$x expected=$y";if($x -cne $y){throw 'mismatch'}}
Compare-Boundary 'order' (Get-FileHash $a).Hash.ToLower() $h
Compare-Boundary 'receipt' (Get-FileHash $b).Hash.ToLower() $bh
Compare-Boundary 'fill' (Get-Content $b -Head 2)[1] "draft sha256 after fill: $h"
Compare-Boundary 'result' (Get-Content $b -Tail 1) 'RESULT: PASS'
foreach($id in 13,27,1800,4038,5800,6196,6340,6429,6640,6676,6677,6688,6696,6714,6715,6717){
 $row=@(Get-Content $a|Where-Object {$_ -like "C$id | sha | *"})
 Compare-Boundary "C$id" $row.Count 1
 $f=$row[0].Split('|')
 Compare-Boundary "C$id" (Get-FileHash -LiteralPath $f[2].Trim().Substring(3)).Hash.ToLower() $f[3].Trim()
 $row[0]
}
foreach($row in Get-Content "cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv"){
 $sn,$sv=$row -split '\s+'
 Compare-Boundary $sn (Get-FileHash "C:\Users\12254\.codex\skills\$sn\SKILL.md").Hash.ToLower() $sv
}
foreach($id in 6250,1246,1247,1248,1249,1227,1228,6283,1321,1323){
 $row=@(Get-Content "$u\HANDOFF_ND_READY2.md"|Where-Object {$_ -like "C$id | sha | *"})
 Compare-Boundary "C$id" $row.Count 1
 $f=$row[0].Split('|')
 Compare-Boundary "C$id" (Get-FileHash -LiteralPath $f[2].Trim().Substring(3)).Hash.ToLower() $f[3].Trim()
 $row[0]
}
'RESULT: PASS'
