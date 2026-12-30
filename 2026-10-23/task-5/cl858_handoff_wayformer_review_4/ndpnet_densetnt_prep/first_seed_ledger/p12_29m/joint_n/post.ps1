$ErrorActionPreference='Stop';$t='cl_mainline_coord_resume_20261226\takeover';$a="$t\P12_FIT_AND_DEV08_ISSUER_29N.md";$b="$t\CLAIMS_P12_FIT_AND_DEV08_ISSUER_29N.txt";$root="cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger";$prior="$root\p12_29m";$last="$prior\29n";$n2="$prior\29n2";$o="$prior\joint_n";$p='cl1329_keyan11\primary_29a';$pins=@{};Get-Content $a |ForEach-Object {if($_ -match '^C(\d+) \| sha \| T5\\(.+) \| ([a-f0-9]{64})$'){$pins[[int]$Matches[1]]=$Matches[2]}};function Read-NdpLines($f,$pat){Select-String -LiteralPath $f -Pattern $pat|ForEach-Object {"$($_.LineNumber) "+$_.Line}};$link="$p\p12_29h\link_h";$i="$link\29i";$next="$i\next";function Show-Part($f,$nums){$s=Get-Content $f;foreach($n in $nums){if($n -le $s.Count){"$n "+$s[$n-1]}}};$d='cl1329_keyan11\deep_1225\deep_02.py';$w='cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\n0_ledger_r4.py';$main='cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py';$r9=Join-Path (Split-Path $main) 'r9_input.py';$reader=Join-Path (Split-Path (Split-Path $main)) 'cl1084_g\candidate\reader_r2.py';$prim=Join-Path (Split-Path $main) 'primitives.py';$fit="$t\p12_f029_29m\f029.py";$job="$t\p12_f029_29m\r2\job29r2.py";$refs=Join-Path (Split-Path $main) 'ledger_refs.json';$exp="$root\cl1169_export";$delivery="$exp\DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md";$adm="$root\cl1330\NDP_CL1330.md";$wrap='cl131_post_seed2_tools\phase_b\ssh_log.py';$log='cl131_post_seed2_tools\phase_b\ssh_log\12825_10.4.42.241';$j=$o;
function Compare-Field($k,$x,$y){"$k observed=$x expected=$y";if($x -cne $y){throw $k}}
$m=Get-Content "$log\meta.json" -Raw|ConvertFrom-Json
Compare-Field number $m.n 12825
Compare-Field host $m.host '10.4.42.241'
Compare-Field rc $m.rc 0
Compare-Field start ([regex]::Match((Get-Content "$log\meta.json" -Raw),'"start": "(.{19})').Groups[1].Value) '2026-12-29T13:19:07'
Compare-Field end ([regex]::Match((Get-Content "$log\meta.json" -Raw),'"end": "(.{19})').Groups[1].Value) '2026-12-29T13:19:08'
$raw=[IO.File]::ReadAllText((Resolve-Path "$log\request.txt").Path)
[byte[]]$lf=[Text.Encoding]::UTF8.GetBytes($raw.Replace("`r`n","`n"))
$hash=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($lf)).Replace('-','').ToLower()
Compare-Field 'request LF' $hash '34fa55a99f61002d80669e6d8207c9e9fff25a656c9068c4edd75835ec3bed93'
Compare-Field 'request meta' $m.request_sha256 $hash
Compare-Field 'CRLF disk' ((Get-FileHash "$log\request.txt").Hash.ToLower()) 'b1c4c48550d35a4edf653d7479b5480f5019771f59bb8d33028a38547aabe4ea'
Compare-Field stdout (Get-FileHash "$log\stdout.txt").Hash.ToLower() $m.stdout_sha256
Compare-Field stderr (Get-FileHash "$log\stderr.txt").Hash.ToLower() $m.stderr_sha256
Compare-Field stdoutBytes (Get-Item "$log\stdout.txt").Length 41
Compare-Field stderrBytes (Get-Item "$log\stderr.txt").Length 0
Compare-Field response (Get-Content "$log\stdout.txt" -Raw).TrimEnd() 'NDP_ADMIN_ONLY pair=2 seeds=3 metadata=9'
'RESULT: PASS'
