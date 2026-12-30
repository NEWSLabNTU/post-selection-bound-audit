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
name='DENSE_RECEIPT_DOC_ONLY_20261228'
claims=folder/('CLAIMS_'+name+'.txt')
ck('adjacent receipt exists',claims.is_file(),True)
receipt=pinned(claims,'0e9fe0d7da35c0f8bb0fd681b28148558b79bbaa6c57dc273f049276227aaeb2').decode('utf-8-sig').splitlines()
ck('receipt verdict',receipt[-1],'RESULT: PASS')
H='2f5eb651fd60f3f75276fcafb06f7759afd73334534d96f1feac45ab0ebc7cd6'
ck('receipt target',receipt[1],'draft sha256 after fill: '+H)
doc=pinned(folder/(name+'.md'),H).decode('utf-8-sig')
lines=doc.splitlines()
pins=[x.split(' | ') for x in lines if re.match(r'C\d+ \| sha \| ',x)]
ck('total distinct', (len(pins),len(set(r[0] for r in pins))), (14,14))
ck('coverage',receipt[2],'claims: 14 (deferred to executor: 0)')
for cid,_,name,h in pins:
    ck(cid+' recorded',sum(x.startswith(cid+' sha ') and x.endswith('expected '+h+' | observed '+h+' | MATCH') for x in receipt),1)
    p=T/Path(name).relative_to('T5')
    ck(cid+' actual',sha(p.read_bytes()),h)
print('Document-only correction authorized, not an issue. No reproduction or re-run.')
