from pathlib import Path
from hashlib import sha256
import json,difflib
D=Path(__file__).resolve().parent
Y=D.parent
W=Y.parent
T=W.parents[19]
def h(b):return sha256(b).hexdigest()
def need(x,label):
    print(label,'observed',x,'expected True')
    if not x:raise ValueError(label)
def write(p,b):
    with p.open('xb') as f:f.write(b)
    need(p.read_bytes()==b,p.name)
pin='34b9078077449ddd909c282704863cd48b9ccd0fea723221883f5b87602ce8c8'
old=(Y/'custody.py').read_bytes()
ps=(Y/'hold30.ps1').read_bytes()
need(h(old)==pin and h(ps)=='16c288373db756d785361bc03bdfb7b8221925c97b325a9cffe35fa1d89f804d','first version')
inv=json.loads((W.parent/'local8.json').read_bytes())
for key,lo,hi in [('J',78,81),('K',95,95)]:
    path,digest=inv[key]
    b=(T/path).read_bytes()
    need(h(b)==digest,key)
    for i in range(lo,hi+1):print(key,i,b.splitlines()[i-1].decode())
print('original line 148',old.splitlines()[147].decode())
out=(Y/'records/actual.txt').read_text(encoding='utf-8-sig')
need('independent reviewer30 and actual receipts observed MATCH expected MATCH' in out and "('main', 148), ('charge', 78)" in out,'retained')
new=old.replace(b'J.charge(UNIT,caps,len(raw),extra)',b'J.charge(UNIT,tuple(caps.values()),len(raw),extra)')
need(len(new.splitlines())==len(old.splitlines()) and [i for i,(x,y) in enumerate(zip(old.splitlines(),new.splitlines()),1) if x!=y]==[148],'sole delta')
compile(new,'custody_r2.py','exec')
s=ps.replace(b"'ACCESS_Q8.md','CLAIMS_ACCESS_Q8.txt'",b"'ACCESS_Q8.md','CLAIMS_ACCESS_Q8.txt','review_30c.stage'").replace(b"@('review_30c.stage','keeper_30c.stage')",b"@('keeper_30c.stage')").replace(b"'custody.py'",b"'custody_r2.py'").replace(b"in 'independent','keeper'",b"in 'keeper'").replace(pin.encode(),h(new).encode())
need(b"foreach($phase in 'keeper')" in s and b"'CLAIMS_ACCESS_Q8.txt','review_30c.stage'" in s and b"@('keeper_30c.stage')" in s,'only keeper, existing independent result held')
for n,a,b in [('custody',old,new),('hold30',ps,s)]:
    ext='.py' if n=='custody' else '.ps1'
    to=n+'_r2'+ext
    write(Y/to,b)
    delta=''.join(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),n+ext,to))
    write(D/(n+'.diff'),delta.encode())
    print(to,h(b))
