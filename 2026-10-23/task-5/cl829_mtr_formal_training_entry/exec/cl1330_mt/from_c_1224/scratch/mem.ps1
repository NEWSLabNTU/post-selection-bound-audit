$o=Get-CimInstance Win32_OperatingSystem
"free RAM GB {0:n1} of {1:n1}; free commit GB {2:n1} of {3:n1}" -f ($o.FreePhysicalMemory/1MB),($o.TotalVisibleMemorySize/1MB),($o.FreeVirtualMemory/1MB),($o.TotalVirtualMemorySize/1MB)
Get-Process | Sort-Object PrivateMemorySize64 -Descending | Select-Object -First 8 Name,Id,@{n='GB';e={[math]::Round($_.PrivateMemorySize64/1GB,1)}} | Format-Table -AutoSize
