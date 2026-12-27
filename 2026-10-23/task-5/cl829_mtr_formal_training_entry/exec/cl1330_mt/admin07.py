from pathlib import Path
import datetime,subprocess,hashlib,sys
d=Path(__file__).parent
tag=sys.argv[1]
def put(n,b):
 with (d/(tag+'.'+n)).open('xb') as f:f.write(b)
 print(n,hashlib.sha256(b).hexdigest())
cmd="""set -eu
date -Is
cd /home/thsxw/MT_CL1330_07
for n in receipt EXIT ../MT139-CL1311-07-a01.CL1330/{START,HOLD,SUPPLEMENT}; do
if test -f "$n" && test ! -L "$n";then sha256sum "$n";case "$n" in receipt|EXIT|*/HOLD) head -c 240 "$n";; esac;fi
done
if tmux has-session -t '=MT_CL1330_07' 2>/dev/null;then tmux list-panes -t '=MT_CL1330_07' -F '#{pane_pid} #{pane_dead}';fi
"""
put('cmd',cmd.encode())
r=subprocess.run(['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=18','-o','UpdateHostKeys=no','-o','ServerAliveInterval=15','thsxw@10.4.42.139',cmd],capture_output=True,timeout=40)
put('out',r.stdout);put('err',r.stderr);put('status',str((datetime.datetime.now().astimezone().isoformat(),r.returncode)).encode())
print(r.stdout.decode())
