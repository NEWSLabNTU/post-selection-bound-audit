"""PC only. Check all 39 named sources and approval, including C13 and C36."""
import hashlib, re
from pathlib import Path
T=Path.cwd().resolve()
D=T/'cl_mainline_operations_20261222'
def get(p,sha):
    assert p.is_file() and p.resolve()==p and p.is_relative_to(T)
    b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==sha
    return b.decode('utf-8')
n,h,s,N=["WF241_LIVE01_20261222_r3","ac620ea61e8ba71a3d8780edba9dfe96f6bb3f2e667f0e73d0be1c4943cc2004","c763d91648b546b9f5627e90f55fffb17b69b7cd03a69d1f8129684df449347d","39"]
c=get(D/('CLAIMS_'+n+'.txt'),s).splitlines()
assert 'draft sha256 after fill: '+h in c and c[-1]=='RESULT: PASS'
b=get(D/(n+'.md'),h)
lines=b.split('```claims')[-1].split('```')[0].strip().splitlines()
assert len(lines)==int(N)==39
for i,row in enumerate(lines,1):
    label,kind,path,d=row.split(' | ')
    assert label=='C%02d'%i and kind==('exec' if i in (13,36) else 'sha')
    assert path.startswith('T5\\') and re.fullmatch('[a-f0-9]{64}',d)
    p=T/path[3:]
    assert p.is_file() and p.resolve()==p and p.is_relative_to(T)
    assert hashlib.sha256(p.read_bytes()).hexdigest()==d
    if kind=='exec':print(row)
assert '--timeout 120' in b
print(n,h,s,'39/39',c[-1])
