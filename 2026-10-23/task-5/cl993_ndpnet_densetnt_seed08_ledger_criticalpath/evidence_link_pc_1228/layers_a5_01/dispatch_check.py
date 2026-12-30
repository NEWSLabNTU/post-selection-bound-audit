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
name='DENSE_FIXTURE_LAYER_REVIEW_r2_20261228'
claims=folder/('CLAIMS_'+name+'.txt')
ck('adjacent receipt exists',claims.is_file(),True)
receipt=pinned(claims,'ccd902a988f7a77f9da82c2940dcd51235d314bd3fa4888713a6089997887525').decode('utf-8-sig').splitlines()
ck('receipt verdict',receipt[-1],'RESULT: PASS')
H='db2e14deb654016d13c8a1a3502c78982810233499f6dbe3f751cab5459e05aa'
ck('receipt target',receipt[1],'draft sha256 after fill: '+H)
doc=pinned(folder/(name+'.md'),H).decode('utf-8-sig')
lines=doc.splitlines()
pins=[x.split(' | ') for x in lines if re.match(r'C\d+ \| sha \| ',x)]
ck('total distinct', (len(pins),len(set(r[0] for r in pins))), (15,15))
ck('coverage',receipt[2],'claims: 15 (deferred to executor: 0)')
for cid,_,name,h in pins:
    ck(cid+' recorded',sum(x.startswith(cid+' sha ') and x.endswith('expected '+h+' | observed '+h+' | MATCH') for x in receipt),1)
    p=T/Path(name).relative_to('T5')
    ck(cid+' actual',sha(p.read_bytes()),h)
print('Endpoint scope confirmed. Only a standalone diagnostic and new local outer fixtures. No earlier result treated as a full pass.')
