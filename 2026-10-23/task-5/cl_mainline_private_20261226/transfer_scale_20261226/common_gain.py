"""Same aggregates only. Independently bound win counts, with a check by enumeration."""
from pathlib import Path
import itertools,re,hashlib
from fractions import Fraction as Q
root=Path(__file__).resolve().parents[2]
pins=[["cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"],["cl1329_keyan11/deep_1225/deliv/DELIV_DEEPEN_B1_20261225_r2.md","8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463"],["cl_mainline_private_20261226/transfer_scale_20261226/records/after_consult_r2.txt","05b2f1dd8a9fa561f59820b757aff42e23aa3f3ed7349451357894403be39363"]]
def check(message,a,b):
    print(message,'observed',a,'expected',b)
    if a!=b:raise ValueError(message)
def read(source):
    f,h=source
    d=(root/f).read_bytes()
    check(f,hashlib.sha256(d).hexdigest(),h)
    return d.decode('utf-8-sig').splitlines()
T,S,R=map(read,pins)
def cells(tab,n):return [x.strip() for x in tab[n-1].split('|')[1:-1]]
N=0
for mod,v,c,m in [('AutoBot',145,127,138),('Wayformer',147,128,144),('NDPNet',143,126,132)]:
    vs=cells(T,v)
    cs=cells(S,c)
    check('same architecture',vs[0]==cs[0]==mod,True)
    check('all windows',('5,858' in vs[1]) and ('5858' in cs[1]),True)
    vmax=3*(Q(vs[2].split()[0])+Q(1,2000))
    h={}
    for x in range(m,m+6):
        z=cells(S,x)
        i=int(z[1].split('→')[1])
        h[i]=Q(z[2])
    A={i:3*Q(cs[2])-sum(h.values())+h[i]-Q(5,2000) for i in h}
    for i in sorted(A):
        prior=next(s for s in R if s.startswith('fit %s %s '%(mod,i)))
        check('same gain lower '+str(i),A[i],Q(prior.split(' safe ')[1].split()[0]))
    viable=[]
    for k in range(4):
        cost=min(sum(A[i] for i in a) for a in itertools.combinations(A,k))
        if cost<=vmax: viable.append(k)
        print(mod,'k',k,'minimum necessary V total for k non-wins',float(cost),'maximum available',float(vmax))
    n=3-max(viable)
    N+=n
    print('at least',mod,n,'of 3 beat their own V')
print('sample lower number of fits beating single draw with undo',N)
print('RESULT: PASS')