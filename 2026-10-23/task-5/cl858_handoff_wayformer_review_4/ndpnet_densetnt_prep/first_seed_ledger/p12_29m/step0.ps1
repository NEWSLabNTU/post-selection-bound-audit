$ErrorActionPreference='Stop';$t='cl_mainline_coord_resume_20261226\takeover';$a="$t\P12_NDP_DENSE_ADAPTERS_29M.md";$b="$t\CLAIMS_P12_NDP_DENSE_ADAPTERS_29M.txt";$root="cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger";$o="$root\p12_29m";$p='cl1329_keyan11\primary_29a';$pins=@{};Get-Content $a |ForEach-Object {if($_ -match '^C(\d+) \| sha \| T5\\(.+) \| ([a-f0-9]{64})$'){$pins[[int]$Matches[1]]=$Matches[2]}};function Read-NdpLines($f,$pat){Select-String -LiteralPath $f -Pattern $pat|ForEach-Object {"$($_.LineNumber) "+$_.Line}};
function Confirm-Same($name,$actual,$want) {
 "$name observed=$actual expected=$want"
 if($actual -cne $want){throw $name}
}
function Confirm-Receipt($md,$claim,$sha){
 $lines=Get-Content $claim
 Confirm-Same $claim $lines[-1] 'RESULT: PASS'
 Confirm-Same $md $lines[1] "draft sha256 after fill: $sha"
}
$h='dd9375130665e3c858ac7893c4f5f24e55c783c069008f5be079e30ced99457a'
Confirm-Same $b (Get-FileHash $b).Hash.ToLower() 'd88804eb81760a6c0829665c67e1bbefa63b0ae0d20d2fbf51fe8dd30c0ea3cb'
Confirm-Same $a (Get-FileHash $a).Hash.ToLower() $h
Confirm-Receipt $a $b $h
$ids=13,27,1800,3840,3867,3868,3869,3870,3875,4038,4463,4513,4576,5012,5360
foreach($id in $ids){
 $f=$pins[$id]
 $lines=@(Get-Content $a|Where-Object {$_ -like "C$id | sha | *"})
 Confirm-Same "C$id" $lines.Count 1
 Confirm-Same $f (Get-FileHash $f).Hash.ToLower() ($lines[0].Split(' ')[-1])
}
foreach($id in 3867,3869){Confirm-Receipt $pins[$id] $pins[($id+1)] (Get-FileHash $pins[$id]).Hash.ToLower()}
foreach($r in Get-Content $pins[27]){$s,$v=$r -split '\s+';Confirm-Same $s (Get-FileHash "C:\Users\12254\.codex\skills\$s\SKILL.md").Hash.ToLower() $v}

