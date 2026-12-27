from pathlib import Path
import datetime,subprocess,hashlib,sys
d=Path(__file__).parent
tag=sys.argv[1]
def put(n,b):
 with (d/(tag+'.'+n)).open('xb') as f:f.write(b)
 print(n,hashlib.sha256(b).hexdigest())
cmd="""set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
date -Is
a=MT_CL1330_07
r=MT139-CL1311-07-a01.CL1330
for f in "$a/receipt" "$a/errors" "$a/EXIT" "$a/authority.json" "$a/exception30" "$a/exception30/FILES.tsv" "$r/START" "$r/HOLD" "$r/SUPPLEMENT";do
if test -L "$f";then echo "$f link";exit 3;fi
if test -e "$f";then stat -c '%n %F %a %s %y' "$f";else echo "$f absent";fi
done
if test -f "$r/START";then sha256sum "$r/START";fi
if test -f "$r/HOLD";then sha256sum "$r/HOLD";head -c 100 "$r/HOLD";fi
date -Is
"""
put('cmd',cmd.encode())
r=subprocess.run(['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=18','-o','UpdateHostKeys=no','-o','ServerAliveInterval=15','thsxw@10.4.42.139',cmd],capture_output=True,timeout=40)
put('out',r.stdout);put('err',r.stderr);put('status',str((datetime.datetime.now().astimezone().isoformat(),r.returncode)).encode())
print(r.stdout.decode())
