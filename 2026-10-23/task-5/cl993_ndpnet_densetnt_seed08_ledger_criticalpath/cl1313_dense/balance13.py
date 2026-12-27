"""No roster or production code access. Exact arithmetic from administrative snapshots only."""
import json,sys,hashlib
from pathlib import Path
d=Path(__file__).resolve().parent
r=d.parent/'n0_entry/records'
def text(p):return p.read_text(encoding='utf8')
def read(file):
    s=text(r/file)
    assert s.strip().endswith('EXIT 0')
    rows=json.loads(next(line for line in s.splitlines() if line.startswith('[{')))
    assert len(rows)==2 and all(x['site_criterion'] and x['block']==4096 for x in rows)
    return [v['available'] for v in rows]
prev=read('cl1313_quota01')
free=read('cl1313_post_quota01')
print('post release',free,'change',list(map(lambda a,b:a-b,free,prev)))
s=text(r/'cl1313_archive_release01')
assert 'released blocks bytes 2661359616 net change 2661359616' in s and s.strip().endswith('EXIT 0')
assert s.count('observed 83db559aaeb17960ea9e345d8c14c1fd52449a1a7119bb7d71e3578bd71aa794')==2
state=text(r/'cl1313_post_state01')
print('post handoff evidence')
for l in state.splitlines():
    if 'TOTAL ' in l or 'ABSENT ' in l or ' 2026100' in l:print(l)
assert 'JOB_END' not in state and state.count('ABSENT ')==3
N=3299254
W=5845
B=896234890
R=5858*4095
L=[30000000000,15000000000]
def project(f,k,reserve):
    amounts=[f[i]-L[i]-512000000-reserve*i-k*R for i in range(2)]
    c=[x//(k*W) for x in amounts]
    lo,hi=max(0,N-c[1]),min(N,c[0])
    print('k',k,'slack',sum(amounts)-N*k*W,'interval',lo,hi)
    if lo>hi:return
    target=min(hi,max(lo,(N+c[0]-c[1])//2))
    print('target',target,N-target,'window support',lo+7472<=target<=hi-7472)
    print('lower bounds incl future', [L[i]+amounts[i]-k*W*(x+3736) for i,x in enumerate([target,N-target])])
    if k==2:
        projected=[f[i]-k*(x*W+R) for i,x in enumerate([target,N-target])]
        print('retaining pair, max rounding, before extra retained metadata:',projected)
        project(projected,1,reserve)
print('pending B2')
project(free,3,B)
project(free,2,B)
for spend in (B,0):
    print('closed B2 hypothetical spend',spend,'reserve zero')
    f=[free[0],free[1]-spend]
    project(f,3,0)
    project(f,2,0)
    print('08 optimistic slack ignoring pair rounding and extra receipts',sum(f)-2*N*W-65356116650)
print('08 minimum sum after B2 and pair',sum(L)+2*(512000000+R)+N*W)
print('extra bytes for each 1 GB net competing write',10**9)
print('root available above 30 GB',free[0]-L[0])
print('241 rounded',3*((N*2933+4095)//4096)*4096)
print('NAS budget, incl bundle allowance',3*9710000000)
