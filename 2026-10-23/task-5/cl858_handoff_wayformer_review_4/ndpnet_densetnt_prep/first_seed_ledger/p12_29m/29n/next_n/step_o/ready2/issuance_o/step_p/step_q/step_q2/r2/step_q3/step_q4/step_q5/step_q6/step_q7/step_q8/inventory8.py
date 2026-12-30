from pathlib import Path
from hashlib import sha256
import json,types
D=Path(__file__).resolve().parent
T=D.parents[18]
def h(b):return sha256(b).hexdigest()
def need(b):
    if not b:raise ValueError('pin')
def read(p,pin):
    raw=p.read_bytes()
    need(h(raw)==pin and p.is_absolute() and p.resolve(strict=True)==p)
    return raw
def ref(doc,k):
    line,=[r for r in doc.decode('utf-8-sig').splitlines() if r.startswith('C%d | sha | T5'%k)]
    _,_,name,pin=line.split(' | ')
    return [name[3:],pin]
def raw(pair):return read(T/pair[0],pair[1])
doc=read(T/'cl_mainline_coord_resume_20261226/takeover/ND_CUSTODY_JOIN_29Q8.md','3d1b6a56b245371c0f6c8dec236070952357d4544e5208a12b2360a87d87d46a')
a=raw(ref(doc,7909))
book=raw(ref(doc,7923))
ir=raw(ref(doc,7890))
n=raw(ref(a,7888))
m=raw(ref(doc,7788))
ordinary=json.loads(read(D.parents[1]/'ordinary.json','558a42f7984214e4d71ef31b6a00824cd9114f96b9a8d81cbb67c5d569a04c74'))
need(ordinary['issue']==ref(ir,7752))
ordinary['issue']=ref(book,7914)
local={k:ref(ir,i) for k,i in dict(K=1575,J=6714,S=7619,W=7620,Z=5114,A=7308,keeper=7307,bridge=6283).items()}
local.update(L=ref(doc,7946),B=ref(doc,7947),public=ref(book,7919),parent=ref(a,7896),writer=ref(a,7893),
             export=ref(a,7895),legacy=ref(n,929),landing=ref(n,932),ordinary=ref(ir,5237))
Z=types.ModuleType('deploy')
exec(compile(raw(local['Z']),'deploy_q2.py','exec'),vars(Z))
for key in ['client_q.py','parent_q.py']:
    rel,pin=Z.BUNDLE[key]
    local[key]=[str(Path(rel)),pin]
for k,v in {**ordinary,**local}.items():
    print(k,'verified',len(raw(v)),flush=True)
need((T/local['S'][0]).with_name('worker_q3.py')==T/local['W'][0])
need(b'/home/thsxw/womd_recv_v1/ndpnet/' in raw(local['landing']).splitlines()[10])
need(ordinary['issuer']==ref(ir,7405) and ordinary['M']==ref(ir,7406))
need(ordinary['U']==ref(ir,7310) and ordinary['P']==ref(ir,1606))
need(ordinary['loader']==ref(ir,710) and ordinary['table']==ref(ir,5110))
need(ordinary['port']==ref(ir,7786))
need(ordinary['side']==ref(ir,8005) and ordinary['owner']==ref(ir,7717))
need(ordinary['bill']==ref(ir,1211))
for filename,value in [('ordinary8.json',ordinary),('local8.json',local)]:
    payload=json.dumps(value,sort_keys=True,indent=1).encode()
    with (D/filename).open('xb') as f:need(f.write(payload)==len(payload))
    print(filename,h(payload))
print('RESULT: PASS')
