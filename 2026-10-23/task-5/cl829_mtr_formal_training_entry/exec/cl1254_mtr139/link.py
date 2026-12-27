"""PC. Authenticated SSH, stdin only, stdout retained. Never removes or overwrites a file."""
import subprocess,sys,hashlib,datetime,json
from pathlib import Path as P
D=P(__file__).resolve().parent
op,host,name=sys.argv[1:]
assert host=='139' and name.isalnum() and op.isalnum()
def stamp():return datetime.datetime.now().astimezone().isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
src=(D/(op+'.sh')).read_bytes()
p=D/(name+'_'+host)
with p.with_suffix('.out').open('xb') as of, p.with_suffix('.err').open('xb') as ef:
    start=stamp()
    r=subprocess.run(['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=18','-o','UpdateHostKeys=no','-o','ServerAliveInterval=15','thsxw@10.4.42.'+host,'bash --noprofile --norc -s'],input=src,stdout=of,stderr=ef,timeout=400)
end=stamp()
res=dict(operation=op,host=host,start=start,end=end,rc=r.returncode,request=sha(src),stdout=sha(p.with_suffix('.out').read_bytes()),stderr=sha(p.with_suffix('.err').read_bytes()))
with p.with_suffix('.json').open('x') as f:json.dump(res,f,sort_keys=True)
print(res)
sys.exit(r.returncode)
