"""PC. Authenticated SSH, stdin only, stdout retained. Never removes or overwrites a file."""
import subprocess,sys,hashlib,datetime,json
from pathlib import Path as P
D=P(__file__).resolve().parent
op,host,name=sys.argv[1:]
assert host in ('139','241') and name.isalnum() and op in ('site','check','stage','read','status')
def stamp():return datetime.datetime.now().astimezone().isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
if op=='site':
    conf=[json.loads((D/('roots'+s+'.json')).read_bytes()) for s in (['06'] if host=='241' else ['07','08'])]
    src=("set -eu\ndate -Is\nOPENBLAS_NUM_THREADS=1 /usr/bin/python3 -IB - <<'PY'\n"+(D/'site44.py').read_text('utf-8')+'\ninspect('+repr(conf)+")\nPY\ndate -Is\n").encode()
else:src=(D/(op+'_'+host+'.sh')).read_bytes()
p=D/(name+'_'+host)
with p.with_suffix('.out').open('xb') as of, p.with_suffix('.err').open('xb') as ef:
    start=stamp()
    r=subprocess.run(['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=18','-o','UpdateHostKeys=no','-o','ServerAliveInterval=15','thsxw@10.4.42.'+host,'bash --noprofile --norc -s'],input=src,stdout=of,stderr=ef,timeout=400)
end=stamp()
res=dict(operation=op,host=host,start=start,end=end,rc=r.returncode,request=sha(src),stdout=sha(p.with_suffix('.out').read_bytes()),stderr=sha(p.with_suffix('.err').read_bytes()))
with p.with_suffix('.json').open('x') as f:json.dump(res,f,sort_keys=True)
print(res)
sys.exit(r.returncode)
