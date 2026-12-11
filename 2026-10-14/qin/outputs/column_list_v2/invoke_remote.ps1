param([Parameter(Mandatory=$true)][string]$ScriptPath, [Parameter(Mandatory=$true)][string]$LogPath, [string]$Interpreter='/root/miniconda3/bin/python')
$ErrorActionPreference = 'Stop'
Write-Output "LOCAL_SHELL_PID=$PID"
$taskInfo = New-Object System.Diagnostics.ProcessStartInfo
$taskInfo.FileName = 'ssh.exe'
$taskInfo.Arguments = '-p 48329 -o BatchMode=yes -o ConnectTimeout=20 root@connect.bjb1.seetacloud.com "echo REMOTE_SHELL_PID=$$; if [ ! -x /root/miniconda3/bin/python ]; then echo STOP_PYTHON_NOT_FOUND; exit 3; fi; exec 3<&0; env PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 19 /root/miniconda3/bin/python -u - <&3 & task_pid=$!; echo REMOTE_PYTHON_PID=$task_pid; wait $task_pid"'
if ($Interpreter -notmatch '^/root/(miniconda3|autodl-tmp/envs/(confirmation|skillformer))/bin/python$') { throw 'Invalid interpreter' }
$taskInfo.Arguments = $taskInfo.Arguments.Replace('/root/miniconda3/bin/python',$Interpreter)
$taskInfo.UseShellExecute = $false
$taskInfo.RedirectStandardInput = $true
$taskInfo.RedirectStandardOutput = $true
$taskInfo.RedirectStandardError = $true
$taskInfo.StandardInputEncoding = New-Object System.Text.UTF8Encoding($false)
$taskInfo.StandardOutputEncoding = New-Object System.Text.UTF8Encoding($false)
$taskInfo.StandardErrorEncoding = New-Object System.Text.UTF8Encoding($false)
$taskProc = New-Object System.Diagnostics.Process
$taskProc.StartInfo = $taskInfo
[void]$taskProc.Start()
$taskPid = $taskProc.Id
Write-Output "LOCAL_SSH_PID=$taskPid"
$taskOut = $taskProc.StandardOutput.ReadToEndAsync()
$taskErr = $taskProc.StandardError.ReadToEndAsync()
$taskProc.StandardInput.Write([System.IO.File]::ReadAllText($ScriptPath))
$taskProc.StandardInput.Close()
$taskProc.WaitForExit()
$taskText = "LOCAL_SHELL_PID=$PID`nLOCAL_SSH_PID=$taskPid`n" + $taskOut.Result + "`nSTDERR:`n" + $taskErr.Result + "`nSSH_EXIT_CODE=$($taskProc.ExitCode)`n"
[System.IO.File]::WriteAllText($LogPath, $taskText, (New-Object System.Text.UTF8Encoding($false)))
Write-Output $taskText
if ($taskProc.ExitCode -ne 0) { throw "Remote command failed: $($taskProc.ExitCode)" }
