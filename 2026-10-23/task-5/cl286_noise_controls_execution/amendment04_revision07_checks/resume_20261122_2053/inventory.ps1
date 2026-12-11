$ErrorActionPreference='Stop'
$items=@(Get-CimInstance Win32_Process -Filter "Name='python.exe' OR Name='priority_ssh.exe'" | Where-Object {$_.CommandLine -like '*D:\Codex\r242*' -or $_.CommandLine -like '*rev07_attach01*'} | Select-Object ProcessId,ParentProcessId,CreationDate,ExecutablePath,CommandLine)
[ordered]@{at=(Get-Date -Format o);count=$items.Count;processes=$items} | ConvertTo-Json -Depth 4
if ($items.Count -ne 0) { throw 'Existing rehearsal controller/adapter found; no duplicate allowed' }
