param([string]$Script, [string]$Tag)
# Logged key-only BatchMode SSH to thsxw@10.2.15.142 (CL463). Host key pinned in a task-local known_hosts (accept-new on first contact).
$d = Split-Path -Parent $MyInvocation.MyCommand.Path
$kh = Join-Path $d "known_hosts_142"
$o = Join-Path $d ("ssh142_" + $Tag)
New-Item -ItemType Directory -Force $o | Out-Null
$txt = Get-Content -Raw $Script
if ($txt -match '\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|rm|mkdir|touch|pip install|conda (create|install)|mamba (create|install))\b') { "[ssh142] REFUSED: denied word"; exit 2 }
(Get-FileHash -Algorithm SHA256 $Script).Hash.ToLower() | Set-Content "$o\request.sha256"
Copy-Item $Script "$o\request.txt"
Get-Date -Format o | Set-Content "$o\start.txt"
cmd /c "ssh -o BatchMode=yes -o PasswordAuthentication=no -o KbdInteractiveAuthentication=no -o StrictHostKeyChecking=accept-new -o UserKnownHostsFile=`"$kh`" -o ConnectTimeout=15 -o ServerAliveInterval=15 thsxw@10.2.15.142 `"bash --noprofile --norc -s`" < `"$Script`" > `"$o\stdout.txt`" 2> `"$o\stderr.txt`""
$LASTEXITCODE | Set-Content "$o\rc.txt"
Get-Date -Format o | Set-Content "$o\end.txt"
Get-Content "$o\stdout.txt"
"--- stderr (tail)"; Get-Content "$o\stderr.txt" -Tail 40
"[ssh142] tag=$Tag rc=" + (Get-Content "$o\rc.txt")
