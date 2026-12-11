$ErrorActionPreference='Stop'
$taskRoot='C:\Users\12254\Documents\Codex\2026-10-14\zhe-g\outputs\h_run_v1'
$taskLines=@('set -e','test -z "$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)"','cd /root/autodl-tmp/h_run_v1','mkdir -p transfer')
foreach($taskFile in Get-ChildItem -LiteralPath (Join-Path $taskRoot 'transfer') -File) {
    if($taskFile.Name -eq 'final_copy_verification.json') { continue }
    if($taskFile.Name -notmatch '^[A-Za-z0-9_.-]+$') { throw 'Unexpected audit filename' }
    $taskEncoded=[Convert]::ToBase64String([IO.File]::ReadAllBytes($taskFile.FullName))
    $taskLines+=('printf %s '+"'"+$taskEncoded+"'"+' | base64 -d > transfer/'+$taskFile.Name)
}
$taskLines+=@(
    '{ date -u; nvidia-smi; nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv; } > logs/nvidia_smi_final.txt',
    'alive=0; for p in $(cut -f2 pids.tsv | grep -E "^[0-9]+$" | sort -nu); do if kill -0 "$p" 2>/dev/null; then alive=$((alive+1)); fi; done; printf "UTC %s\nREGISTERED_PIDS_STILL_ALIVE %s\n" "$(date -u +%FT%TZ)" "$alive" > logs/registered_pids_final.txt; test "$alive" -eq 0',
    'find . -type f ! -name SHA256SUMS_ALL.txt ! -path ./logs/server_final_sha256_check.log ! -path ./transfer/final_copy_verification.json -print0 | LC_ALL=C sort -z | xargs -0 sha256sum | sha256sum -c - > logs/server_final_sha256_check.log',
    'find . -type f ! -name SHA256SUMS_ALL.txt ! -path ./transfer/final_copy_verification.json -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS_ALL.txt',
    'printf "__MANIFEST__\n"; cat SHA256SUMS_ALL.txt; printf "__MANIFEST_SHA__\n"; sha256sum SHA256SUMS_ALL.txt | cut -d" " -f1',
    'for f in logs/nvidia_smi_final.txt logs/registered_pids_final.txt logs/server_final_sha256_check.log; do printf "__FILE__ %s\n" "$f"; base64 -w0 "$f"; printf "\n"; done; printf "__END__\n"'
)
$taskStart=[DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ssZ')
$taskInfo=[Diagnostics.ProcessStartInfo]::new()
$taskInfo.FileName=(Get-Command ssh).Source
$taskInfo.UseShellExecute=$false
$taskInfo.CreateNoWindow=$true
$taskInfo.RedirectStandardOutput=$true
$taskInfo.RedirectStandardError=$true
foreach($taskArg in @('-p','48329','-o','BatchMode=yes','-o','ConnectTimeout=20','root@connect.bjb1.seetacloud.com',($taskLines -join "`n"))) { $taskInfo.ArgumentList.Add($taskArg) }
$taskProc=[Diagnostics.Process]::new(); $taskProc.StartInfo=$taskInfo
if(-not $taskProc.Start()) { throw 'SSH did not start' }
$taskPid=$taskProc.Id
$taskRecord=[ordered]@{pid=$taskPid;start_utc=$taskStart;task='final archive sync and SHA256 verification';end_utc=$null;exit_code=$null}
$taskRecord | ConvertTo-Json | Set-Content -LiteralPath 'C:\Users\12254\Documents\Codex\2026-10-14\zhe-g\work\final_sync_pid.json' -Encoding utf8NoBOM
$taskStdout=$taskProc.StandardOutput.ReadToEndAsync(); $taskStderr=$taskProc.StandardError.ReadToEndAsync()
$taskProc.WaitForExit()
$taskOutput=$taskStdout.GetAwaiter().GetResult(); $taskError=$taskStderr.GetAwaiter().GetResult()
$taskRecord.end_utc=[DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ssZ'); $taskRecord.exit_code=$taskProc.ExitCode
$taskRecord | ConvertTo-Json | Set-Content -LiteralPath 'C:\Users\12254\Documents\Codex\2026-10-14\zhe-g\work\final_sync_pid.json' -Encoding utf8NoBOM
if($taskProc.ExitCode -ne 0) { Write-Output $taskError; throw 'Final sync failed' }
$taskOutput=$taskOutput.Replace("`r`n","`n")
$taskMatch=[regex]::Match($taskOutput,'(?s)^__MANIFEST__\n(.*?)__MANIFEST_SHA__\n([0-9a-f]{64})\n')
if(-not $taskMatch.Success) { throw 'Missing final manifest' }
$taskManifest=Join-Path $taskRoot 'SHA256SUMS_ALL.txt'
[IO.File]::WriteAllText($taskManifest,$taskMatch.Groups[1].Value,[Text.UTF8Encoding]::new($false))
if((Get-FileHash -Algorithm SHA256 -LiteralPath $taskManifest).Hash.ToLowerInvariant() -ne $taskMatch.Groups[2].Value) { throw 'Manifest itself differs' }
foreach($taskBlock in [regex]::Matches($taskOutput,'(?m)^__FILE__ ([A-Za-z0-9_/.-]+)\n([A-Za-z0-9+/=]*)\n')) {
    $taskTarget=[IO.Path]::GetFullPath((Join-Path $taskRoot $taskBlock.Groups[1].Value))
    if(-not $taskTarget.StartsWith($taskRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Output path escape' }
    [IO.File]::WriteAllBytes($taskTarget,[Convert]::FromBase64String($taskBlock.Groups[2].Value))
}
Write-Output ('FINAL SYNC PID '+$taskPid+' exit=0; manifest SHA256 '+$taskMatch.Groups[2].Value)
