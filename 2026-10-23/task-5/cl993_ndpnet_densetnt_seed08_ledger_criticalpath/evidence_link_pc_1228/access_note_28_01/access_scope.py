from pathlib import Path
import hashlib,json,re,sys,ast
work=Path(__file__).resolve().parent
prev=work.parent
T=Path.cwd()
def sha(b):
    return hashlib.sha256(b).hexdigest()
def ck(label,actual,expected):
    print(label,'observed=',actual,'expected=',expected,flush=True)
    if actual!=expected:
        raise SystemExit(2)
def pinned(p,expected):
    b=p.read_bytes()
    ck(p.name,sha(b),expected)
    return b
folder=T/'cl_mainline_coord_resume_20261226/takeover'
name='DENSE_ADMIN_EXACT_REQUEST_PC_20261228_r2'
claims=folder/('CLAIMS_'+name+'.txt')
ck('adjacent receipt exists',claims.is_file(),True)
receipt=pinned(claims,'ab5564edddad562f55525dd427c7b6568a94e6e9d6015fbb5ad4813d576e265e').decode('utf-8-sig').splitlines()
ck('receipt verdict',receipt[-1],'RESULT: PASS')
H='821cef9ccf7e18a8fcd12182007e765124a5a07a45deea2ee1358f322a18e990'
ck('receipt target',receipt[1],'draft sha256 after fill: '+H)
doc=pinned(folder/(name+'.md'),H).decode('utf-8-sig')
lines=doc.splitlines()
pins=[x.split(' | ') for x in lines if re.match(r'C\d+ \| sha \| ',x)]
ck('total distinct', (len(pins),len(set(r[0] for r in pins))), (25,25))
ck('coverage',receipt[2],'claims: 25 (deferred to executor: 0)')
for cid,_,name,h in pins:
    ck(cid+' recorded',sum(x.startswith(cid+' sha ') and x.endswith('expected '+h+' | observed '+h+' | MATCH') for x in receipt),1)
    if cid in ('C3255','C3256','C3266','C3267'): continue
    p=T/Path(name).relative_to('T5')
    ck(cid+' actual',sha(p.read_bytes()),h)
print('25 receipt references, 21 direct hashes. Exclude unrelated numbered transport logs. Static desk check only.')
