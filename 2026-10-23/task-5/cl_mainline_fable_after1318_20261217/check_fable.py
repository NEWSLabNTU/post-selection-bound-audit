"""Independent closed-form and aggregate-only audit. From T5 with Python -B, stdlib only."""
import csv, hashlib, math
from decimal import Decimal as D
from pathlib import Path
from itertools import product

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
p = Path(__file__).parent
import json
ticket = json.loads((p/'RECEIPT_FABLE_1318.json').read_bytes())
assert ticket['status']==200 and ticket['model']==ticket['model_requested']=='claude-fable-5-2'
assert ticket['complete'] and ticket['reason']=='end_turn'
for name, key in [('QUESTION_FABLE_1318.md','question_sha'),('request.json','request_sha'),('ANSWER_FABLE_1318.md','answer_sha')]:
    assert sha(p/name)==ticket[key]
    print(name, ticket[key])
print('One-dimensional toy: gains in units delta. Truth uniform sign. Donor uniform independent sign.')
for q in (0.5,0.75,1.):
    # For each observed sign, enumerate both futures then take best expected gain.
    choices = (-1,0,1)
    def gain(a,y): return 1-abs(y-a)
    h = sum(max(gain(a,y) for a in choices) for y in (-1,1))/2
    donor = sum(max(gain(a,d) for a in choices) for d,y in product((-1,1),repeat=2))/4
    optimum = sum(max(q*gain(a,x)+(1-q)*gain(a,-x) for a in choices) for x in (-1,1))/2
    assert h==donor==1 and optimum==2*q-1
    print('q',q,'H',h,'donor H',donor,'optimal gain',optimum)
# Nearest angle to either signed direction is uniform on [0,pi/2]. Abstain if farther than pi/3.
rho2=2/math.pi*(math.pi/3-4+2*math.sqrt(3))
m=100000
numeric=sum(max(0.,1-2*math.sin(math.pi*(i+.5)/(4*m))) for i in range(m))/m
assert abs(numeric-rho2)<1.e-9
print('Isotropic donor in 2-D: analytic %.9f, midpoint %.9f. Hidden fair sign => optimal gain 0.'%(rho2,numeric))
d=Path('cl1303_keyan10_mainlines/paper/DISPLACEMENT.tsv')
print('Source', d, sha(d))
rows=list(csv.reader(d.read_bytes().decode('utf-8-sig').splitlines(),delimiter='\t'))[1:]
def near(x,y): assert abs(x-y)<D('1e-12'),(x,y)
def fetch(domain,system,metric):
    r,=[v for v in rows if v[:4]==[domain,system,metric,'D′']]
    return r
def partition(dom,system):
    a,b=[fetch(dom,system,k) for k in ('S-C','S-N6')]
    assert a[4:8]==b[4:8]
    # G, other S acts, S abstentions. All contributions use full evaluation weights.
    if b[8]=='NA':
        # Only pooled WOMD has published off-gate effect in this table.
        pairs=[(D(a[k]),D(b[k])) for k in [10,11]]
    else:
        pairs=[(D(a[k]),D(b[k])) for k in [10,11,12]]
    near(sum(x for x,y in pairs[:2]),D(a[9]))
    near(sum(y for x,y in pairs[:2]),D(b[9]))
    if len(pairs)==3:
        near(sum(x for x,y in pairs),D(a[8]))
        near(sum(y for x,y in pairs),D(b[8]))
    return [(x,x-y,y) for x,y in pairs]
def fmt(xs):return ' '.join(f'{x:+.6f}' for x in xs)
for dom,k in [('WOMD','pool'),('nuPlan held-out','average')]:
    grouped=partition(dom,k)
    perseed=[partition(dom,x) for x in ('20261006','20261007','20261008')]
    for i in range(len(perseed[0])):
        for j in range(3):
            near(grouped[i][j],sum(r[i][j] for r in perseed)/3)
    print(dom,'full-population signed contributions in mm. S-C N6-C S-N6')
    for nm,r in zip(['G','other_acts','abstain'],grouped):print(nm,fmt(r))
    rest=[sum(z) for z in zip(*grouped[1:])]
    full=[sum(z) for z in zip(*grouped)]
    print('outside_G',fmt(rest))
    print('full',fmt(full))
    print('G / full for S-C, S-N6 (%), N6-C in G / S-C in G (%)',fmt([100*grouped[0][j]/full[j] for j in (0,2)]+[100*grouped[0][1]/grouped[0][0]]))
    if dom=='nuPlan held-out':
        print('N6-C outside G by seed 06/07/08',fmt([sum(xx[1] for xx in r[1:]) for r in perseed]))
        print('(-N6+C) outside G / full S-N6 (%), purely descriptive',fmt([-100*rest[1]/full[2]]))
print('All identities checked. Zero raw evaluation windows accessed. No new bands.')
