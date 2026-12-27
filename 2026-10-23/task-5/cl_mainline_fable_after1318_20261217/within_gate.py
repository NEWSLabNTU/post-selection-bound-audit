"""Descriptive point decompositions only. Run from T5. No policy refit or new data access."""
from pathlib import Path
import csv
from decimal import Decimal as D
from hashlib import sha256
def tab(p):
    b=Path(p).read_bytes()
    print(p,sha256(b).hexdigest())
    return list(csv.reader(b.decode("utf-8-sig").splitlines(),delimiter='\t'))[1:]
a=tab('cl1304_keyan10_execution/paper/CONTROL.tsv')
b=tab('cl1303_keyan10_mainlines/paper/BANDS.tsv')
d=tab('cl1303_keyan10_mainlines/paper/DISPLACEMENT.tsv')
def equal(x,y):assert abs(x-y)<D('1e-12')
def one(it):
    v,=list(it)
    return D(v)
def rows(k):
    def mm(name):return one(r[3] for r in b if r[:3]==['nuPlan held-out',k,name])
    sx=mm('S-N6')
    z=mm('S-C-med')
    y=mm('N6-C-med')
    c=mm('C_x')
    u=one(r[2] for r in a if r[:2]==['S-A-S',k])
    equal(one(r[2] for r in a if r[:2]==['S-N6',k]),sx)
    rr=[r for r in d if r[:3]==['nuPlan held-out',k,'S-N6']]
    assert len(rr)==2
    for r in rr:
        equal(D(r[9]),c);equal(D(r[8]),sx);equal(D(r[12]),sx-c)
    # All terms use the original whole-population weights, including within A.
    n6_vs_c_A=z-c
    as_vs_c_A=z-u
    n6_vs_as_A=n6_vs_c_A-as_vs_c_A
    c_vs_n6_rest=n6_vs_c_A-y
    equal(u,c+n6_vs_as_A)
    equal(sx,c+c_vs_n6_rest)
    equal(u-n6_vs_as_A+c_vs_n6_rest,sx)
    return [u,n6_vs_as_A,c,c_vs_n6_rest,sx,n6_vs_c_A,as_vs_c_A]
print('nuPlan, mm, weighted contributions; A=S acted. Outside A, S=AS=C. No new bands.')
print('seed (S-AS)_A (N6-AS)_A (S-N6)_A (C-N6)_outside (S-N6)_all (N6-C)_A (AS-C)_A')
v=[(k,rows(k)) for k in ('20261006','20261007','20261008','average')]
for k,r in v:print(k,*[f'{x:+.6f}' for x in r])
for j,x in enumerate(v[-1][1]):equal(x,sum(r[j] for k,r in v[:3])/3)
print('Pooled values match three equally weighted systems. Identities checked per system and both displacement summaries.')
