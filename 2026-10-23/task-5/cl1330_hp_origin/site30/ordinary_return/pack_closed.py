"""PC packer only. No SSH. Without parameters verify the new template without a packet."""
import ast,hashlib,json,re,sys
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[2]
def need(p):
    if not p:raise SystemExit('HOLD before packaging')
H=lambda x:hashlib.sha256(x).hexdigest()
def pinned(p,h):
    raw=p.read_bytes()
    need(H(raw)==h)
    return raw
driver=pinned(D/'closed30.py','c56effba9cf290f083d5b6cd95075512e2e441059339f0fcb2c406ba13c584fc')
tree=ast.parse(driver.decode(),feature_version=(3,10))
extra=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and n.targets[0].id=='EXTRA')
src={n:pinned(D.parent/(n+'.py'),h).hex() for n,h in extra.items()}
log=pinned(T/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
checks=[ast.literal_eval(n.value.args[0]) for n in ast.parse(log).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('DENY','RM')]
need(len(checks)==2)
template="""set -eu
umask 077
export PATH=/usr/bin:/bin LC_ALL=C
/usr/bin/python3 -IBS - <<'PY'
import sys
try:
    source=bytes.fromhex('%s').decode()
    exec(compile(source,'closed30.py','exec'))
    host(source,bytes.fromhex('__PACKET__'),'__PIN__',%r)
except BaseException:
    sys.exit('HOLD ordinary return')
PY
"""%(driver.hex(),src)
def verify(s):
    need('\r' not in s and not any(re.search(p,s) for p in checks))
    ast.parse(s.split("<<'PY'\n")[1].split('\nPY\n')[0],feature_version=(3,10))
    return s.encode('ascii')
print('template',H(verify(template)))
if len(sys.argv)==1:sys.exit(0)
need(len(sys.argv)==3)
packet=Path(sys.argv[1]).read_bytes()
pin=sys.argv[2]
need(H(packet)==pin and 0<len(packet)<=65536)
data=json.loads(packet)
need(set(data)=={'binding','x','summary','closure'} and data['binding']['pid']==3296663)
need(packet==json.dumps(data,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':')).encode())
s=verify(template.replace('__PACKET__',packet.hex()).replace('__PIN__',pin))
with (D/'ordinary_return.sh').open('xb') as f:need(f.write(s)==len(s))
print('packet',pin,'command',H(s))
