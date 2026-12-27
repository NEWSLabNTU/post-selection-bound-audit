"""For the discussion only. Input restricted to the released REGISTERED aggregate difficulty table.
Run python -IB cl_mainline_mtr_scope_20261221/strata.py. No sampled data or fitting.
"""
from pathlib import Path
from statistics import mean
from math import log,isclose
import hashlib,json,sys
p=Path(__file__).resolve().parent
h=p.parent/'cl999_heldout_protected_build_prep/exec_glue/cl999h'
name='registered/difficulty.json'
sha=lambda b:hashlib.sha256(b).hexdigest()
body=(h/'summaries'/name).read_bytes()
assert sha(body)+' *'+name in (h/'SHA256SUMS_SUMMARIES_CL999H_02.txt').read_text(encoding='utf-8-sig')
d=json.loads(body)
S=['20261006','20261007','20261008']
L=['L=1-26','L=27-52','L>=53']
Q=['Q'+str(i) for i in range(1,6)]
fmt=lambda x:f'{x:.9f}' if isinstance(x,float) else str(x)
out=[]
def logline(*a):out.append(' '.join(map(fmt,a)))
def put(name,x):
 b=('\n'.join(x)+'\n').encode()
 a=p/name
 if a.exists():assert a.read_bytes()==b
 else:a.write_bytes(b)
 print(name,len(b),sha(b))
def measures(c):
 n=c['counts']['windows'];days=c['counts']['days']
 assert n>=30 and days>=5
 def u(v):
  assert v['windows']==n and v['days']==days and v['recordings']==days
  return v['value']
 j,H,b,g,w=(u(c[k]) for k in ('J_native','H_native','C-med - S0','N6 - C-med','S - N6'))
 r,t=[u(c[a+'_rate']['day_equal']) for a in ('S','N6')]
 r0,t0=[c[a+'_rate']['raw'] for a in ('S','N6')]
 assert j>0 and 0<=H<=j and r>=0 and t>0
 x=g+w
 if r==0:assert abs(x)<1e-9
 return dict(n=n,days=days,J=j,H=H,oracleResidual=j-H,B=b,S=x,N=g,W=w,Sn=x+b,Nn=g+b,R=H/j,SJ=x/j,NJ=g/j,WJ=w/j,BJ=b/j,SnJ=(x+b)/j,NnJ=(g+b)/j,rS=r,rN=t,rawS=r0,rawN=t0,yS=x/r if r else float('nan'),yN=g/t)
logline('Python',sys.version.split()[0],name,sha(body),'only. H/J ratio of weighted means, not mean of individual ratios. No weighting by marginal window counts.')
table=[]
for k in ['P_diff','actual_J']:
 logline('PANEL',k)
 G=[];A=[];B=[]
 for s in S:
  z=d[k][s]
  assert not z['unavailable'] and not z['suppressed']['cells']
  cells=z['cells'];m=z['margins']
  assert sum(t['counts']['windows'] for t in cells.values())==4081
  u={key:measures(t) for key,t in (cells|m).items()}
  for a,r in u.items():
   if not table:table.append('\t'.join(['panel','seed','stratum']+list(r)))
   table.append('\t'.join([k,s,a]+list(map(fmt,r.values()))))
  for q in Q:
   G.append([u[q+'|'+l] for l in L])
  qmar=[u[q+'|all L'] for q in Q];lmar=[u['all Q|'+l] for l in L]
  A.append(qmar);B.append(lmar)
  qv=[a['R'] for a in qmar]; lv=[a['R'] for a in lmar]
  rng=lambda a:max(a)/min(a)
  logline(s,'Q',*qv,'max absolute relative deviation vs unweighted Q mean',max(abs(x/mean(qv)-1) for x in qv),'Qmax/min',rng(qv),'Lhigh/low',lv[-1]/lv[0])
  for a in ['J','H','R','S','N','W','SJ','NJ','WJ','SnJ','NnJ','rS','rN','yS','yN']:
   logline(s,'L',a,*[x[a] for x in lmar])
  logline(s,'high vs low L over Q | min(high) vs max(middle) and min(middle) vs max(low)',
           min(t[2]['R'] for t in G[-5:]),max(t[1]['R'] for t in G[-5:]),min(t[1]['R'] for t in G[-5:]),max(t[0]['R'] for t in G[-5:]))
  for a in ['R','H','J','S','N','W','SJ','NJ','WJ']:
   logline(s,'equal weight over five cell means (not formal)',a,*[mean(t[j][a] for t in G[-5:]) for j in range(3)])
 for a in list(G[0][0])[2:]:
  triplets=[tuple(t[a] for t in row) for row in G if all(t[a]==t[a] for t in row)]
  if len(triplets)<15:logline('valid triples only',a,len(triplets))
  logline('trend',a,'strict_up strict_down high>low high<low min/max_diff',
          sum(x<y<z for x,y,z in triplets),sum(x>y>z for x,y,z in triplets),sum(x<z for x,y,z in triplets),sum(x>z for x,y,z in triplets),min(c-a for a,b,c in triplets),max(c-a for a,b,c in triplets))
 logline('per row: seed Q, R_low R_mid R_high R_hi/lo, Hdiff Jdiff, ratio_diff due_H due_inverseJ, Wdiff Sdiff Ndiff, SJdiff NJdiff')
 for i,(a,b,c) in enumerate(G):
  dh=c['H']-a['H'];dj=c['J']-a['J']
  partH=dh*(1/c['J']+1/a['J'])/2
  partJ=(c['H']+a['H'])*(1/c['J']-1/a['J'])/2
  assert isclose(partH+partJ,c['R']-a['R'],abs_tol=1e-13)
  logline('row',S[i//5],Q[i%5],a['R'],b['R'],c['R'],c['R']/a['R'],dh,dj,c['R']-a['R'],partH,partJ,*[c[x]-a[x] for x in ['W','S','N','SJ','NJ']])
 logline('min_adj_diff',min(min(b['R']-a['R'],c['R']-b['R']) for a,b,c in G),'min_high/low',min(c['R']/a['R'] for a,b,c in G))
 logline('Q-high-L vs Q-low-L: H+,J-',sum(c['H']>a['H'] and c['J']<a['J'] for a,b,c in G),'H+,J+',sum(c['H']>a['H'] and c['J']>a['J'] for a,b,c in G))
 logline('upper conditional S,N yields',max(t['yS'] for l in G for t in l),max(t['yN'] for l in G for t in l))
 logline('all low-L max vs high-L min',max(t[0]['R'] for t in G),min(t[2]['R'] for t in G))
 for q in Q:
  row=G[Q.index(q)::5]
  logline(q,'mean over three within-seed ratios',*[mean(g[j]['R'] for g in row) for j in range(3)])
put('STRATA.txt',out);put('STRATA.tsv',table)
