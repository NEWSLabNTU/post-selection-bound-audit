param([string]$ScriptPath='C:\Users\12254\Documents\Codex\2026-10-14\qin\outputs\column_list_v2\17_package.py')
$ErrorActionPreference='Stop'
Write-Output "LOCAL_SHELL_PID=$PID"
$taskRoot='C:\Users\12254\Documents\Codex\2026-10-14\qin\outputs\column_list_v2'
$taskBytes=[System.IO.File]::ReadAllBytes($ScriptPath)
$taskCodeB64=[Convert]::ToBase64String($taskBytes)
$taskReceiverBytes=[System.IO.File]::ReadAllBytes((Join-Path $taskRoot 'receive_artifacts.ps1'))
$taskReceiverB64=[Convert]::ToBase64String($taskReceiverBytes)
$taskSyncBytes=[System.IO.File]::ReadAllBytes((Join-Path $taskRoot '16_sync.py'))
$taskSyncB64=[Convert]::ToBase64String($taskSyncBytes)
$taskPrep="import pathlib,base64`nout=pathlib.Path('/root/autodl-tmp/column_list_v2')`ncode=base64.b64decode('$taskCodeB64')`n(out/'17_package.py').write_bytes(code)`n(out/'receive_artifacts.ps1').write_bytes(base64.b64decode('$taskReceiverB64'))`n(out/'16_sync.py').write_bytes(base64.b64decode('$taskSyncB64'))`nexec(compile(code,str(out/'17_package.py'),'exec'))`n"
$taskInfo=New-Object System.Diagnostics.ProcessStartInfo
$taskInfo.FileName='ssh.exe'
$taskInfo.Arguments='-p 48329 -o BatchMode=yes -o ConnectTimeout=20 root@connect.bjb1.seetacloud.com "echo REMOTE_SHELL_PID=$$; exec 3<&0; env PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 19 /root/miniconda3/bin/python -u - <&3 & task_pid=$!; echo REMOTE_PYTHON_PID=$task_pid; wait $task_pid"'
$taskInfo.UseShellExecute=$false
$taskInfo.RedirectStandardInput=$true
$taskInfo.RedirectStandardOutput=$true
$taskInfo.RedirectStandardError=$true
$taskInfo.StandardInputEncoding=New-Object System.Text.UTF8Encoding($false)
$taskInfo.StandardOutputEncoding=New-Object System.Text.UTF8Encoding($false)
$taskInfo.StandardErrorEncoding=New-Object System.Text.UTF8Encoding($false)
$taskProc=New-Object System.Diagnostics.Process
$taskProc.StartInfo=$taskInfo
[void]$taskProc.Start()
$taskPid=$taskProc.Id
Write-Output "LOCAL_SSH_PID=$taskPid"
$taskStdout=$taskProc.StandardOutput.ReadToEndAsync()
$taskStderr=$taskProc.StandardError.ReadToEndAsync()
$taskProc.StandardInput.Write($taskPrep)
$taskProc.StandardInput.Close()
$taskProc.WaitForExit()
if ($taskProc.ExitCode -ne 0) { Write-Output $taskStdout.Result; Write-Output $taskStderr.Result; throw 'Export failed' }
$taskLines=$taskStdout.Result -split "`n"
$taskArtifactLine=$taskLines | Where-Object { $_.StartsWith('ARTIFACT_JSON ') }
if (@($taskArtifactLine).Count -ne 1) { throw 'Invalid artifact response' }
$taskArtifact=$taskArtifactLine.Substring(14) | ConvertFrom-Json -Depth 20
$taskArchive=[Convert]::FromBase64String($taskArtifact.archive_base64)
$taskHasher=[System.Security.Cryptography.SHA256]::Create()
$taskArchiveHash=[Convert]::ToHexString($taskHasher.ComputeHash($taskArchive)).ToLower()
if ($taskArchiveHash -ne $taskArtifact.archive_sha256) { throw 'Archive SHA256 mismatch' }
$taskZipPath=Join-Path $taskRoot 'column_list_v2_delivery.zip'
[System.IO.File]::WriteAllBytes($taskZipPath,$taskArchive)
Add-Type -AssemblyName System.IO.Compression
$taskStream=New-Object System.IO.MemoryStream(,$taskArchive)
$taskZip=New-Object System.IO.Compression.ZipArchive($taskStream,[System.IO.Compression.ZipArchiveMode]::Read)
foreach ($taskEntry in $taskZip.Entries) {
 $taskDest=[System.IO.Path]::GetFullPath((Join-Path $taskRoot $taskEntry.FullName))
 if (-not $taskDest.StartsWith($taskRoot+'\',[System.StringComparison]::OrdinalIgnoreCase)) { throw 'Unsafe artifact path' }
 [void][System.IO.Directory]::CreateDirectory([System.IO.Path]::GetDirectoryName($taskDest))
 $taskEntryStream=$taskEntry.Open()
 $taskMemory=New-Object System.IO.MemoryStream
 $taskEntryStream.CopyTo($taskMemory)
 $taskEntryStream.Dispose()
 $taskData=$taskMemory.ToArray()
 if (Test-Path -LiteralPath $taskDest) {
  $taskOld=[System.IO.File]::ReadAllBytes($taskDest)
  if ([Convert]::ToHexString($taskHasher.ComputeHash($taskOld)) -ne [Convert]::ToHexString($taskHasher.ComputeHash($taskData))) { throw ('Local output differs: '+$taskEntry.FullName) }
 } else { [System.IO.File]::WriteAllBytes($taskDest,$taskData) }
}
$taskZip.Dispose()
$taskManifest=Get-Content -LiteralPath (Join-Path $taskRoot 'delivery_manifest.json') -Raw | ConvertFrom-Json -Depth 20
$taskBad=@()
foreach ($taskFile in $taskManifest.files) {
 $taskActual=(Get-FileHash -LiteralPath (Join-Path $taskRoot $taskFile.path) -Algorithm SHA256).Hash.ToLower()
 if ($taskActual -ne $taskFile.sha256) { $taskBad += $taskFile.path }
}
if ($taskBad.Count) { throw ('Delivered SHA256 mismatch: '+($taskBad -join ', ')) }
$taskSummary=[ordered]@{all_copied_files_sha256_match=$true;verified_files=$taskManifest.files.Count;archive_sha256=$taskArchiveHash;archive_bytes=$taskArchive.Length;remote_generated_bytes=$taskArtifact.remote_total_bytes;remote_registry=$taskArtifact.registry;local_ssh_pid=$taskPid;local_ssh_exit_code=$taskProc.ExitCode;remote_registration_lines=@($taskLines | Where-Object { $_ -notlike 'ARTIFACT_JSON *' -and $_.Trim() });stderr=$taskStderr.Result}
[System.IO.File]::WriteAllText((Join-Path $taskRoot 'delivery_verification.json'),($taskSummary | ConvertTo-Json -Depth 20),(New-Object System.Text.UTF8Encoding($false)))
$taskSummary | ConvertTo-Json -Depth 20
