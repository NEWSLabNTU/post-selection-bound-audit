from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[14]
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(k)
def h(b):return sha256(b).hexdigest()
def read(p,pin):
    raw=p.read_bytes()
    eq(p.name,h(raw),pin)
    return raw
def pair(p,q):
    text=q.read_text(encoding='utf-8-sig').splitlines()
    eq(q.name,text[-1],'RESULT: PASS')
    eq('filled',text[1],'draft sha256 after fill: '+h(p.read_bytes()))
def ref(p,i):
    r,=[l for l in p.read_text(encoding='utf-8-sig').splitlines() if l.startswith('C%d | sha | '%i)]
    _,_,name,pin=r.split(' | ')
    x=T/name[3:]
    read(x,pin)
    print(r)
    return x
if __name__=='__main__':
    A=T/'cl_mainline_coord_resume_20261226/takeover'
    j=A/'JOIN_AND_ISSUE_29Q4_r2.md'
    q=A/'CLAIMS_JOIN_AND_ISSUE_29Q4_r2.txt'
    read(q,'2630368c107fe5fd2e72543a049cfe0f9d8a4c74c7045459117fcc3dab899cc1')
    read(j,'705e7e738491f79a0fadd573c05c9602c3d0eceb1bb743a84780d3db2bb64fb3')
    pair(j,q)
    read(D/'PLAN_Q4.txt','c3ccc47b4f92bda20fc85c57620bf35f632f332d24cf9d20e8a3aba1281f4f74')
    prior={}
    for i in (7012,7013,7014,7616,7617,7618,7619,7620,7542,7543,7544,7605,7606,7610,7611,7296,7297,7595,7596,7597,7568,7569):
        prior[i]=ref(j,i)
    for i in (7616,7542,7605,7610,7296,7568):pair(prior[i],prior[i+1])
    for i in (1575,1606,7310,7406,7308,6714,7268,7269):ref(prior[7542],i)
    root=D.parent/'sw01_r2'
    md=root/'RECEIPT_SUPPORT8_R2.md'
    ack=root/'CLAIMS_RECEIPT_SUPPORT8_R2.txt'
    read(md,'20c9f3f953f8ca0591b7b9f5cc9bd56eb923a2b09f97e18de0dfb1fade5837de')
    read(ack,'78a0a126df23fd780a37cc259fdae5fe78270667043945992be7c093dfb10e83')
    pair(md,ack)
    for i in (7906,7909,7912):ref(md,i)
    print('RESULT: PASS')
