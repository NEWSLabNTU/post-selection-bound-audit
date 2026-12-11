param([string]$Script, [string]$Tag)
# Logged BatchMode SSH to 10.4.42.139 (not covered by ssh_log.py): request SHA, stdout, stderr, rc, start/end kept locally.
$d = Split-Path -Parent $MyInvocation.MyCommand.Path
$o = Join-Path $d ("ssh139_" + $Tag)
New-Item -ItemType Directory -Force $o | Out-Null
(Get-FileHash -Algorithm SHA256 $Script).Hash.ToLower() | Set-Content "$o\request.sha256"
Copy-Item $Script "$o\request.txt"
Get-Date -Format o | Set-Content "$o\start.txt"
cmd /c "ssh -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o ServerAliveInterval=15 thsxw@10.4.42.139 `"bash --noprofile --norc -s`" < `"$Script`" > `"$o\stdout.txt`" 2> `"$o\stderr.txt`""
$LASTEXITCODE | Set-Content "$o\rc.txt"
Get-Date -Format o | Set-Content "$o\end.txt"
Get-Content "$o\stdout.txt"
Get-Content "$o\stderr.txt" -Tail 30
"[ssh139] tag=$Tag rc=" + (Get-Content "$o\rc.txt")
