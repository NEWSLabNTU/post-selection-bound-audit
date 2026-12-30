from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "3233": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 "3248": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "3286": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "3573": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_band_k/band_k.py",
  "b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659"
 ],
 "3578": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/plane_29d.py",
  "686508b0dd134109879aadfaa65a8340c3c07321d6c885f622d3f36855464bd2"
 ],
 "3579": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/reduce_29g.py",
  "b283eaf49b70d0a3200b73e97508e983181b5f8fad5af0b8c96e55ab1beea85f"
 ],
 "3580": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/paired_h.py",
  "eadb285d49669a17c8a59525f114bc458cab9937674955bfce19b7a2f34423e2"
 ],
 "3602": [
  "cl_mainline_coord_resume_20261226/takeover/p12_projection_k/plane_29d.py",
  "a8791fe865c4a3e27586d922af867e190723dbda6f94809a855957a72baf4c24"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import difflib, ast
def one(s,old,new):
    ck('single anchor '+old.splitlines()[0],s.count(old),1)
    return s.replace(old,new)
def save(i,s,name):
    data=s.rstrip()+'\n'
    ast.parse(data)
    p=D/name
    ck('vacant '+name,p.exists(),False)
    with p.open('xb') as f:f.write(data.encode())
    print('made',name,hashlib.sha256(p.read_bytes()).hexdigest())
    print('\n'.join(difflib.unified_diff(raw(i),data.splitlines(),ref[str(i)][0],'efficiency_pool/'+name,lineterm='')))
for i in ref:raw(i)
projection='\n'.join(raw(3602))
join='\n'.join(raw(3578))
ck('same block through eigen_floor', projection[:projection.index('@dataclass(frozen=True,eq=False)')].replace('from typing import Union\n',''), join[:join.index('def project(')])
ck('same proposals',projection[projection.index('def require_same_problem('):projection.index('def fit(')],join[join.index('def require_same_problem('):join.index('def fit(')])
both=one(projection,'def certify(b,w):','''class LocalFloor:
    """One execute, including all starts. A fresh certify without local is the reviewer."""
    def __init__(self,b):
        self.problem=b
        self.pair=None

    def get(self,b):
        require(self.problem is b,'floor-problem')
        if self.pair is None:
            g=gram(b,range(len(b.x)))
            self.pair=(g,eigen_floor(g))
        return self.pair


def certify(b,w,*,local=None):''')
both=one(both,'''    G=gram(b,range(len(b.x))) if b.x else ()
    eig=eigen_floor(G) if b.x else Q(0)''','''    if local is not None and b.x:
        G,eig=local.get(b)
    else:
        G=gram(b,range(len(b.x))) if b.x else ()
        eig=eigen_floor(G) if b.x else Q(0)''')
both=both[:both.index('def fit(')]+join[join.index('def fit('):]
save(3602,both,'plane_29d.py')
s='\n'.join(raw(3580))
s=one(s,'def paired(cell,rows,ids):','''from pool_parts import resolve


def paired(cell,rows,ids,*,meter=None):''')
i=s.index('    @lru_cache(maxsize=1)')
j=s.index('    def take(c):')
s=s[:i]+'''    full=(1,)*len(cell.live)
    answers=resolve(layout,cell,ids,full,meter)

    def consumed(i,local):
        return answers[i,local]

'''+s[j:]
s=one(s,'    layout.unchanged(rows)','    answers.clear()\n    layout.unchanged(rows)')
save(3580,s,'paired_pool.py')
print('RESULT: PASS')
