$ErrorActionPreference='Stop';$t='cl_mainline_coord_resume_20261226\takeover';$a="$t\ND_SW_ONCE_29O_r2.md";$b="$t\CLAIMS_ND_SW_ONCE_29O_r2.txt";$h='c063aa54e8c367821309e4097d33a471cb2ead1145799b8bd13d714f6c33476b';$bh='3979829913416e8fa3350ba1109d3040ecf047219ebdfc3229314a27576e8456';$o='cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready';if((Get-FileHash $b).Hash -ne $bh -or (Get-Content $b -Tail 1) -cne 'RESULT: PASS' -or (Get-Content $b -Head 2)[1] -cne "draft sha256 after fill: $h" -or (Get-FileHash $a).Hash -ne $h){throw 'order'};
function Assert-NdSW($id,$x,$y){
 "$id observed=$x expected=$y"
 if($x -cne $y){throw 'mismatch'}
}
Assert-NdSW 'order' (Get-FileHash $a).Hash.ToLower() $h
Assert-NdSW 'receipt' (Get-FileHash $b).Hash.ToLower() $bh
Assert-NdSW 'fill' (Get-Content $b -Head 2)[1] "draft sha256 after fill: $h"
Assert-NdSW 'result' (Get-Content $b -Tail 1) 'RESULT: PASS'
$data=Get-Content $a -Encoding UTF8
$ack=Get-Content $b -Encoding UTF8
$refs=@($data|Where-Object {$_ -match '^C\d+ \| (sha|exec) \| '})
Assert-NdSW 'references' $refs.Count 40
foreach($row in $refs){
 $id,$kind,$p,$pin=$row -split ' \| '
 if($id -eq 'C5211'){
  Assert-NdSW 'C5211-receipt-only' @($ack|Where-Object {$_ -like "C5211 sha *expected $pin | observed $pin | MATCH"}).Count 1
 }else{
  Assert-NdSW $id (Get-FileHash -LiteralPath $p.Substring(3)).Hash.ToLower() $pin
 }
}
foreach($row in Get-Content "cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv"){
 $sn,$sv=$row -split '\s+'
 Assert-NdSW $sn (Get-FileHash "C:\Users\12254\.codex\skills\$sn\SKILL.md").Hash.ToLower() $sv
}
Assert-NdSW 'entry' (Get-FileHash "$o\dispatch_r3.ps1").Hash.ToLower() '88b2645c114faf286d90576a4c28085c95b3027f38d92653852327d79438b8b8'
Assert-NdSW 'authorizer' (Get-FileHash "$o\issuer_r3.py").Hash.ToLower() '05a23cbfed5dd16011c433c80cf12f1e4fc651351d58e31455aebb3e00ee2efd'
Assert-NdSW 'annex' (Get-FileHash "$o\records\annex_r3Gate.txt").Hash.ToLower() '6e2fee21c0397de937202bfde6f409589f362de24c056a79fe385ff5c855691b'
Assert-NdSW 'compose' (Get-FileHash "$o\records\compose.txt").Hash.ToLower() '65d430fcf3b0fa09cfd2f1d254bdc3f08f221c54a3a7d2dd870b268b6c6e37c7'
Assert-NdSW 'handoff' (Get-FileHash "$o\HANDOFF_ND_BIND_R3.md").Hash.ToLower() '8b03962da5fe43c73681740ecb73054032cf61bf61e1bc4faef387d819996322'
Assert-NdSW 'handoff-ack' (Get-FileHash "$o\CLAIMS_HANDOFF_ND_BIND_R3.txt").Hash.ToLower() '898ac4d63b67436174326f5994bf2f4fcd70df455f7393a461e0e000366bd001'
foreach($file in 'CLAIMS_HANDOFF_ND_BIND_R3.txt','records\annex_r3Gate.txt','records\review_r3.txt','records\compose.txt','records\e\verify_e.txt'){
 Assert-NdSW $file (Get-Content "$o\$file" -Tail 1) 'RESULT: PASS'
}
Assert-NdSW 'order-line' (($data|Where-Object {$_ -like 'NDP_INSTALL_ONCE*'}) -join ',') 'NDP_INSTALL_ONCE | ND29O-SW01 | ND29O-local | 1 | 241 | 180 | 1798526534 | 1798530134 | [C6467] | [C6581]'
Assert-NdSW 'action' (($data|Where-Object {$_ -like 'Action:*'}) -join ',') 'Action: run'
$now=[DateTimeOffset]::UtcNow.ToUnixTimeSeconds()
Assert-NdSW "time-$now" ($now -ge 1798526534 -and $now -lt 1798530134) $true
'RESULT: PASS'
