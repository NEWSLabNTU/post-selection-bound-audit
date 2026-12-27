from pathlib import Path
import datetime,subprocess,hashlib,sys
d=Path(__file__).parent
tag=sys.argv[1]
def put(n,b):
 with (d/(tag+'.'+n)).open('xb') as f:f.write(b)
 print(n,hashlib.sha256(b).hexdigest())
import re
if not re.fullmatch('receipt07b[0-9]{2}',tag):raise ValueError('tag')
pin=hashlib.sha256((d/'issue07b.authority').read_bytes()).hexdigest()
cmd=f"""set -eu
date -Is
test "$(id -un)" = thsxw
cd /home/thsxw/MT_CL1330_07B
test "$(pwd -P)" = /home/thsxw/MT_CL1330_07B
sha256sum --quiet -c - <<'PIN'
65d9dd1a992ab77f4be6a2439e7736a3cd86ee1f6a1bf029c52ae6a953160807  exception30/receive07b.py
{pin}  authority.json
PIN
/usr/bin/python3 -IBS exception30/receive07b.py {pin}
"""
put('cmd',cmd.encode())
r=subprocess.run(['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=18','-o','UpdateHostKeys=no','-o','ServerAliveInterval=15','thsxw@10.4.42.139',cmd],capture_output=True,timeout=40)
put('out',r.stdout);put('err',r.stderr);put('status',str((datetime.datetime.now().astimezone().isoformat(),r.returncode)).encode())
print(r.stdout.decode())
