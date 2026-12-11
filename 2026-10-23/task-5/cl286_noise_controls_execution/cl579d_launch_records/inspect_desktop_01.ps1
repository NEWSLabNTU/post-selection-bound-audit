$ErrorActionPreference = 'Stop'
Get-CimInstance Win32_Process | Where-Object { $_.Name -match '^(python|pythonw|ssh)\.exe$' -and ($_.CommandLine -like '*cl579*' -or $_.CommandLine -like '*p14_native_driver*' -or $_.CommandLine -like '*10.4.42.241*') } | Select-Object ProcessId,ParentProcessId,Name,CreationDate,CommandLine | ConvertTo-Json -Depth 4
