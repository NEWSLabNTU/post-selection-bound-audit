$ErrorActionPreference='Stop'
Write-Output "LOCAL_SHELL_PID=$PID"
$taskRoot='C:\Users\12254\Documents\Codex\2026-10-14\qin\outputs\column_list_v2'
$taskPrompt='C:\Users\12254\Downloads\column_list_v2_prompt.txt'
$taskPromptInfo=Get-Item -LiteralPath $taskPrompt
$taskBegin=[ordered]@{prompt_path=$taskPrompt;prompt_sha256=(Get-FileHash -LiteralPath $taskPrompt -Algorithm SHA256).Hash.ToLower();prompt_size=$taskPromptInfo.Length;prompt_mtime_utc=$taskPromptInfo.LastWriteTimeUtc.ToString('o');initial_nvidia_smi=@{reported_remote_time='2026-10-14 16:43:46';gpu='NVIDIA GeForce RTX 4090';driver='595.71.05';cuda_reported='13.2';memory_used_MiB=1;memory_total_MiB=24564;utilization_percent=0;no_running_processes=$true};df_available_bytes=4680257536;free_g=@{total=1007;used=44;free=89;available=949;swap=0};nproc=128;local_output_existed_before=$false;remote_output_existed_before=$false;initial_registered_pids=@{local_failed_shell=9312;local_failed_ssh=37040;local_success_shell=33648;local_success_ssh=27780;remote_shell=62971;nvidia_smi=62972};initial_ssh_failure='DNS resolution under restricted network; authorized escalation succeeded'}
[System.IO.File]::WriteAllText((Join-Path $taskRoot 'begin_environment.json'),($taskBegin | ConvertTo-Json -Depth 10),(New-Object System.Text.UTF8Encoding($false)))
$taskPayload=@{}
Get-ChildItem -LiteralPath $taskRoot -File | Where-Object { $_.Extension -in @('.py','.ps1','.log') -or $_.Name -eq 'begin_environment.json' } | ForEach-Object {
 $taskPayload[$_.Name]=[Convert]::ToBase64String([System.IO.File]::ReadAllBytes($_.FullName))
}
$taskJson=$taskPayload | ConvertTo-Json -Compress -Depth 3
$taskBody=@'
import pathlib,json,base64,hashlib,re
out=pathlib.Path('/root/autodl-tmp/column_list_v2')
payload=json.loads(base64.b64decode('__PAYLOAD__'))
for name,data in payload.items():
 assert re.fullmatch(r'[A-Za-z0-9_.-]+',name)
 p=out/name;raw=base64.b64decode(data)
 if p.exists():assert p.read_bytes()==raw,'existing own output differs '+name
 else:p.write_bytes(raw)
print('SYNCED_CODE_LOGS',len(payload))
'@
$taskBody=$taskBody.Replace('__PAYLOAD__',[Convert]::ToBase64String([System.Text.Encoding]::UTF8.GetBytes($taskJson)))
[System.IO.File]::WriteAllText((Join-Path $taskRoot '16_sync.py'),$taskBody,(New-Object System.Text.UTF8Encoding($false)))
Write-Output "PREPARED_SYNC_FILES=$($taskPayload.Count)"
