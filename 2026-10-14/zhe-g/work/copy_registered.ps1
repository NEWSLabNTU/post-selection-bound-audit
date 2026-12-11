param([Parameter(Mandatory=$true)][string[]]$CopyArgs,[Parameter(Mandatory=$true)][string]$Tag)
$ErrorActionPreference='Stop'
$taskRoot='C:\Users\12254\Documents\Codex\2026-10-14\zhe-g\outputs\h_run_v1'
$taskLogRoot=Join-Path $taskRoot 'transfer'
New-Item -ItemType Directory -Path $taskLogRoot -Force | Out-Null
$taskScp=(Get-Command scp).Source
$taskProc=Start-Process -FilePath $taskScp -ArgumentList $CopyArgs -WindowStyle Hidden -PassThru -RedirectStandardOutput (Join-Path $taskLogRoot ($Tag+'.out')) -RedirectStandardError (Join-Path $taskLogRoot ($Tag+'.err'))
$taskPid=$taskProc.Id
$taskUtc=[DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ssZ')
Add-Content -LiteralPath (Join-Path $taskLogRoot 'local_pids.tsv') -Value ($taskUtc+"`t"+$taskPid+"`tstart`t"+$Tag) -Encoding utf8NoBOM
$taskProc.WaitForExit()
$taskProc.Refresh()
$taskRc=$taskProc.ExitCode
Add-Content -LiteralPath (Join-Path $taskLogRoot 'local_pids.tsv') -Value ([DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ssZ')+"`t"+$taskPid+"`texit="+$taskRc+"`t"+$Tag) -Encoding utf8NoBOM
Write-Output ("COPY "+$Tag+" PID "+$taskPid+" exit="+$taskRc)
if($taskRc -ne 0) { Get-Content -LiteralPath (Join-Path $taskLogRoot ($Tag+'.err')); throw 'Copy failed' }
