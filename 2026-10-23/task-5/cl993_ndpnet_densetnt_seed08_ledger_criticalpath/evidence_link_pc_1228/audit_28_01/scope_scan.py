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
name='NEW_ENV_BINDING_AND_SCAN_28_20261228'
claims=folder/('CLAIMS_'+name+'.txt')
ck('adjacent receipt exists',claims.is_file(),True)
receipt=pinned(claims,'aa98289aed5cbe03825ed79a3d0dd0f4965081cabead42b0f4d20c5eb1b07fc4').decode('utf-8-sig').splitlines()
ck('receipt verdict',receipt[-1],'RESULT: PASS')
H='d1bd51e75ce30de224eee445ecf25a967c430f6616ecfb8d9d04ad5097be0667'
ck('receipt target',receipt[1],'draft sha256 after fill: '+H)
doc=pinned(folder/(name+'.md'),H).decode('utf-8-sig')
lines=doc.splitlines()
pins=[x.split(' | ') for x in lines if re.match(r'C\d+ \| sha \| ',x)]
ck('total distinct', (len(pins),len(set(r[0] for r in pins))), (24,24))
ck('coverage',receipt[2],'claims: 24 (deferred to executor: 0)')
for cid,_,name,h in pins:
    ck(cid+' recorded',sum(x.startswith(cid+' sha ') and x.endswith('expected '+h+' | observed '+h+' | MATCH') for x in receipt),1)
    if cid not in 'C13 C1800 C2591 C27 C3000 C3079 C3088 C3158 C3159 C3190 C3191 C3192 C3193 C3195'.split():continue
    p=T/Path(name).relative_to('T5')
    ck(cid+' actual',sha(p.read_bytes()),h)
print('Only the original desk part. 24 receipt lines, 14 local premise files. No re-run, observation or spend.')
