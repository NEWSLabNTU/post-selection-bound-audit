"""Run with python -IB -X utf8 <path> using the four approved report files relative to T5.
No raw rows, protected records, model execution, or random draws. Results use displayed figures.
"""
from pathlib import Path
from hashlib import sha256
from itertools import combinations, product
from math import comb
import re,sys

ROOT = Path(__file__).resolve().parents[2]
assert ROOT == Path(r'D:\Codex\2026-10-23\task-5')
files = {5: ('cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md', 'c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9'), 6: ('cl1329_keyan11/b2_1226/deliv/B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md', 'b37f7d35c815eee92b291cdba9d053735224c3f2de0f3fe47ba6fa5ab6282dd1'), 7: ('cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md', 'bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470'), 11: ('cl1329_keyan11/deep_1225/sec4/deliv/DELIV_SEC4_20261226_r4.md', 'd89388875b31763a09f91fcb7fbbe91cd49a1a4342097dab4fbf200faef2e013')}
rows = {}
for k, (rel, digest) in files.items():
    b = (ROOT / rel).read_bytes()
    assert sha256(b).hexdigest() == digest
    rows[k]=b.decode('utf-8-sig').splitlines()

def row(k,n):
    return [s.strip() for s in rows[k][n-1].strip().strip('|').split('|')]

def triple(cell):
    return tuple(map(float,re.findall(r'-?(?:\d+\.\d+|\d+)',cell.replace('−','-'))))

def p(k,n,c):
    return triple(row(k,n)[c])[0]

def means(rowidx,k,c):
    pt,lo,hi,sl,sh = triple(row(k,rowidx)[c])
    assert sl <= pt <= sh and lo <= pt <= hi
    return pt,sl,sh

print("python",sys.version.split()[0],"printed data only, no new CI")
for nm,start in [('NDPNet',62),('AutoBot',80),('Wayformer',98)]:
    for c in (3,4):
        ten = {row(5,j)[0]:means(j,5,c) for j in range(start,start+10)}
        assert len(ten)==10 and 'N6' in ten and 'CG(F0)' in ten
        minima=tuple(min(rs) for rs in zip(*ten.values()))
        print("family",nm,"all" if c==3 else "eligible",min(ten,key=ten.get),minima,
              "strict positive",sum(v[1]>0 for v in ten.values()))
arms=[row(5,j)[-2] for j in range(226,241)]
assert arms==['CG(F0)']*5+['N6']*10
for k,c in ((246,3),(247,4)):
    d=p(5,k,1)
    n6=p(5,85,c)
    cg=p(5,88,c)
    m1=p(5,89,c)
    first=3*(n6-d)
    rest=3*(d-cg)/2
    print("AB by seed",k,"CG-N6 06 / mean 07-08 / inner minus M1",f"{first:.6f} {rest:.6f} {m1-d:.6f}")
    assert abs((first+rest*2)/3-(n6-cg))<1e-9
print("counterexample: inner picks the better of two on the opposite half",
      [(a+b)/2 for a,b in [(10,9),(9,10)]],(9+9)/2)
for name,ag,gr,aa,sr,tr in [('NDPNet',69,164,174,130,3247),('AutoBot',71,167,177,136,4972),('Wayformer proxy',73,170,180,142,3247)]:
    da,o,w2=[p(6,ag,c) for c in (3,4,5)]
    y=p(5,aa,5)
    s=p(5,aa,4)
    b,lo,hi=triple(row(7,gr)[4])
    rminus=triple(row(7,gr)[3])
    di=da-b
    assert abs(w2-da-o)<.0011 and abs(rminus[0]+o+di)<.0011
    assert abs(s-y-w2)<.0011
    al=triple(row(6,ag)[3])
    cx=triple(row(6,ag)[4])
    print(name,"B [paired]",b,lo,hi,"DI approx",round(di,6),
          "via R",round(-rminus[0]-o,6),"envelope1",tuple(round(a,5) for a in (al[1]-hi,al[2]-lo)),
          "envelope2",tuple(round(a,5) for a in (-rminus[2]-cx[2],-rminus[1]-cx[1])))
    if "proxy" in name:
        continue
    def count(n):
        r=row(11,n)
        assert r[0]==name and int(r[4])==int(r[3].split('（')[0]) and int(r[5])==tr
        return int(r[4])
    af=[(count(n),count(n+1)) for n in range(sr,sr+6,2)]
    A=sum(a for a,f in af)
    imax=sum(min(a,f) for a,f in af)
    imin=sum(max(0,a+f-tr) for a,f in af)
    umin,umax=A-imax,A-imin
    print("counts",name,af,"A",A,"I",imin,imax,"U",umin,umax,
          "U/A",umin/A,umax/A, "net fraction",b/s,"joint S",s-b,"joint N6",y+o)
    print("per U min,max and per I min (max if available)",b*3*tr/umax,b*3*tr/umin,
          (s-b)*3*tr/imax, None if not imin else (s-b)*3*tr/imin)
    if name=='AutoBot':
        # The following deterministic display bounds allow half of the final reporting unit on each input.
        print("rounding-aware Uupper, Ilower, ratioUpper",(b+.0005)*3*tr/umin,
              (s-b-.001)*3*tr/imax,(b+.0005)*imax/((s-b-.001)*umin))
