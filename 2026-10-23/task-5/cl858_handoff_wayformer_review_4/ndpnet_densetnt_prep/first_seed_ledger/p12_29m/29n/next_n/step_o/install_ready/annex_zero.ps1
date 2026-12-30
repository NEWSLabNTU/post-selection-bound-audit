$ErrorActionPreference='Stop';$t='cl_mainline_coord_resume_20261226\takeover';$u="$t\P12_PRIVATE_ANNEX_REVIEW_29O.md";$v="$t\CLAIMS_P12_PRIVATE_ANNEX_REVIEW_29O.txt";$uh='5f32e3c8e6bf90fc0e96d0ae0e6d76cbafa422f65b6d6eadf026538acff6c334';$vh='3d203ed11837e9624ed81a9e46e1a7684ce7304d965346b5f2800ac0bd1929fe';if((Get-FileHash $v).Hash -ne $vh -or (Get-Content $v -Tail 1) -cne 'RESULT: PASS' -or (Get-Content $v -Head 2)[1] -cne "draft sha256 after fill: $uh" -or (Get-FileHash $u).Hash -ne $uh){throw 'order'};$ErrorActionPreference='Stop';$t='cl_mainline_coord_resume_20261226\takeover';$a="$t\PACKAGE_CONTACT_29O.md";$b="$t\CLAIMS_PACKAGE_CONTACT_29O.txt";$h='e04f6b1433b7f389ad0faa68da4f82dd35df73df2b3aa5e1727c6241206b2fca';$bh='64873655d1660c6ce48b3c0d0960f6c6af0e5f07761dcec4b9b764949e3f5e88';if((Get-FileHash $b).Hash -ne $bh -or (Get-Content $b -Tail 1) -cne 'RESULT: PASS' -or (Get-Content $b -Head 2)[1] -cne "draft sha256 after fill: $h" -or (Get-FileHash $a).Hash -ne $h){throw 'dispatch'};$pins=@{};Get-Content $a|ForEach-Object {if($_ -match '^C(\d+) \| sha \| T5\\(.+) \| ([a-f0-9]{64})$'){$pins[[int]$Matches[1]]=$Matches[2]}};$pre='cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight';$wrap='cl131_post_seed2_tools\phase_b\ssh_log.py';$o=Join-Path (Split-Path $pre) 'install_ready';$old="$t\wfdeploy29k\install.py.in";$oldplan="$t\P12_WF_INSTALL_29K_r2.md";if((Get-FileHash "$o\records\gate_reason.txt").Hash -ne 'd96279d9563f59fc5055ab4dbfdb3a1a1b5312ccacdfe17468051264cb3aa21f'){throw 'reason'};
function Confirm-Pin($n,$obs,$exp){
 "$n observed=$obs expected=$exp"
 if($obs -cne $exp){throw 'changed'}
}
Confirm-Pin 'order' (Get-FileHash $u).Hash.ToLower() $uh
Confirm-Pin 'receipt' (Get-FileHash $v).Hash.ToLower() $vh
Confirm-Pin 'binding' (Get-Content $v -Head 2)[1] "draft sha256 after fill: $uh"
Confirm-Pin 'result' (Get-Content $v -Tail 1) 'RESULT: PASS'
foreach($id in 13,27,1800,4038,5800,6340,6341,6435,6436,6457,6484,6485,6494,6495,6511,6512,6526){
 $row=@(Get-Content $u |Where-Object {$_ -like "C$id | sha | *"})
 Confirm-Pin "C$id" $row.Count 1
 $pieces=$row[0].Split('|')
 Confirm-Pin "C$id" (Get-FileHash -LiteralPath $pieces[2].Trim().Substring(3)).Hash.ToLower() $pieces[3].Trim()
}
foreach($skillRow in Get-Content $pins[27]){$s,$hash=$skillRow -split '\s+';Confirm-Pin $s (Get-FileHash "C:\Users\12254\.codex\skills\$s\SKILL.md").Hash.ToLower() $hash}
'RESULT: PASS'
