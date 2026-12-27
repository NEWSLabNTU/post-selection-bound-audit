# PC-only receipt reconciliation and arithmetic. PowerShell text and hashes only.
# No product code import, execution, test case, site call, claim or change of original.
$ErrorActionPreference='Stop'
function Show-ReceiptField($label,$got,$expected) {
    Write-Output "$label observed=$got expected=$expected"
    if($got -cne $expected){throw "Receipt conflict $label"}
}
function Show-FilePin($path,$expected) {
    Show-ReceiptField $path (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() $expected
}
$d='cl_mainline_next_after1323_20261218'
$j='cl1324_keyan10'
$w='cl1324_hp_origin'
$l='cl131_post_seed2_tools/phase_b/ssh_log/9691_10.4.42.241'
$f="$d/NEXT_KEYAN10_AFTER_CL1323.md"
$claims="$d/CLAIMS_NEXT_KEYAN10_AFTER_CL1323.txt"
$draft='d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd'
Show-FilePin $f $draft
Show-FilePin $claims '132b0d64ef545adc769ca434572afc538ea42da6f2d61ab2c22490097ff963cc'
$c=Get-Content -LiteralPath $claims
Show-ReceiptField 'draft in adjacent receipt' ($c[1].Split(' ')[-1]) $draft
Show-ReceiptField 'gate' $c[-1] 'RESULT: PASS'
$refs=0
foreach($line in $c){
    if($line -match '^(C(?:01|04|15|20|24|25|26|27|28|34|35)) sha (.*?) expected ([a-f0-9]+) \| observed ([a-f0-9]+) \| MATCH'){
        Show-ReceiptField $Matches[1] $Matches[4] $Matches[3]
        Show-FilePin $Matches[2] $Matches[3]
        $refs++
    }
}
Show-ReceiptField 'applicable claims' $refs 11
$event="$j/hp/event241.py"
Show-FilePin $event 'a5b34407abb5645df633c70458101667fb0ba4777b92e644620a2bda966ce54b'
$ev=Get-Content -LiteralPath $event -Raw
foreach($pair in @{'OWNER'="$j/OWNER_HP24.txt";'OFF'="$j/PC_OFF_241.txt";'LOAD'="$w/cold/load24.py"}.GetEnumerator()){
    $match=[regex]::Match($ev,"(?m)^"+$pair.Key+"='([0-9a-f]{64})'")
    Show-FilePin $pair.Value $match.Groups[1].Value
}
Show-FilePin "$w/cold/COLD.tsv" '161f138ea872492a15a2dddf4cce9162afad5b35838e7446e08bc58882b53588'
Show-FilePin "$w/records/receipt9684.txt" 'babe8b03d84d00e60abbeb969be863c3ae2e6db1ce7a486875bd1d0dab799296'
$receipt='cl131_post_seed2_tools/phase_b/ssh_log/9684_10.4.42.241/stdout.txt'
Show-FilePin $receipt 'dcc42b3393e61d0bdc1e055b9a27e406f7763b4f88bedd26d556710e9188002c'
$installed=Get-Content -LiteralPath $receipt
$loader=Get-Content -LiteralPath "$w/cold/load24.py" -Raw
$accept=Get-Content -LiteralPath "$j/hp/accept24_split.py" -Raw
foreach($row in Get-Content -LiteralPath "$w/cold/COLD.tsv"){
    $h,$file=$row.Split([char]9)
    $folder=if($file -in @('registry24.py','accept24_split.py')){"$j/hp"}else{$w}
    Show-FilePin "$folder/$file" $h
    $runtime=if($file -eq 'accept24_split.py'){$ev}else{$accept}
    Show-ReceiptField "cold $file" ($installed -contains "$file $((Get-Item -LiteralPath "$folder/$file").Length) $h") $true
    Show-ReceiptField "loader and receiver $file" ($loader.Contains($h) -and $runtime.Contains($h)) $true
}
Show-FilePin "$w/records/FILES_r2.tsv" 'd937a7cc47c0e2df4c417556940c0a898a62478f09ca6eb8245331928eb56c64'
foreach($row in Get-Content -LiteralPath "$w/records/FILES_r2.tsv"){
    $h,$file=$row.Split([char]9)
    if($file -match '/(origin_outer|limits18|phase_handoff|operator_inputs)\.py$'){ Show-FilePin "cl1321_hp_origin/bytes_delta/T5/$file" $h }
    if($file -eq 'cl1312_hp_origin/resources.py'){ Show-FilePin $file $h }
}
Show-FilePin "$l/meta.json" '1f1dacba4531a454c084b8acba942fbd46026f8c2e62993fa855df7143488823'
$meta=Get-Content -LiteralPath "$l/meta.json" -Raw |ConvertFrom-Json
Show-ReceiptField 'receipt' "$($meta.n)/$($meta.host)/$($meta.rc)" '9691/10.4.42.241/0'
Show-FilePin "$l/stdout.txt" $meta.stdout_sha256
Show-FilePin "$l/stderr.txt" $meta.stderr_sha256
Show-FilePin "$l/request.txt" 'c678237c685a18df83c8d7c82c58baa20f090243f2aaf23de88a614562bbea1a'
Show-FilePin "$j/work/wf17_24.txt" '7d2953bf44d82e79258bb6627cfffb47f9870efa64fe59ccf3d32b5ee5bff465'
$lines=Get-Content -LiteralPath "$l/stdout.txt"
$s=($lines[6]|ConvertFrom-Json).site
$r=$s.resources
Write-Output "#9691 stdout L7 at $($s.at) ns workflow WF-install only, host $($s.runtime.host) UID $($s.runtime.uid) GPU $($s.gpu.info) apps $($s.gpu.apps)"
Write-Output "observer RAM $($r.memory) disk $($r.disk) inodes $($r.inodes) NOFILE $($r.limits.NOFILE) used $($r.fd_count) room $($r.fd_room) AS $($r.limits.AS) user and group quota $($r.quota | ConvertTo-Json -Compress)"
Show-FilePin 'cl1316_hp_origin/resource16.py' 'dcb536de07ca5babc5b0f41d3c3046190c199f58f08a10a7529bf8c4d916f831'
Show-FilePin 'cl1319_hp_origin/overlap19.py' 'ec0b0cfedff06d8824f79ee52897c2706d4e38c2d03a2e2602a32f8b446c52e3'
Show-FilePin 'cl1319_hp_origin/records/overlap.txt' 'b4bf7c9099a113e026dd06f22b1760f1131bc0a8624a7ad9b8948085261872a8'
$ram=[long]$r.memory
$gpu=[long]$s.gpu.info[4]*1048576
$base=74832956439L
$block=41478758L
$numeric=17007168L+[long][math]::Floor($block/7233)*1208
$partial=$base+2*$block+3*$numeric
$wf=7144328420L
$held=42229316L
$expanded=$wf+213864216L+937280000L
Write-Output 'All values bytes. Conditional capacity only. Do not count observer-resident jobs twice.'
Write-Output "Strict base $base extra envelope for planned[10]+cpu_h[3]+concurrency $($ram-$base-1)"
Write-Output "Partial 2M=$($block*2) numeric per seed=$numeric total=$partial unpriced room=$($ram-$partial-1)"
Write-Output "WF-only incremental scenario $wf room $($ram-$partial-$wf-1) with retained combo room $($ram-$partial-$wf-$held-1) with separate simultaneous B128 room $($ram-$partial-$wf-$held-20459520-1)"
Write-Output "WF including O and RNG $expanded and retained combo room $($ram-$partial-$expanded-$held-1)"
Write-Output "Disk above 2 GiB physical $($r.disk-2147483648L) conditional on additional B3 minimum $($r.disk-2147483648L-29030141952L) effective quota UNKNOWN"
Write-Output "GPU available $gpu five terms combined strict limit $($gpu-1) remaining over model+IO+dense score reference $($gpu-6026776-9305088-754974720-1) BUSY"
Write-Output 'Stage / payload / selected increment / subtotal / residual after selected / residual with WF ref, before global max. Unbounded private costs remain.'
foreach($line in Get-Content -LiteralPath 'cl1319_hp_origin/records/overlap.txt'){
    if($line -match '^((?:cache|load|cpu|weight|pair|send|audit)\d) (\d+) (\d+) (\d+) .* UNBOUND$'){
        $subtotal=[long]$Matches[4]
        Write-Output "$($Matches[1]) $($Matches[2]) $($Matches[3]) $subtotal $($ram-$subtotal-1) $($ram-$subtotal-$wf-1)"
    }
}
foreach($h in 30.38,30.48,56.88){
    $secs=[long]($h*3600)
    Write-Output "Pair-only scenario $h hours $secs seconds $($secs*1000000000L) ns plus original overhead. No live lease inferred."
}
