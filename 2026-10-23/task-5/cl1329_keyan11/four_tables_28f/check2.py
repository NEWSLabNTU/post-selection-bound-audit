"""Independent finite-set oracle and prespecified single-fault controls."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import math, json
from dataclasses import replace
from fractions import Fraction as Q
from itertools import combinations, permutations
import numpy as np
import table2 as t
from hand2 import fixture, NAMES, G, DRAWS, sample

def check(k,got,want):
    print(k,'observed',got,'expected',want,flush=True)
    if got!=want:raise SystemExit(1)

def close(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if not abs(x-y)<=1.e-9:raise SystemExit(1)

def reject(k,why,fn):
    try:fn()
    except t.Stop as err:got=str(err)
    else:got='accepted'
    check(k,got,why)

def brute(g,b):
    scores=[max((0,)+a) for a in combinations(g,min(b,len(g)))]
    return Q(sum(scores),len(scores))

def one(i,k,label,other=None):
    values=[]
    for j,ok in enumerate(G[i]):
        if not ok:continue
        e,g=sample(i,j,k)
        if label=='E':v=Q(e)
        elif label=='H':v=Q(max((0,)+g))
        elif label=='equal':
            lengths=[len(sample(other,p,k)[1]) for p in range(3) if G[other][p]]
            v=brute(g,min(len(g),lengths[0]))
        else:v=brute(g,int(label[2:]))
        values.append(v)
    return sum(values)/len(values)

def series(i,label,other=None):
    mm=[];share=[]
    for d in ((0,1,2),)+DRAWS:
        keys=[k for k in d if k in (0,1,2)]
        num=sum(one(i,k,label,other) for k in keys)
        den=sum(one(i,k,'E') for k in keys)
        mm.append(num/len(keys));share.append(num/den)
    return mm,share

def pack(x):
    a=sorted(x[1:])
    def q(p):
        h=Q(len(a)-1)*p
        j=int(h)
        return float(a[j]+(h-j)*(a[j+1]-a[j]))
    return {'point':float(x[0]),'A95':[q(Q(1,40)),q(Q(39,40))],'invalid_draws':0}

def expected(a,b=None):
    vectors=a if b is None else [[u-v for u,v in zip(r,s)] for r,s in zip(a,b)]
    return {'mm':pack(vectors[0]),'fraction_E':pack(vectors[1])}

def oracle():
    labels=('E','H','rm1','rm3','rm7','rm15')
    doc={'n':3,'models':{},'pairs':{}}
    for i,m in enumerate(NAMES):
        doc['models'][m]={lab:expected(series(i,lab)) for lab in labels}
    for i,j in permutations(range(3),2):
        l=series(i,'equal',j);r=series(j,'equal',i)
        doc['pairs'][NAMES[i]+'-'+NAMES[j]]={
            'left_short_equal_long':[1,1,1],
            'delta':{lab:expected(series(i,lab),series(j,lab)) for lab in labels},
            'equal_budget':{'left':expected(l),'right':expected(r),'delta':expected(l,r)}}
    return doc

def deviations(x,y):
    if type(x) is not type(y):return [float('inf')]
    if isinstance(x,dict):return [v for k in x for v in deviations(x[k],y[k])] if x.keys()==y.keys() else [float('inf')]
    if isinstance(x,list):return [v for u,w in zip(x,y) for v in deviations(u,w)] if len(x)==len(y) else [float('inf')]
    if type(y) is float:return [abs(x-y)]
    return [0. if x==y else float('inf')]

ref,b,M,pin=fixture()
def run(r=ref,v=b,d=M,h=pin,candidate=None):
    return t._overall(r,v,d,h,True,candidate)
def modify(**fields):
    m=NAMES[0];s=b[m][0]
    row=replace(s.rows[-1],**fields)
    return {**b,m:(replace(s,rows=s.rows[:-1]+(row,)),)+b[m][1:]}

output=run()
got=json.loads(output)
want=oracle()
check('joint support',got['n'],3)
for k in ('models','pairs'):
    errors=deviations(got[k],want[k])
    print(k,'number of leaves',len(errors))
    close(k+' all points ratios paired quantiles and relations max error',max(errors),0.)
check('byte acceptance',run(candidate=output)==output,True)
reject('same size wrong key','bijection',lambda:run(v=modify(key='z')))
reject('fold substitution','fold',lambda:run(v=modify(fold=4)))
reject('wrong intersection','intersection',lambda:run(r=replace(ref,common=('a','c'))))
reject('fourth model','three',lambda:run(v={**b,'other':()}))
reject('missing R','menu',lambda:run(v=modify(legal=(('out','in0'),))))
reject('wrong eligibility','mask',lambda:run(v=modify(eligible=False)))
reject('gate flip','seed',lambda:run(r=replace(ref,gates={**ref.gates,'AutoBot':(True,True,True)})))
bad=M.copy();bad[0,0]=1
reject('different draw','draw-id',lambda:run(d=bad))
seeds=b['NDPNet']
reject('different seed pin','seed-draw',lambda:run(v={**b,'NDPNet':(replace(seeds[0],bootstrap='wrong'),)+seeds[1:]}))
reject('extra field','aggregate-only',lambda:run(candidate=t.exact_payload({**got,'row':0})))
print('T2 property 1 PASS')
pair=got['pairs']['AutoBot-NDPNet']
close('mean H after gate',got['models']['AutoBot']['H']['mm']['point'],11/3)
close('mean matched left',pair['equal_budget']['left']['mm']['point'],26/9)
close('mean matched right',pair['equal_budget']['right']['mm']['point'],40/9)
close('direct matched difference',pair['equal_budget']['delta']['mm']['point'],-14/9)
def false_candidate(tag,where,wrong):
    v=json.loads(output)
    for k in where[:-1]:v=v[k]
    trial=json.loads(output)
    node=trial
    for k in where[:-1]:node=node[k]
    node[where[-1]]=wrong
    reject(tag,'aggregate-only',lambda:run(candidate=t.exact_payload(trial)))

# Mean of three window budgets (2,2,3) rounded down also draws 2 on tied c.
# On the right the mean changes because 2 of 3 can miss the best replacement.
fixed=sum(sum(brute(sample(1,j,k)[1],2) for j in range(3))/3 for k in range(3))/3
prefix=('pairs','AutoBot-NDPNet','equal_budget')
false_candidate('average budget',prefix+('right','mm','point'),float(fixed))
false_candidate('short always left',prefix+('left','mm','point'),11/3)
false_candidate('drop nonpositive',('models','AutoBot','rm1','mm','point'),(5+4+0)/3)
false_candidate('maximize after seed mean',('models','AutoBot','H','mm','point'),(2+6+0)/3)
for m in (1,3,7,15,777,1003):
    val,weight=t.rand_m([17]+[-1]*1002,m)
    close('long one positive m='+str(m),val,17*m/1003)
    close('weight m='+str(m),weight,1.)
print('T2 property 2 PASS')
close('H/E',got['models']['AutoBot']['H']['fraction_E']['point'],11/60)
false_candidate('H denominator',('models','AutoBot','H','fraction_E','point'),1.)
false_candidate('mean ratios',('models','AutoBot','H','fraction_E','point'),(5/10+6/20+0)/3)
endpoint=got['models']['AutoBot']['H']['mm']['A95'][0]-got['models']['NDPNet']['H']['mm']['A95'][0]
false_candidate('subtract endpoints',('pairs','AutoBot-NDPNet','delta','H','mm','A95',0),endpoint)
invalid=M.copy();invalid[0]=[3,4,3,4,3]
def fresh(v,d):
    h=t.draw_pin(d)
    return json.loads(run(v={**v,'NDPNet':tuple(replace(x,bootstrap=h) for x in v['NDPNet'])},d=d,h=h))
empty=fresh(b,invalid)['models']['AutoBot']['H']['mm']
check('empty resample',[empty['invalid_draws'],empty['A95']],[1,None])
zero=tuple(replace(s,rows=tuple(replace(row,native=0.) for row in s.rows)) for s in b['AutoBot'])
z=fresh({**b,'AutoBot':zero},M)['models']['AutoBot']['H']
check('zero E ratio',z['fraction_E'],dict(point=None,A95=None,invalid_draws=5))
check('zero E gain retained',z['mm']['point'],0.)
print('T2 property 3 PASS')
