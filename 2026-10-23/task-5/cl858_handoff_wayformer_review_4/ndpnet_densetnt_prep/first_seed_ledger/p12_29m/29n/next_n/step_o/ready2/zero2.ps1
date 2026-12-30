$ErrorActionPreference='Stop';$t='cl_mainline_coord_resume_20261226\takeover';$a="$t\P12_PRIVATE_CONTROL_READY_29O.md";$b="$t\CLAIMS_P12_PRIVATE_CONTROL_READY_29O.txt";$h='2671b80d67d47afe6bd5e5c4cb4b59d8f718ad99d54d5a11cdb08cdd67cdb283';$bh='b9ae3bef7ddb447f5241d7b1c225efab0b9073738e8fc481a9f612f87e5ffd6d';$o='cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready';if((Get-FileHash $b).Hash -ne $bh -or (Get-Content $b -Tail 1) -cne 'RESULT: PASS' -or (Get-Content $b -Head 2)[1] -cne "draft sha256 after fill: $h" -or (Get-FileHash $a).Hash -ne $h){throw 'order'};$p=Split-Path $o;$j='cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o';$o="$p\ready2";$r="$t\records";
function Confirm-Ready2($k,$x,$y){"$k observed=$x expected=$y";if($x -cne $y){throw 'mismatch'}}
Confirm-Ready2 'order' (Get-FileHash $a).Hash.ToLower() $h
Confirm-Ready2 'receipt' (Get-FileHash $b).Hash.ToLower() $bh
Confirm-Ready2 'fill' (Get-Content $b -Head 2)[1] "draft sha256 after fill: $h"
Confirm-Ready2 'result' (Get-Content $b -Tail 1) 'RESULT: PASS'
foreach($id in 13,27,1800,4038,5800,6196,6250,6304,6340,6341,6425,6429,6435,6585,6586,6587,6588,6612,6614,6615,6626,6627){
 $row=@(Get-Content $a|Where-Object {$_ -like "C$id | sha | *"})
 Confirm-Ready2 "C$id" $row.Count 1
 $f=$row[0].Split('|')
 Confirm-Ready2 "C$id" (Get-FileHash -LiteralPath $f[2].Trim().Substring(3)).Hash.ToLower() $f[3].Trim()
 $row[0]
}
foreach($row in Get-Content "cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv"){
 $sn,$sv=$row -split '\s+'
 Confirm-Ready2 $sn (Get-FileHash "C:\Users\12254\.codex\skills\$sn\SKILL.md").Hash.ToLower() $sv
}
Confirm-Ready2 'scan' (Get-FileHash "$r\nd29o_sw01_scan.txt").Hash.ToLower() '36e7df473aaed983014378a9d804ef24a35664aaf09c2bedfda2f04589e99d30'
Confirm-Ready2 'status' (Get-FileHash "$r\nd29o_sw01_admin.txt").Hash.ToLower() '3fd33bd137ae081d84776f48899aceea430de8a5fc3e4edb600399a0e09846da'
Confirm-Ready2 'exit' (Get-Content "$r\nd29o_sw01_scan.txt" -Tail 1) 'RESULT: PASS'
'RESULT: PASS'
