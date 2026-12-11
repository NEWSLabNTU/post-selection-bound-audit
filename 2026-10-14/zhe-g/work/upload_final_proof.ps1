$ErrorActionPreference='Stop'
$taskPath='C:\Users\12254\Documents\Codex\2026-10-14\zhe-g\outputs\h_run_v1\transfer\final_copy_verification.json'
$taskBytes=[IO.File]::ReadAllBytes($taskPath)
$taskEncoded=[Convert]::ToBase64String($taskBytes)
$taskExpected=(Get-FileHash -Algorithm SHA256 -LiteralPath $taskPath).Hash.ToLowerInvariant()
$taskRemote='set -e; test -z "$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)"; cd /root/autodl-tmp/h_run_v1; printf %s '+"'"+$taskEncoded+"'"+' | base64 -d > transfer/final_copy_verification.json; sha256sum transfer/final_copy_verification.json'
$taskInfo=[Diagnostics.ProcessStartInfo]::new(); $taskInfo.FileName=(Get-Command ssh).Source
$taskInfo.UseShellExecute=$false; $taskInfo.CreateNoWindow=$true; $taskInfo.RedirectStandardOutput=$true; $taskInfo.RedirectStandardError=$true
foreach($taskArg in @('-p','48329','-o','BatchMode=yes','-o','ConnectTimeout=20','root@connect.bjb1.seetacloud.com',$taskRemote)) { $taskInfo.ArgumentList.Add($taskArg) }
$taskProc=[Diagnostics.Process]::new(); $taskProc.StartInfo=$taskInfo
if(-not $taskProc.Start()) { throw 'Proof sync failed to start' }
$taskRecord=[ordered]@{pid=$taskProc.Id;start_utc=[DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ssZ');task='sync final audit record';end_utc=$null;exit_code=$null}
$taskRecord | ConvertTo-Json | Set-Content -LiteralPath 'C:\Users\12254\Documents\Codex\2026-10-14\zhe-g\work\proof_upload_pid.json' -Encoding utf8NoBOM
$taskOut=$taskProc.StandardOutput.ReadToEndAsync(); $taskErr=$taskProc.StandardError.ReadToEndAsync(); $taskProc.WaitForExit()
$taskOutput=$taskOut.GetAwaiter().GetResult(); $taskError=$taskErr.GetAwaiter().GetResult()
$taskRecord.end_utc=[DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ssZ'); $taskRecord.exit_code=$taskProc.ExitCode
$taskRecord | ConvertTo-Json | Set-Content -LiteralPath 'C:\Users\12254\Documents\Codex\2026-10-14\zhe-g\work\proof_upload_pid.json' -Encoding utf8NoBOM
if($taskProc.ExitCode -ne 0) { Write-Output $taskError; throw 'Final proof upload failed' }
if(-not $taskOutput.StartsWith($taskExpected+'  ')) { throw 'Final proof SHA256 mismatch' }
Write-Output ('FINAL AUDIT RECORD SYNCED; PID '+$taskProc.Id+' exit=0; SHA256 '+$taskExpected)
