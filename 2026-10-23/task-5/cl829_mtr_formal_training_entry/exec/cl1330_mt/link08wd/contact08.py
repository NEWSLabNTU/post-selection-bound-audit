"""Transport only. Never invoke production/terminal from the PC."""
from pathlib import Path
import sys,re,hashlib,datetime,subprocess,json
w=Path(__file__).resolve().parent
delta='4fd50078b50369b5ba4d5b82012defab04f55a017a49308291d3fa067a05b42c'
base='/home/thsxw/MT139-CL1311-07-a01.CL1330_08'
def sha(b):return hashlib.sha256(b).hexdigest()
def get(p,pin):
 b=p.read_bytes()
 if sha(b)!=pin:raise ValueError(p.name)
 return b
def save(tag,ext,b):
 with (w/(tag+'.'+ext)).open('xb') as f:f.write(b)
 print(ext,sha(b))
def now():return datetime.datetime.now().astimezone().isoformat()
def deliver(tag,cmd,b=b''):
 save(tag,'cmd',cmd.encode())
 save(tag,'input.sha256',sha(b).encode())
 start=now()
 r=subprocess.run(['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=18','-o','UpdateHostKeys=no','-o','ServerAliveInterval=15','thsxw@10.4.42.139',cmd],input=b,capture_output=True,timeout=55)
 save(tag,'out',r.stdout);save(tag,'err',r.stderr)
 save(tag,'status',json.dumps([start,now(),r.returncode]).encode())
 print('rc',r.returncode,'stderr_bytes',len(r.stderr))
 if r.returncode or r.stderr:raise SystemExit(1)
 print(r.stdout.decode())
 return r.stdout
check=f"""set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
cd {base}
test "$(pwd -P)" = {base}
date -Is
"""
def resources():
 return """nvidia-smi -i 0 --query-gpu=index,uuid,driver_version,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader,nounits | awk 'END{print "apps", NR}'
df -B1 --output=source,avail,iavail,target /var/tmp /home/thsxw /mnt/wd/thsxw
awk '/^MemAvailable:/{print}' /proc/meminfo
cut -d' ' -f1-3 /proc/loadavg
nproc
date -Is
"""
def main(action,*args):
 if action=='handoff':
  sh,payload=args
  deliver('handed',get(w/'handoff.sh',sh).decode(),get(w/'handoff.tar',payload))
 elif action=='challenge':
  pin,=args
  transfer=get(w/'transfer.json',pin)
  out=deliver('challenge',check+f"""test ! -e parent.exit
test ! -s parent.errors
test ! -e journal/HOLD
test ! -e reserved/HOLD
test ! -e reserved/issue08.once
test "$(sha256sum reserved/transfer|cut -c1-64)" = {pin}
cat reserved/challenge
sha256sum reserved/challenge journal/event journal/review07.json reserved/transfer
"""+resources())
  b=out.splitlines(keepends=True)[1];z=json.loads(b)
  assert out.splitlines()[2].split()[0].decode()==sha(b)
  assert z['delta']==delta and z['closed']==json.loads(transfer)['supplement']
  assert z['event']==out.splitlines()[3].split()[0].decode() and z['review']==out.splitlines()[4].split()[0].decode()
  save('challenge','json',b)
 elif action=='receive':
  msg,*pairs=args
  get(w/'challenge.json',msg)
  assert len(pairs)==8
  docs=[get(Path(p),h) for p,h in zip(pairs[::2],pairs[1::2])]
  for b in docs:assert (json.dumps(json.loads(b),sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()==b
  deliver('received',check+f"""test ! -e parent.exit
test ! -s parent.errors
test "$(sha256sum reserved/challenge|cut -c1-64)" = {msg}
/usr/bin/python3 -IB auto139/entry.py {delta} receive {' '.join(pairs[1::2])}
""",b''.join(docs))
 else:raise ValueError('action')
if __name__=='__main__':main(*sys.argv[1:])
