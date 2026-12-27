from types import SimpleNamespace as NS
import importlib.util,copy
def load(name,p):
 spec=importlib.util.spec_from_file_location(name,p)
 m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m)
 return m
P=load("paired_review",R/'auto/paired_review.py')
SI=load("stat_inference",identify("XA20"))
DB=load('day_bands',identify('XA19'))
PA=load("postlabel_analysis",identify('XA13'))
SYSTEMS=P.SEEDS
exec('\n'.join(doc('XA12')[217:248]))
n=100
pop=NS(n=n,keys=list(range(n)),vday=['d%02d'%(i//4)for i in range(n)],city=[DB.CITIES[i//20]for i in range(n)],vehicle=['g%d'%(i//4%7)for i in range(n)],date=['s%d'%(i//4%6)for i in range(n)],recording=[i//2 for i in range(n)])
tabx=Tables(pop,NS(PA=PA,SI=SI,DB=DB))
rng=P.np.random.default_rng(123)
x={s:{k:rng.uniform(4,12,n) for k in ['N6','S','C-med','S_2','S_3','S_5']} for s in SYSTEMS}
def arm(k):return {s:x[s][k] for s in SYSTEMS}
table=tabx.bands({'S_%d-%s'%(k,r):tabx.series(arm(r),arm('S_%d'%k))for k in P.KS for r in ('S','N6','C-med')})
assert P.crosscheck(pop,x,table,tabx)
def obj(p,a,z,second=True):
 b=dict(usable=True,low=a,high=z)
 return {'average':dict(point=p,day=b,cluster=b.copy() if second else dict(usable=False,reasons=['test']))}
d=P.D
neg=obj(.2,-1,d-.1);eq=obj(.5,-1,d);pos=obj(d,.2,d+.5)
def result(*rows):return P.verdict(dict(zip(('S_2-N6','S_3-N6','S_5-N6'),rows)))[0]
assert result(pos,neg,neg)=='positive'
assert result(obj(d,0,d),neg,neg)=='undetermined'
assert result(neg,neg,neg)=='negative'
assert result(neg,neg,eq)=='undetermined'
assert result(neg,obj(.2,-1,d-.1,False),neg)=='undetermined'
assert result(pos,obj(.2,-1,d-.1,False),neg)=='positive'
a=copy.deepcopy(pos);a['average']['cluster']['low']=0
b=copy.deepcopy(pos);b['average']['day']['low']=0
assert result(a,b,neg)=='undetermined'
for f in [lambda:result(neg,obj(1,2,1),neg),lambda:result(obj(d,.1,d-.1),neg,neg)]:
 try:f()
 except ValueError:pass
 else:raise AssertionError()
table['S_5-S']['average']['point']+=1e-9
try:P.crosscheck(pop,x,table,tabx)
except ValueError:pass
else:raise AssertionError()
out('auto/PAIR_MATH.txt','PC only. Constructed arithmetic. No evaluator invocation, labels, Q6, model or operational permission.\n100 invented pairs, 25 days, 5 cities, 3 systems and their mean, 9 contrasts, 10000 city-stratified replicates. 36 points, both band availability and all available endpoints and SE exactly matched. Changed descriptive point rejected.\n7 verdict checks and 2 integrity rejections passed. No operational test.\n')
print('OK')
