$ErrorActionPreference='Stop';$t='cl_mainline_coord_resume_20261226\takeover';$a="$t\PACKAGE_CONTACT_29O.md";$b="$t\CLAIMS_PACKAGE_CONTACT_29O.txt";$h='e04f6b1433b7f389ad0faa68da4f82dd35df73df2b3aa5e1727c6241206b2fca';$bh='64873655d1660c6ce48b3c0d0960f6c6af0e5f07761dcec4b9b764949e3f5e88';if((Get-FileHash $b).Hash -ne $bh -or (Get-Content $b -Tail 1) -cne 'RESULT: PASS' -or (Get-Content $b -Head 2)[1] -cne "draft sha256 after fill: $h" -or (Get-FileHash $a).Hash -ne $h){throw 'dispatch'};$pins=@{};Get-Content $a|ForEach-Object {if($_ -match '^C(\d+) \| sha \| T5\\(.+) \| ([a-f0-9]{64})$'){$pins[[int]$Matches[1]]=$Matches[2]}};$pre='cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight';$wrap='cl131_post_seed2_tools\phase_b\ssh_log.py';$o=Join-Path (Split-Path $pre) 'install_ready';$old="$t\wfdeploy29k\install.py.in";$oldplan="$t\P12_WF_INSTALL_29K_r2.md";
function Check-Equal($item,$x,$y) {
 "$item observed=$x expected=$y"
 if($x -cne $y){throw $item}
}
Check-Equal 'dispatch' (Get-FileHash $a).Hash.ToLower() $h
Check-Equal 'receipt' (Get-FileHash $b).Hash.ToLower() $bh
Check-Equal 'result' (Get-Content $b -Tail 1) 'RESULT: PASS'
Check-Equal 'binding' (Get-Content $b -Head 2)[1] "draft sha256 after fill: $h"
function Check-Refs($doc,$ids){
 foreach($id in $ids){
  $line=@(Get-Content $doc|Where-Object {$_ -like "C$id | sha | *"})
  Check-Equal "C$id" $line.Count 1
  $null,$null,$path,$pin=$line[0] -split ' \| '
  Check-Equal "C$id" (Get-FileHash -LiteralPath $path.Substring(3)).Hash.ToLower() $pin
 }
}
Check-Refs $a @(13,27,1800,4038,5800,6196,6252,6333,6340,6341,6367,6425,6426,6429,6430,6431,6432)
foreach($id in 6340,6425){
 Check-Equal "C$id" (Get-Content $pins[($id+1)] -Tail 1) 'RESULT: PASS'
 Check-Equal "C$id" (Get-Content $pins[($id+1)] -Head 2)[1] ("draft sha256 after fill: "+(Get-FileHash $pins[$id]).Hash.ToLower())
}
Check-Refs $pins[6425] @(1217,1227,1229,1233,3895,4818,4819,4848,6304)
foreach($skillRow in Get-Content $pins[27]){$s,$v=$skillRow -split '\s+';Check-Equal $s (Get-FileHash "C:\Users\12254\.codex\skills\$s\SKILL.md").Hash.ToLower() $v}
'RESULT: PASS'
