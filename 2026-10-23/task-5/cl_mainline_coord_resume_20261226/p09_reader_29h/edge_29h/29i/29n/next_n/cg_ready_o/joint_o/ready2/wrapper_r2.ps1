Get-FileHash -LiteralPath $files | ForEach-Object {$_.Hash.ToLower()} | Out-File -Encoding ascii -NoClobber "$out/before.txt"
python -IB -X utf8 "$r/check_ready2.py" 1>"$out/result_ready2.txt" 2>"$out/stderr.txt"
$rc=$LASTEXITCODE
Get-FileHash -LiteralPath $files | ForEach-Object {$_.Hash.ToLower()} | Out-File -Encoding ascii -NoClobber "$out/after.txt"
Get-Content -LiteralPath "$out/result_ready2.txt","$out/stderr.txt"
exit $rc
