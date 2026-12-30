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
 "3232": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "3239": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 "3572": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/plane_29d.py",
  "9a614677395284455cf1055c61ae5ee19bb7f4311483b481740fbb0e2353bacb"
 ],
 "3573": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_band_k/band_k.py",
  "b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659"
 ],
 "4927": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/doc_r2/HANDOFF_P12_INNER_PC_R2.md",
  "37fe3b946da1dc273295b46afb510de1fe4e01bd2e61e19b5d6654c69cba15aa"
 ],
 "4928": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/doc_r2/CLAIMS_HANDOFF_P12_INNER_PC_R2.txt",
  "28c08fed7e17c2bfb742addebd1f619c06acc71311eaa377346e59e0f53178b1"
 ],
 "4934": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_band_k/NOTES.txt",
  "1f481640574b7532a52223828e30575a1ccc967d9418b154952e390dd918e322"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import difflib,ast
for i,line in enumerate(pair(T/ref['4927'][0],ref['4927'][1],ref['4928'][1]),1):
    if line.startswith('```claims'):break
    print('prior',i,line)
for j,line in enumerate(raw(4934),1):print('band',j,line)
raw(3573)
def edit(s,a,b):
    ck('unique '+a.splitlines()[0],s.count(a),1)
    return s.replace(a,b,1)
def export(i,s):
    name=Path(ref[str(i)][0]).name
    ast.parse(s)
    ck('unoccupied '+name,(D/name).exists(),False)
    with (D/name).open('xb') as fp:fp.write(s.encode('utf8'))
    print('made',name,hashlib.sha256((D/name).read_bytes()).hexdigest())
    print('\n'.join(difflib.unified_diff(raw(i),s.splitlines(),ref[str(i)][0],'efficiency_join/'+name,n=2,lineterm='')))
def get(i):return (T/ref[str(i)][0]).read_bytes().decode('utf-8').replace('\r\n','\n')
raw(3572)
s=get(3572)
s=edit(s,'def certify(b,w):','''class LocalFloor:
    """One solve, one immutable problem. Keep only the scalar, never the proof."""
    def __init__(self,problem):
        self.problem=problem
        self.floor=None

    def get(self,b):
        require(self.problem is b,'floor-problem')
        if self.floor is None:
            self.floor=eigen_floor(gram(b,range(len(b.x))))
        return self.floor


def certify(b,w,*,local=None):''')
s=edit(s,'eig=eigen_floor(gram(b,range(len(b.x)))) if b.x else Q(0)',
       'eig=(local.get(b) if local is not None else eigen_floor(gram(b,range(len(b.x))))) if b.x else Q(0)')
s=edit(s,'def fit(b, *, initial=None):','def fit(b, *, initial=None, local=None):')
s=edit(s,'first=certify(b,propose(b,False) if initial is None else initial)','first=certify(b,propose(b,False) if initial is None else initial,local=local)')
s=edit(s,'tried.append(certify(b,propose(b,True)))','tried.append(certify(b,propose(b,True),local=local))')
export(3572,s)
raw(3239)
s=get(3239)
s=edit(s,'def donor_start(b):','def donor_start(b,local=None):')
s=edit(s,'initial=plane.certify(b,w)','initial=plane.certify(b,w,local=local)')
s=edit(s,'return (initial,plane.certify(b,candidate))','return (initial,plane.certify(b,candidate,local=local))')
s=edit(s,'result=plane.fit(b)','local=plane.LocalFloor(b)\n    result=plane.fit(b,local=local)')
s=edit(s,'(donor_start(b) if third else ())','(donor_start(b,local) if third else ())')
s=edit(s,'    c=e.proof\n    check(isinstance(c,plane.Proof) and c==plane.certify(b,c.w) and','''    c=e.proof
    # Frozen original columns and freshly expanded counts. No solve-side system.
    scales=tuple(plane.binary_scale(max(map(abs,b.columns[k]))) for k in b.keep)
    x=tuple(tuple(v*s for v in b.columns[k]) for k,s in zip(b.keep,scales))
    check((scales,x)==(b.scales,b.x),'original-scale')
    rebuilt=replace(b,scales=scales,x=x)
    check(isinstance(c,plane.Proof) and c==plane.certify(rebuilt,c.w) and''')
export(3239,s)
raw(3232)
s=get(3232)
s=edit(s,'import reduce_29g as reduce','import reduce_29g as reduce\nfrom band_k import make_band')
s=edit(s,'    @lru_cache(maxsize=128)\n    def solve(i,local):','    @lru_cache(maxsize=1)\n    def solve(i,local):')
s=edit(s,'''    w0=[]
    for i,f in enumerate(layout.blocks):
        x,y=solve(i,tuple(1 for _ in f.positions))
        w0.append((x.weights,y.weights))''','''    # take(full) precedes every resample. Store point weights, not high-width witnesses.
    w0=[None]*len(layout.blocks)''')
s=edit(s,'''        x,y=solve(i,local)
        p=reduce.consume(f,tuple(c),x,y,w0[i])''','''        try:
            x,y=solve(i,local)
            if w0[i] is None:
                check(local==tuple(1 for _ in f.positions),'point-first')
                w0[i]=(x.weights,y.weights)
            p=reduce.consume(f,tuple(c),x,y,w0[i])
        finally:
            solve.cache_clear()''')
s=edit(s,'''    @lru_cache(maxsize=128)
    def band(v):
        return q025([sum((x*k for x,k in zip(v,c)),Q(0))/(3*sum(c)) for c in freqs])''',
       '    band=lru_cache(maxsize=128)(make_band(freqs,q025))')
export(3232,s)
print('RESULT: PASS')
