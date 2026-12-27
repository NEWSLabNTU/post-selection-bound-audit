import hashlib,re
from pathlib import Path
def lines(p): return p.read_text(encoding='utf-8-sig').splitlines()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def check(k,e,x):
    print(k,'expected',e,'observed',x)
    if x!=e: raise SystemExit('STOP')
root=Path(__file__).resolve().parent.parent
d=root/'DISPATCH_CL1051_CONTRACT_R3_SECOND_REVIEW.md'
f={}
for l in lines(d):
    if re.match(r'^C\d+ \| ',l):
        v=l.split(' | ')
        f[v[0]]=Path(v[2][3:])
if __name__=='__main__':
    rc=lines(d.with_name('CLAIMS_'+d.stem+'.txt'))
    check('receipt','RESULT: PASS',rc[-1])
    check('receipt vs bytes',rc[1].split()[-1],sha(d))
    check('message','12cde327a93ae7b087bcf45c875b9a7199506fc24e04999cf33bca5a6f3fb456',sha(d))
    for l in lines(d):
        if not re.match(r'^C\d+ \| ',l):continue
        k,t,_,*v=l.split(' | ')
        p=f[k]
        if t=='sha': check(k,v[0],sha(p))
        elif t=='output':check(k,int(v[1].split()[-1]),sum(bool(re.search(v[0][6:],s)) for s in lines(p)))
        else:
            s=lines(p)[int(v[0])-1]
            e=v[1][10:-1]
            print(k,'expected contains',e,'observed',s)
            if e not in s:raise SystemExit('STOP')
    print('PASS',len(f))