for nm,st in [('NDPNet',125),('AutoBot',140)]:
    v=[row(7,j) for j in range(st,st+10)]
    assert sum(int(r[1]) for r in v)==5858
    for g in (v[:3],v[3:]):
        cg,n6,s,d=[sum(int(r[1])*triple(r[c])[0] for r in g)/5858 for c in (5,6,8,9)]
        print(nm,g[0][0]+'..'+g[-1][0],"n",sum(int(r[1]) for r in g),
              "CG N6 S S-CG S-N6",*(f"{x:.6f}" for x in (cg,n6,s,d,s-n6)))
        assert abs(s-cg-d)<.001
        if g[0][0]=='v0':
            s0=s
        else:
            print("S minus low-speed C else CG (post hoc, 5858)",f"{s0+d:.6f}")
def g(u,d):
    return abs(u)-abs(u-d)
def sample(u,pg,ps,ds):
    sel=min(ds,key=lambda x:abs(ps-x))
    dist=[abs(pg-d) for d in ds]
    q=abs(pg-sel)
    mn=min(dist)
    e=abs(u-pg)
    h=max([0]+[g(u,d) for d in ds])
    assert 0<=q-mn<=2*abs(ps-pg)
    assert g(u,pg)-h>=min(g(u,pg),mn-2*e)
    assert all(g(u,pg)-g(u,d)>=mn-2*e for d in ds)
    return q,mn,e,h,g(u,pg)
q,mn,e,hh,cg=sample(1.5,1,5,[3,5])
bad=[q,min(abs(5-d) for d in (3,5)),min(1,mn)]
assert all(0<=q-p<=2*abs(1-5) and p!=mn for p in bad)
print("q qmin e HC gCG",q,mn,e,hh,cg,"mutants",bad)
n=0
for u,pg,ps in product(range(-4,5), repeat=3):
    for ds in combinations(range(-4,5),3):
        sample(u,pg,ps,ds)
        n+=1
print("scalar synthetic checks",n)
# Seven replacements including a fixed first. Other six sampled without replacement.
def lock(g0,rest):
    base=max(0,g0)
    n=len(rest)
    k=min(6,n)
    if not k:
        return base
    return sum(max(base,x)*comb(j,k-1) for j,x in enumerate(sorted(rest)) if j>=k-1)/comb(n,k)
n=0
for size in range(0,12):
    for offset in range(13):
        rest=[(i*7+offset)%9-4 for i in range(size)]
        for g0 in (-2,0,2,5):
            z=[max([0,g0]+list(t)) for t in combinations(rest,min(6,size))]
            assert abs(sum(z)/len(z)-lock(g0,rest))<1e-10
            n+=1
print("lock-one enumerated menu checks",n)
for k,j in ((21,144),(30,146),(39,148)):
    h=p(6,k,4)
    h1=p(6,k+3,4)
    h7=p(6,k+6,4)
    rand=p(5,j,4)
    assert .98<h7/h<.99 and .34<rand/h<.44 and .66<h1/h<.71
    print(row(6,k)[0],"H max one rep7 uniform7",h,h1,h7,rand,
          "fractions",h1/h,h7/h,rand/h,"added 6 vs 1",h7-h1,
          "remaining recovered",(h7-h1)/(h-h1))
