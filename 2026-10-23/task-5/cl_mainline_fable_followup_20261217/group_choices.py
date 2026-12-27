"""From T5, python -B cl_mainline_fable_followup_20261217/group_choices.py
Retrospective descriptive bounds only, evaluated against three reported cells. Python stdlib only.
"""
import csv, io, sys, hashlib
from math import fsum
from itertools import product
from pathlib import Path
fp=Path('cl1303_keyan10_mainlines/paper/DISPLACEMENT.tsv')
raw=fp.read_bytes()
print('Python',sys.version.split()[0],fp,hashlib.sha256(raw).hexdigest())
rows=list(csv.reader(io.StringIO(raw.decode('utf-8-sig')),delimiter='\t'))[1:]
def pair(domain,seed):
    u,v=[next(z for z in rows if z[:4]==[domain,seed,m,'D′']) for m in ['S-C','S-N6']]
    assert u[4:8]==v[4:8]
    x=[float(u[k]) for k in [10,11,12]]
    d=[float(v[k]) for k in [10,11,12]]
    return [a/3 for a in x],[b/3 for b in d]
def check(dom,split):
    if split:
        r=[pair(dom,s) for s in ('20261006','20261007','20261008')]
        x=[z for a,b in r for z in a]
        d=[z for a,b in r for z in b]
    else:
        x,d=pair(dom,'pool' if dom=='WOMD' else 'average')
        x,d=([z*3 for z in a] for a in (x,d))
    y=[a-b for a,b in zip(x,d)]
    k=len(y)
    score,mask=max((fsum(c*yy for c,yy in zip(m,y)),m) for m in product([0,1],repeat=k))
    gain=score-fsum(y)
    residual=fsum(x)-score
    assert abs(gain+residual-fsum(d))<1e-12 and abs(gain-fsum(max(0,-yy) for yy in y))<1e-12
    print(dom,k,2**k,''.join(map(str,mask)),*[f'{z:.9f}' for z in (fsum(x),fsum(y),fsum(d),score,gain,residual,100*gain/fsum(d))])
    return gain,residual
print("domain, n_groups, rules, mask (G,R,Z; 1=keep N6,0=C), X, Y, D, best grouped X-baseline comparator vs C, comparator minus N6, S minus comparator, pct net D recovered")
a,b=check('nuPlan held-out',False)
c,d=check('nuPlan held-out',True)
assert abs(a-c+b-d)<1e-12 and c>=a
check('WOMD',False)
print("In-sample best among exactly these cell-constant C/N6 choices. No windowwise oracle or prospective claim.")
