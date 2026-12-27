"""Registered aggregate records only. No calendar- or vehicle-level records loaded.
Pairing cannot be reconstituted from marginal endpoint estimates. Envelopes use components, not endpoints.
"""
from pathlib import Path
from math import sqrt,fsum,isclose
from statistics import mean
from hashlib import sha256
import json,sys
p=Path(__file__).resolve().parent
h=p.parent/'cl999_heldout_protected_build_prep/exec_glue/cl999h'
name='registered/contrasts_theta.json.indexed'
raw=(h/'summaries'/name).read_bytes()
sha=lambda b:sha256(b).hexdigest()
assert sha(raw)+' *'+name in (h/'SHA256SUMS_SUMMARIES_CL999H_02.txt').read_text(encoding='utf-8-sig')
q6=(p.parent/'cl131_post_seed2_tools/phase_b/ssh_log/10200_10.4.42.241/stdout.txt').read_bytes()
supp=json.loads(q6.splitlines()[0])['supplement']['contribution_mm']
u=json.loads(raw);t=u['tables']
ids=['20261006','20261007','20261008']
log=[]
def ll(*v):log.append(' '.join(f'{x:.9f}' if isinstance(x,float) else str(x) for x in v))
ll(sys.version.split()[0],sha(raw),'Q6',sha(q6))
assert len(u['bundles'])==1
def eq(x,y):assert isclose(x,y,rel_tol=1e-10,abs_tol=1e-10),(x,y)
def check(a):
 day=a['day']; cl=a['cluster']
 assert day['index_sha256']==u['bundles'][0]['sha256'] and day['n_days']==243 and day['usable'] and cl['usable'] and cl['df']==26 and not cl['fallback']
 x,y,z=cl['components']
 eq(x+y-z,cl['se']**2)
 return (cl['high']-a['point'])/cl['se']
def diff(s,k,j):
 a,b=t[k][s],t[j][s]
 crit=check(a);eq(crit,check(b))
 g=a['point']-b['point']
 r=a['day']['se'];v=b['day']['se']
 c1,c2,c3=[sqrt(z) for z in a['cluster']['components']]
 d1,d2,d3=[sqrt(z) for z in b['cluster']['components']]
 # Upper for PSD components separately; component 3 is subtracted.
 hi=[(x+y)**2 for x,y in zip([c1,c2,c3],[d1,d2,d3])]
 lo=[(x-y)**2 for x,y in zip([c1,c2,c3],[d1,d2,d3])]
 pos=hi[0]+hi[1]-lo[2]
 fallback_possible=lo[0]+lo[1]-hi[2]<=0
 ub=sqrt(max([pos]+(hi if fallback_possible else [])))
 marginal=a['cluster']['se']+b['cluster']['se']
 ll(s,k,'minus',j,'g',g,'day analytic SE bounds',abs(r-v),r+v,'abs(g)/maxSE',abs(g)/(r+v),'CGM marginal-sum',marginal,'component-safe max',ub,'abs(g)/upper',abs(g)/ub,'fallback not ruled out',fallback_possible,'t',crit,'g/crit',g/crit)
 ll('existing bands difference rectangles day cluster',
    *[z for n in ['day','cluster'] for z in (a[n]['low']-b[n]['high'],a[n]['high']-b[n]['low'])])
 if s=='average':
  # Day covariance threshold for a symmetric *normal approximation*, not the registered studentized procedure.
  nd=2.497705474412374
  ll('day normal correlation cutoff only', (r*r+v*v-(g/nd)**2)/(2*r*v),'cluster covariance cutoff assuming no fallback',(a['cluster']['se']**2+b['cluster']['se']**2-(g/crit)**2)/2)
 return g
for s in ids+['average']:
 val=lambda k:t[k][s]['point']
 N=val('N6-C-med');S=val('S-C-med')
 eq(S-N,val('S-N6'))
 U=val('S-A-S')
 gt=[val('S-W-S-'+x) for x in ('system','recording')]
 gn=[val('N6-W-N6-'+x) for x in ('system','recording')]
 for g,k in [(gt,'S'),(gn,'N6')]:eq(g[0]-g[1],val(k+'-allocation'))
 W=[S-x for x in gt]; V=[N-x for x in gn]
 ll('means',s,'S N W2 SWs SWr NWs NWr UminusC',S,N,S-N,*W,*V,S-U)
 for j in ('S-W-S-system','S-W-S-recording','S-A-S'):
  diff(s,'S-N6',j)
  if j!='S-A-S':
   diff(s,'S-A-S',j)
 da=mean(supp[j]['D_A'] for j in ids) if s=='average' else supp[s]['D_A']
 ll(s,'D_A',da,'masked A-S vs actual N6 (all-window denominator)',da-U,'full A-S vs actual N6',S-U-N,'off',S-N-da)
ll('CGM nonnorm counterexample. 2 vehicles x 2 days complete. Use row effect + chessboard and row effect - chessboard. No fallback.')
def se(x):
 z=[i-mean(x) for i in x]
 v=2*((z[0]+z[1])**2+(z[2]+z[3])**2)/16
 d=2*((z[0]+z[2])**2+(z[1]+z[3])**2)/16
 c=4/3*sum(y*y for y in z)/16
 assert v+d-c>0
 return sqrt(v+d-c)
a=[2,0,-2,0];b=[0,-2,0,2];g=[v-w for v,w in zip(a,b)]
ll('A B A-B SE',se(a),se(b),se(g))
assert se(a)+se(b)<se(g)
# A masked gain is measurable only from the supplement, not from the 12 marginal records alone.
ll('N6 fixed-step examples, same 50/50 sign accuracy and same decision score, loss = abs(error), move +1, error = prediction minus target')
for e in [(-2,0.1),(-2,2),(-0.1,2)]:
 vals=[abs(v)-abs(v+1) for v in e]
 ll('errors',*e,'gains',*vals,'mean',mean(vals))
ll('threshold for exclusive 85 = 2.3342661821 / 0.0176268861',2.3342661821/.0176268861)
ll('85 gains of 133, other 415 equal zero: unweighted mean of 500',85*133/500)
b=('\n'.join(log)+'\n').encode()
f=p/'PAIRED.txt'
if f.exists():assert f.read_bytes()==b
else:f.write_bytes(b)
print(f.name,sha(b))
