$ErrorActionPreference='Stop'
function Compare-WF142Pin($name,$seen,$required) {
    Write-Output "$name expected=$required observed=$seen"
    if($seen -cne $required){throw $name}
}
$p='cl_mainline_operations_20261222/WF142_SOFTWARE_ONLY_r2.md'
$q='cl_mainline_operations_20261222/CLAIMS_WF142_SOFTWARE_ONLY_r2.txt'
Compare-WF142Pin grant (Get-FileHash $p).Hash.ToLower() '6f6c0090827ca741a4c87054dc7c5e30c0bb445664d838746560e19a92a7e6de'
Compare-WF142Pin proof (Get-FileHash $q).Hash.ToLower() '1d6505e36c1426934ca61942dd0d033ea9a1b6306f5f50c54678d4aa1f649ded'
$a=Get-Content -Encoding utf8 $q
Compare-WF142Pin result $a[-1] 'RESULT: PASS'
Compare-WF142Pin document $a[1] "draft sha256 after fill: $((Get-FileHash $p).Hash.ToLower())"
$i=0
foreach($line in (Get-Content -Encoding utf8 $p)){
 if($line -match '^C(\d\d) \| (sha|exec) \| T5\\(.+?) \| ([0-9a-f]{64})$'){
   $i++
   $id=$Matches[1];$path=$Matches[3];$want=$Matches[4]
   if($path -match 'truth|真值|sealed|封存|confirmation|judgement' -or $id -ne $i.ToString('00')){throw $id}
   Compare-WF142Pin "C$id $path" (Get-FileHash -LiteralPath $path).Hash.ToLower() $want
 }
}
Compare-WF142Pin bound $i 36
Compare-WF142Pin issue (Test-Path -LiteralPath 'cl1330_keyan10/wf/approval22/preflight13/sw142_pc01/issue_WF142_SOFTWARE_ONLY') $false
Compare-WF142Pin now_window (([DateTimeOffset]::Now -ge [DateTimeOffset]'2026-12-22T13:17:35+08:00') -and ([DateTimeOffset]::Now -lt [DateTimeOffset]'2026-12-22T15:17:35+08:00')) $true
Get-Date -Format o
python -IBS -X utf8 cl1330_keyan10/wf/approval22/preflight13/sw142_pc01/desk142.py verify
if($LASTEXITCODE -ne 0){throw 'verify'}
$o=python -IBS -X utf8 cl1330_keyan10/wf/approval22/preflight13/sw142_pc01/desk142.py review cl_mainline_operations_20261222/WF142_SOFTWARE_ONLY_r2.md 6f6c0090827ca741a4c87054dc7c5e30c0bb445664d838746560e19a92a7e6de 1d6505e36c1426934ca61942dd0d033ea9a1b6306f5f50c54678d4aa1f649ded 2026-12-22T13:17:35+08:00 2026-12-22T15:17:35+08:00
$o
if($LASTEXITCODE -ne 0){throw 'review'}
Compare-WF142Pin review $o[-1] 'ticket 152408e3e1cae96e436d7f57452d40f332cd1e276fc7d317c759a17a28ba1126 request 90fd1745b2a3eea48195b175787a69395ba2cff7dc904e160dfa55a17a438907 bytes 444481 window 2026-12-22T13:17:35+08:00 2026-12-22T15:17:35+08:00'
