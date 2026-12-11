# Command record for the single approved run of server_registration_probe_v6.sh; not implementation code.
# No private-key path is written here: ssh uses its default identity file.
$ErrorActionPreference = "Stop"
$script = "D:\Codex\Skillformer\aris-handoff\audit\server-probes\20261029\server_registration_probe_v6.sh"
$expected = "954a694315f87f845a53f77af9950751b8a8d25f9d074b4a85efdd4f67e5589f"
if ((Get-FileHash -Algorithm SHA256 $script).Hash.ToLower() -ne $expected) { throw "probe SHA differs; not running" }
$run = "D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\server_registration\PROBE_v6_" + (Get-Date -Format "yyyyMMdd_HHmmss")
New-Item -ItemType Directory $run | Out-Null
$ssh = 'C:\Windows\System32\OpenSSH\ssh.exe -F none -T -x -o BatchMode=yes -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o ConnectTimeout=15 -o ServerAliveInterval=15 -o ServerAliveCountMax=2 -o ForwardAgent=no -o ClearAllForwardings=yes thsxw@10.4.42.243 /usr/bin/nice -n 19 /usr/bin/timeout -k 5 90 /usr/bin/env -u BASH_ENV -u LD_PRELOAD -u LD_LIBRARY_PATH /bin/bash --noprofile --norc -p -s'
$line = '/d /c "' + $ssh + ' < ' + $script + ' > ' + $run + '\stdout.txt 2> ' + $run + '\stderr.txt"'
Set-Content -Encoding utf8 -Path ($run + "\COMMAND.txt") -Value $line
$started = Get-Date
$process = Start-Process -FilePath cmd.exe -ArgumentList $line -PassThru -NoNewWindow
if (-not $process.WaitForExit(150000)) { taskkill /PID $process.Id /T /F | Out-Null; $code = "TIMEOUT_KILLED" } else { $code = $process.ExitCode }
$last = (Get-Content ($run + "\stdout.txt") -Tail 1)
"exit=$code seconds=$([int]((Get-Date) - $started).TotalSeconds) last_line=$last complete=$($code -eq 0 -and $last -eq 'PROBE_COMPLETE')" | Tee-Object -FilePath ($run + "\EXIT.txt")
$run
