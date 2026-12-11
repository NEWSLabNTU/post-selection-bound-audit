$ErrorActionPreference='Stop'
$selected = @(Get-CimInstance Win32_Process -Filter "Name='python.exe' OR Name='priority_ssh.exe'" | Where-Object { $_.CommandLine -like '*D:\Codex\r242*' -or $_.CommandLine -like '*rev07_attach01*' } | Select-Object ProcessId,ParentProcessId,CreationDate,ExecutablePath,CommandLine)
[ordered]@{at=(Get-Date -Format o);count=$selected.Count;processes=$selected} | ConvertTo-Json -Depth 4
if ($selected.Count -ne 0) { throw 'Existing rehearsal controller or adapter found; do not duplicate' }
