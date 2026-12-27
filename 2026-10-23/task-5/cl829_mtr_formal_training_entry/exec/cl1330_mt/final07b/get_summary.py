from pathlib import Path
import datetime,subprocess,hashlib,sys
d=Path(__file__).parent
tag=sys.argv[1]
def put(n,b):
 with (d/(tag+'.'+n)).open('xb') as f:f.write(b)
 print(n,hashlib.sha256(b).hexdigest())
import re,json
if not re.fullmatch("receipt07b[0-9]{2}",tag):raise ValueError("receipt")
v=json.loads((d/(tag+'.out')).read_bytes().splitlines()[1])
assert v['state']=='SEALED' and v['release'] is False and v['C_exit']==1 and v['C_end']=='UNKNOWN'
pin=v['receipt'];tag="aggregate07b"
assert re.fullmatch('[a-f0-9]{64}',pin)
program=(d.parent/'training/totals.py').read_bytes()
assert hashlib.sha256(program).hexdigest()=='87736370767a9ae326e076d14b9be82db7ed7a9bc9afeb820062a24bd6d14330'
cmd="set -eu\ndate -Is\n/usr/bin/python3 -IBS - 07B "+pin+" <<'AGG'\n"+program.decode()+"AGG\ndate -Is\n"
put('cmd',cmd.encode())
r=subprocess.run(['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=18','-o','UpdateHostKeys=no','-o','ServerAliveInterval=15','thsxw@10.4.42.139',cmd],capture_output=True,timeout=40)
put('out',r.stdout);put('err',r.stderr);put('status',str((datetime.datetime.now().astimezone().isoformat(),r.returncode)).encode())
print(r.returncode)
