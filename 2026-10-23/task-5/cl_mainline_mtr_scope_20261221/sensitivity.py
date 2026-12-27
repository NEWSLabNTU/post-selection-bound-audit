"""Secondary algebra on released means, no dependent trial is treated as independent."""
from pathlib import Path
from datetime import datetime,timedelta
from hashlib import sha256
import math, itertools,csv
z=Path(__file__).resolve().parent
out=[]
def emit(*args):out.append(" ".join(str(q) for q in args))
d=list(csv.DictReader((z/'STRATA.tsv').read_text().splitlines(),delimiter='\t'))
def at(panel,seed,q,r):
 label=['L=1-26','L=27-52','L>=53'][r]
 row,=[x for x in d if x['panel']==panel and x['seed']=='2026100'+str(seed) and x['stratum']==f'Q{q}|{label}']
 return {k:float(v) for k,v in row.items() if k not in ['stratum','panel','yS','yN']}
def interval(pairs):
 # log(H2 / H1) > alpha log(J2 / J1). Solve all inequalities together.
 lo,hi=-math.inf,math.inf
 for a,b in pairs:
  x=math.log(b['J']/a['J']);y=math.log(b['H']/a['H'])
  if x>0:hi=min(hi,y/x)
  elif x<0:lo=max(lo,y/x)
  else:assert y>0
 return lo,hi
for c in ('P_diff','actual_J'):
 cells=[[at(c,s,q,k) for k in range(3)] for s in (6,7,8) for q in range(1,6)]
 pairs=[(a,b) for a,_,b in cells]
 adj=[p for a,m,b in cells for p in [(a,m),(m,b)]]
 all_pairs=list(itertools.product((a for a,m,b in cells),(b for a,m,b in cells)))
 emit(c,'low vs high; low to middle & middle to high; all 225 cross-cell pairs. Open alpha intervals, lo>=hi = empty')
 emit(interval(pairs),interval(adj),interval(all_pairs))
 emit('min high R minus max low R',min(b['R']-a['R'] for a,b in all_pairs))
 for lab,r in [('Q1..4',[p for i,p in enumerate(pairs) if i%5!=4]),('Q5',pairs[4::5])]:
  for name in ['H','R','J','S','N','W','rS','rN','WJ']:
   delta=[b[name]-a[name] for a,b in r]
   emit(c,lab,name,'high > low',sum(x>0 for x in delta),'of',len(r),'deltas',*[round(x,6) for x in delta])
 for key,seq in [('pair',pairs),('adjacent',adj)]:
  for a in [0,0.5,1,1.5,2]:
   ratio=[(j['H']/i['H'])*(i['J']/j['J'])**a for i,j in seq]
   emit(key,'alpha',a,'increasing',sum(x>1 for x in ratio),'of',len(ratio),'min ratio',min(ratio))
 # Simultaneous signs when J rises or falls, separately
 for positive in (True,False):
  r=[(a,b) for a,b in pairs if (b['J']>a['J'])==positive]
  emit('deltaJ positive',positive,'n',len(r),'delta H positive',sum(b['H']>a['H'] for a,b in r))
# Construct residuals prediction minus truth. Same +x step and same probability of a positive projection, for each of 30 identical frames.
for pair in [[(-2,0),(.1,10)],[(-2,0),(2,0)],[(-.1,0),(2,0)]]:
 v=[math.hypot(x,y)-math.hypot(x+1,y) for x,y in pair]
 emit('residuals',pair,'step (+1,0), projected sign correct on half, mean ADE gain',sum(v)/2)
# Timing from released administrative snapshots only. No extrapolation is a bound on runtime.
s=z.parent/'cl131_post_seed2_tools/phase_b/ssh_log'
t=[]
for n in (10203,10282,10286,10293):
 b=(s/(str(n)+'_10.4.42.241')/'stdout.txt').read_bytes()
 rows=b.decode('utf8').splitlines()
 stamp=datetime.strptime(rows[0].split()[0],'%Y-%m-%dT%H:%M:%S%z')
 marks=int(next(v for v in rows if v.startswith('GROUP_MARKERS ')).split()[1])
 emit('status',n,sha256(b).hexdigest(),stamp,marks)
 t.append((stamp,marks))
end,num=t[-1]
for start,base in t[:-1]:
 sec=(end-start).total_seconds()/(num-base)
 eta=end+timedelta(seconds=(107-num)*sec)
 emit('seconds/marker',sec,'from',base,'marker 107',eta,'+ training proxy only',eta+timedelta(hours=12),eta+timedelta(hours=16))
target=z/'SENSITIVITY.txt'
b=('\n'.join(out)+'\n').encode()
if target.exists():assert b==target.read_bytes()
else:target.write_bytes(b)
print(sha256(b).hexdigest())
