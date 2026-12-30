$ErrorActionPreference='Stop';$t='cl_mainline_coord_resume_20261226\takeover';$a="$t\ND_PRIVATE_REQUEST_BIND_29O.md";$b="$t\CLAIMS_ND_PRIVATE_REQUEST_BIND_29O.txt";$h='5310269f105f6da2a4ed2f0a430aeacdaa057cb6e848a77b4d77db2c6f5982c3';$bh='ba9c10bba76363fe75cf1d4c1959a57fc7682ed619c6b2805350198c755b35a7';if((Get-FileHash $b).Hash -ne $bh -or (Get-Content $b -Tail 1) -cne 'RESULT: PASS' -or (Get-Content $b -Head 2)[1] -cne "draft sha256 after fill: $h" -or (Get-FileHash $a).Hash -ne $h){throw 'order'};$o='cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready';if((Get-FileHash "$o\records\compose.txt").Hash -ne '65d430fcf3b0fa09cfd2f1d254bdc3f08f221c54a3a7d2dd870b268b6c6e37c7' -or (Get-FileHash "$t\CLAIMS_ND_SW_ONCE_29O.txt").Hash -ne 'd4b0b38c5e1f47514b0b61618ed6f03ad9bca91e72afb29571022eb2c1e37989'){throw 'ref'};
function Assert-Contact($id,$x,$y){
 "$id observed=$x expected=$y"
 if($x -cne $y){throw 'mismatch'}
}
Assert-Contact 'order' (Get-FileHash $a).Hash.ToLower() $h
Assert-Contact 'receipt' (Get-FileHash $b).Hash.ToLower() $bh
Assert-Contact 'fill' (Get-Content $b -Head 2)[1] "draft sha256 after fill: $h"
Assert-Contact 'result' (Get-Content $b -Tail 1) 'RESULT: PASS'
foreach($id in 13,27,1800,6340,6435,6467,6494,6495,6528,6559,6560,6561,6568){
 $row=@(Get-Content $a|Where-Object {$_ -like "C$id | sha | *"})
 Assert-Contact "C$id" $row.Count 1
 $f=$row[0].Split('|')
 Assert-Contact "C$id" (Get-FileHash -LiteralPath $f[2].Trim().Substring(3)).Hash.ToLower() $f[3].Trim()
}
foreach($row in Get-Content "cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv"){
 $sn,$sv=$row -split '\s+'
 Assert-Contact $sn (Get-FileHash "C:\Users\12254\.codex\skills\$sn\SKILL.md").Hash.ToLower() $sv
}
Assert-Contact 'old order' (Get-Content "$t\CLAIMS_ND_SW_ONCE_29O.txt" -Tail 1) 'RESULT: REFUSE'
'RESULT: PASS'
