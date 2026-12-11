# CL471 supplement 06: read-only list of this PC's loop processes (no arguments beyond the script names are printed).
Write-Output ("NOW " + (Get-Date -Format "yyyy-MM-ddTHH:mm:sszzz"))
$all = Get-CimInstance Win32_Process -Filter "Name='bash.exe'"
$pipe = @($all | Where-Object { $_.CommandLine -match 'bash(\.exe)?"?\s+pipeline_local\.sh' })
$watch = @($all | Where-Object { $_.CommandLine -match 'bash(\.exe)?"?\s+\S*watch_launch\S*\.sh' })
Write-Output ("pipeline_local processes " + $pipe.Count + " [" + (($pipe | ForEach-Object { $_.ProcessId }) -join ",") + "]")
Write-Output ("watch_launch processes " + $watch.Count)
