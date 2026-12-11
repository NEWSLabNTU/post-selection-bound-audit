import gzip
import json
import math
from pathlib import Path

base = Path(__file__).resolve().parent
def ade(xy,scores,anchor,shift=0,force=None):
    k = scores.index(max(scores)) if force is None else force
    x,y,h=anchor
    terms=[]
    for t in range(1,31):
        u,v=xy[k][t-1+shift]
        terms.append(math.hypot(x+math.cos(h)*u-math.sin(h)*v-100,
                                y+math.sin(h)*u+math.cos(h)*v-(-30+t)))
    return math.fsum(terms)*1000/30

a=(100,-30,math.pi/2)
ideal=[(t,0) for t in range(1,81)]
bad=[(t+3,4) for t in range(1,81)]
assert abs(ade([bad,ideal],[.5,.5],a)-5000)<1e-8
assert abs(ade([bad,ideal],[.5,.5],a,force=1))<1e-8
assert abs(ade([ideal],[1],a,shift=1)-1000)<1e-8
assert abs((ade([ideal],[1],a)-ade([bad],[1],a))+5000)<1e-8
print('PASS hand modes/tie, shifted time, negative gain')
raw=json.loads((base/'predictions.json').read_text(encoding='utf8'))
for arm,r in raw.items():
    i=r['ids'].index(160)
    assert i==r['sdc_row']
    j=ade(r['xy'][i],r['scores'][i],r['anchor'])
    assert abs(j-r['J'])<0.01
    print(arm,'J_mm',j,'gain_mm',raw['native']['J']-j)
baseline,order=raw['native'],raw['order']
def ego(r):
    return r['xy'][r['ids'].index(160)]
diff=max(abs(p-q) for mm,nn in zip(ego(baseline),ego(order)) for pt,qt in zip(mm,nn) for p,q in zip(pt,qt))
print('order max absolute ego xy component m',diff)
