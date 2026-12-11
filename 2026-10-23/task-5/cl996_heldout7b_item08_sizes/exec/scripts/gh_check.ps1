# CL996 section 2: is the GitHub CLI installed on this PC? Reads PATH lookups and two usual install paths only;
# runs no gh command, reads no credential store. Usage: powershell -NoProfile -File gh_check.ps1 > records\gh_check_01.txt
"clock: " + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')
$c = Get-Command gh -ErrorAction SilentlyContinue
if ($c) { "gh in PATH: " + $c.Source } else { "gh in PATH: not found" }
foreach ($p in @('C:\Program Files\GitHub CLI\gh.exe', "$env:LOCALAPPDATA\Programs\GitHub CLI\gh.exe")) { "exists " + $p + ": " + (Test-Path $p) }
