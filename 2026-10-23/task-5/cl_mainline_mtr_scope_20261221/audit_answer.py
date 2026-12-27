"""Independent checks of selected claims of the external report. Read only existing released aggregates."""
from pathlib import Path
import json,math,hashlib,sys
z=Path(__file__).resolve().parent
h=z.parent/'cl999_heldout_protected_build_prep/exec_glue/cl999h'
manifest=(h/'SHA256SUMS_SUMMARIES_CL999H_02.txt').read_text(encoding='utf-8-sig')
log=[]
def put(*a):
 log.append(' '.join(str(i) if not isinstance(i,float) else f'{i:.10f}' for i in a))
def obj(f):
 prefix='registered/'+f
 b=(h/'summaries'/prefix).read_bytes()
 digest=hashlib.sha256(b).hexdigest()
 assert digest+' *'+prefix in manifest
 put(f,digest)
 return json.loads(b)
D=obj('difficulty.json')['P_diff'];T=obj('contrasts_theta.json.indexed')['tables']
assert set(D)=={'20261006','20261007','20261008','average_same_name_cells'}
D={k:v for k,v in D.items() if k.isnumeric()}
R=obj('action_rates.json');M=obj('matching_rates.json');O=obj('o16.json');A=obj('o10.json')
def eq(x,y):assert math.isclose(x,y,abs_tol=1e-9,rel_tol=1e-10),(x,y)
def integer(x):
 r=round(x);eq(r,x);return r
G=[]
for s in sorted(D):
 v=D[s]
 assert not v['unavailable'] and not v['suppressed']['cells']
 for j in range(1,6):
  cells=[]
  for k in ('L=1-26','L=27-52','L>=53'):
   a=v['cells'][f'Q{j}|{k}']
   keys=['J_native','C-med - S0','N6 - C-med','S - N6','H_native']
   c=a['counts']
   for f in [a[key] for key in keys]+[a['S_rate']['day_equal']]:
    assert all(f[i]==c[i] for i in ('windows','days','recordings'))
   J,B,Y,d,H=[a[x]['value'] for x in keys]
   r=a['S_rate']['day_equal']['value'];X=Y+d;K=J-B
   assert K>0 and r>0
   cells.append(dict(J=J,H=H,K=K,r=r,X=X,Y=Y,d=d,per=X/r,SK=X/K,NK=Y/K,WK=d/K))
  G.append(cells)
  if j==5:
   x,y=cells[0],cells[2]
   for f in ('J','K','H','r','X','per','Y','d'):put(s,'Q5',f,'low high change',x[f],y[f],y[f]-x[f])
   put(s,'Q5 high/low per S action',y['per']/x['per'])
   rate_term=(y['r']-x['r'])*(y['per']+x['per'])/2
   amount_term=(y['per']-x['per'])*(y['r']+x['r'])/2
   eq(rate_term+amount_term,y['X']-x['X'])
   put(s,'S composition frequency term, payoff per active term',rate_term,amount_term)
for name in ['H','X','Y','d','SK','NK','WK']:
 put(name,'higher, strictly increasing',sum(u[name]<w[name] for u,v,w in G),sum(u[name]<v[name]<w[name] for u,v,w in G))
def mean(a):return sum(a)/len(a)
rms=[]
for s in sorted(D)+['average']:
 def pt(k):return T[k][s]['point']
 item=T['S-allocation'][s];n=item['day']['n_days']
 assert n==243 and item['cluster']['usable']
 diff=pt('S-allocation');z1=pt('S-N6')-pt('S-W-S-system');z2=pt('S-N6')-pt('S-W-S-recording')
 eq(diff,z2-z1)
 v=(n-1)*item['cluster']['components'][2]
 rm=math.hypot(math.sqrt(v),diff)
 bound=(z1+z2-rm)/2
 rms.append(bound)
 put(s,'S-allocation mean, c3, rms',diff,item['cluster']['components'][2],rm,'G-N, R-N',z1,z2,'lower upper for worst-average',bound,min(z1,z2))
put('relax to a separate choice on every day AND seed, Cauchy lower bound only',mean(rms[:3]))
s='20261008'
assert O[s]['counts']==dict(zip(('1_empty_bucket','2_nonfinite_projection','3_signed_zero','4_finite_nonzero'), [0,0,0,4081]))
assert O[s]['s_best_score_nonfinite']==A[s]['P_diff_unavailable']==0
q=[D[s]['margins'][f'Q{i}|all L'] for i in range(1,6)]
n=[a['counts']['windows'] for a in q]
act=[integer(a['S_rate']['raw']*b) for a,b in zip(q,n)]
ns,nn=[R[s]['W-'+arm+'-system']['acted'] for arm in ('S','N6')]
assert sum(n)==4081 and sum(act)==ns==R[s]['S']['acted']
hi=sum(n[2:]);assert hi<nn<ns<hi+n[1]
ov=ns-M[s]['S']['system']['not_selected'];o2=ov-sum(act[2:])
x=ns-hi;y=nn-hi;abst=x-o2
put('08 n',n,'S acted',act,'high Q3-5',hi,'Q2 quotas',x,y,'overlap overall,Q2',ov,o2,'inactive S in Q2 W-S',abst)
assert (x,y,abst)==(652,567,238)
put('sharp count range for S-active in extra 85 using these margins',max(0,x-y-abst),min(x-y,o2))
# The five-bin allocation proof requires a common full eligible pool and stable tie order (actions 65-83,187-213).
for seed in sorted(D):
 x=R[seed]['W-S-system'];y=R[seed]['W-N6-system']
 diff=pt0=T['S-N6'][seed]['point']-T['S-W-S-system'][seed]['point']+T['N6-W-N6-system'][seed]['point']
 mass=x['day_equal_rate']-y['day_equal_rate']
 put(seed,'common count, total contrast, excess mass signed, tie threshold on exclusive subset of longer strategy',min(x['acted'],y['acted']),pt0,mass,diff/mass)
coarse=math.sqrt(2)*(16*917.7704+125+(6494-141)*.1)/5858
put('External count-only upper, 07 W1/H, conditional 24.401 W1/H, W2',coarse,math.sqrt(2)*(5*917.7704+11*24.401+125+635.3)/5858,2*math.sqrt(2)*(5*917.7704+11*24.401+125+310.6)/5858)
put('external ratios 3056/3057 and 2717/3057',3056/3057,2717/3057)
new=('\n'.join(log)+'\n').encode()
target=z/'EXTERNAL_CHECK.txt'
if target.exists():assert new==target.read_bytes()
else:target.write_bytes(new)
print(hashlib.sha256(new).hexdigest())
print('\n'.join(log[6:]))
