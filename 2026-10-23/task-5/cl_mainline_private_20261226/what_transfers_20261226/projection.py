"""Finite constructions and recomputation from named approved summary rows. Millimetres, no RNG."""
from pathlib import Path
from hashlib import sha256
from statistics import mean
from math import sqrt,dist,hypot
from itertools import permutations
import sys,json,re
print('Python',sys.version,'stdlib only')
t=Path(__file__).resolve().parents[2]
pins={"win":["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_WHAT_TRANSFERS_20261226.md","14fe109651d7c73fcc6727114ce6a77498c01b37232e4e09a5ed0dfd96bb2013"],"wcin":["cl_mainline_threeway_20261226/CLAIMS_JUDGEMENT_CODEX_WHAT_TRANSFERS_20261226_2.txt","c73ee7d791f460a5ea49bdf47c44ca9f55c6c3c65d83a72c8aea13a06065dfd0"],"zb":["cl_mainline_private_20261226/transfer_review_20261226/BOARD_TRANSFER_AND_MENU_20261226_r2.md","181e81f78bf81728d13077d13a2a479a17a955b83070afc00802e05d11a04780"],"zbc":["cl_mainline_private_20261226/transfer_review_20261226/CLAIMS_BOARD_TRANSFER_AND_MENU_20261226_r2.txt","4f4985ee6ea11cf948b5cd27b6600562b7f4062697a0f6996e7c9a9872458d9a"],"B":["cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],"zso":["cl_mainline_private_20261226/transfer_review_20261226/records/science.txt","b4ebde821ace15a57c9cb8cffcf21b0b94dbdd623cf2b925a813138bcdf63c46"],"zspr":["cl_mainline_private_20261226/transfer_review_20261226/records/spread.txt","4ba675e1562d8132c03dce6f1a1036ba8f321aaae69a2af7d4c2e380434dfc6c"],"Wread":["cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json","1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6"],"dp1":["cl1329_keyan11/deep_1225/deliv/DELIV_DEEPEN_B1_20261225_r2.md","8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463"],"dpcode":["cl1329_keyan11/deep_1225/deep_02.py","72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"],"b2a":["cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"],"b2code":["cl1329_keyan11/b2_1226/b2_item4_03.py","890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"],"Wsup":["cl_mainline_meeting_20261223/SUPPLEMENT.txt","78b4d9aa3ead0f26318004b6dd3fcd74462ce12932d9b00190f928410c0c7edc"],"u2spec":["cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md","bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254"],"c259":["cl259_direction_prior_selection_controls/code/cl259_core.py","1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"],"run259":["cl259_direction_prior_selection_controls/code/cl259_run.py","f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291"],"r259":["cl259_direction_prior_selection_controls/REPORT_CL259.md","0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37"],"WA":["cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md","73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff"],"R3":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md","e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"],"zin":["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_TRANSFER_SCALES_20261226.md","1965b59bbbd5c16a27c8a8ee4b96896e3f3786af9b00877c21b9c062884f278f"],"zt":["cl_mainline_private_20261226/transfer_scale_20261226/TRANSFER_SCALES_20261226_r2.md","679b391b16fd130e7abc50d8d7c89815bbc94dfb0f67ba6b3de3499be44cc1ae"],"wbook":["outputs/crossref143_20261226/Crossref_143_取文优先清单.xlsx","87a0b82f87e105b224460a9df34d9c940cea1196c9de0e5cbc6ef0548e62e07c"],"wl":["cl_mainline_private_20261226/what_transfers_20261226/records/literature.txt","e746e6127ddc133db5f817ef38cbc35667a6f3f9fbcbcee36bbd6ca7d5d0b4b0"],"zmat":["cl_mainline_private_20261226/transfer_review_20261226/same_gate.py","ba87cfd8eaa93e95734357f4a0eb96577468af26184089dd7ed5cbc7a59e0f01"]}
def compare(k,a,b):
 print(k,'observed',a,'expected',b)
 if a!=b:raise SystemExit(2)
def get(k):return t/pins[k][0]
for k,(p,h) in pins.items():
 compare(k,sha256((t/p).read_bytes()).hexdigest(),h)
for k in ('wo','wt'):
 p={'wo':'cl989_keyan3_dispatch_womd_open_readings/DISPATCH_CL989_WOMD_OPEN_READINGS.md','wt':'cl_mainline_coord_resume_20261226/takeover/RECEIPT_R5_FOUR_AND_WATCH_20261226_r3.md'}[k]
 print('supplementary',k,p,sha256((t/p).read_bytes()).hexdigest())
def read(k):return get(k).read_text('utf-8-sig').splitlines()
A=read('r259')
endpoints=[(r.split('|')[1].strip(),r.split('|')[4].strip()) for r in A[21:28]]
print('CL259 E7 and K6',A[27],A[26],sep='\n')
compare('CL259 rule 6.2.4',endpoints,[(f'K{x}','甲') for x in range(1,6)]+[('K6','乙'),('E7','甲')])
print('E7 point minus reference only (published precision)',3.239-3.18523)
m=['AutoBot','Wayformer','NDPNet']
pairs=list(permutations(range(3),2))
seeds=list(range(3))
inputs={k:{} for k in m}
UV={}
for l in read('zso'):
 if l in ['# '+n for n in m]:k=l[2:]
 if l.startswith('direction '):
  i,j=(int(x)-6 for x in l.split()[1].split('->'))
  h,f,d,p=map(float,l.split(' P ')[1].split(' D-I ')[0].split())
  inputs[k][i,j]=[h,f,d,p]
 if l.startswith('uniform U '):
  UV[k]=float(l.split()[2]),float(l.split(' V ')[1].split()[0])
common={}
idx={570:'NDPNet',764:'AutoBot',958:'Wayformer'}
with (t/'cl1329_keyan11/deep_1225/l241/deep_read_02_call03.txt').open(encoding='utf-8-sig') as handle:
 for n,row in enumerate(handle,1):
  if n in idx:
   compare('C_COMMON '+str(n),row.split()[:2],['C_COMMON',idx[n]])
   common[idx[n]]=float(row.split('common_mean=')[1].split()[0])
  if n>=958:break
print('common from existing approved results',common)
def fmt(a):return ' '.join('%.10g'%v for v in a)
for k,rows in inputs.items():
 print('Model',k)
 compare('directions',sorted(rows),pairs)
 H,F,D,P=(mean(v[l] for v in rows.values()) for l in range(4))
 tf,td,tp=[mean(v[l]/v[0] for v in rows.values()) for l in (1,2,3)]
 print('amounts H F D P D-F P-D H-P',fmt([H,F,D,P,D-F,P-D,H-P]))
 print('share of means F/H (D-F)/H (P-D)/H 1-P/H and P/H pct',fmt([100*x/H for x in [F,D-F,P-D,H-P,P]]))
 print('mean of target-specific ratios F D P pct',fmt([100*z for z in [tf,td,tp]]))
 a=[v[3]/v[0] for v in rows.values()]
 print('Path min max range pct',fmt([100*min(a),100*max(a),100*(max(a)-min(a))]))
 print('D-I,/2 and H-P over P-I',fmt([D-F,(D-F)/2,(H-P)/(P-F)]))
# Unconditional (even on no-op) source output copy: compute both estimands on the actual AB aggregate, not a policy score.
e=json.loads(get('Wread').read_text('utf-8-sig'))['thresholds']
compare('AB support',e['m_mm_provenance']['n'],5858)
E=[e['E_mean_mm'][str(20261006+i)] for i in seeds]
R=inputs['AutoBot']
H=[mean(R[i,j][0] for i in seeds if i!=j) for j in seeds]
B=[x-y for x,y in zip(E,H)]
C=[E[j]-B[i] for i,j in pairs]
print('AB native, optimum',fmt(E),fmt(B))
print('AB unrestricted source optimum copy')
for (i,j),c in zip(pairs,C):
 print('%d>%d'%(6+i,6+j),'amount,target fraction pct,copy minus path',fmt([c,100*c/H[j],c-R[i,j][3]]))
print('AB ratio of means then mean of ratios percent',fmt([100*mean(C)/mean(H),100*mean(c/H[j] for (i,j),c in zip(pairs,C))]))
print('AB lower bound on distance by direction Jensen',mean(abs(c-R[i,j][3]) for (i,j),c in zip(pairs,C)))
compare('balanced unrestricted ratio identity 1e-12',abs(mean(C)/mean(H)-1)<1e-12,True)
# Two fits. Native scalar, available alternative. No source action when best is tied.
for work in [[(2.,1.),(1.,1.)],[(2.,1.),(1.,2.)]]:
 gains=[];gaps=[];act=[];copies=[];offs=[];H=[]
 for i,j in ((0,1),(1,0)):
  a,w=work[i]; b,o=work[j]; on=w<a; z=o if on else b
  H.append(max(0,b-o));gains.append(b-z)
  gaps.append(abs(z-min(a,w)));act.append(abs(z-min(a,w)) if on else 0.)
  copies.append((b-w) if on else 0.);offs.append(b-a if on else 0.)
 print('toy no-op',work,'H-P, average full distance, whole-weight on distance, gated direct copy, c',fmt([mean(H)-mean(gains),mean(gaps),mean(act),mean(copies),mean(offs)]))
# 3 systems, per-cell scaled construction. 140 artificial physical keys. All future coordinates zero.
# A two-dimensional prediction repeated for all 30 frames. No underlying traffic semantics.
# For each fit create 3 transfer keys, 3 displacement and 3 path keys (unused diagonal on latter two),
# 1 common key, 63 positive and 67 loss fillers. The two unused diagonal slots are also losses.
u=[(1.,0.),(-.5,sqrt(3)/2),(-.5,-sqrt(3)/2)]
def mul(x,u):return tuple(x*a for a in u)
def minus(x,y):return tuple(a-b for a,b in zip(x,y))
def length(v):return hypot(*v)
def synth(name,mode):
 rows=inputs[name];U,V=UV[name];C=common[name]
 H=[mean(rows[i,j][0] for i in seeds if i!=j) for j in seeds]
 r=120.
 E=[r+h for h in H]
 natives=[mul(e,uj) for e,uj in zip(E,u)]
 A=[]; qs={}
 for j in seeds:
  gains=[None]*140;xyz=[None]*140
  for i in seeds:
   if i==j:
    gains[i]=H[j];xyz[i]=mul(r,u[j]);continue
   _,f,d,p=rows[i,j]
   if mode!='observed':p=d+float(mode)*(H[j]-d)
   qs[i,j]=p
   gains[i]=f;xyz[i]=mul(f-E[j],u[j])
   z=minus(natives[j],mul(-H[i],u[i]))
   gains[3+i]=d;xyz[3+i]=mul((E[j]-d)/length(z),z)
   gains[6+i]=p;xyz[6+i]=mul(E[j]-p,u[i])
  gains[9]=C
  plus=(140*V-sum(v for v in gains if v is not None))/63
  loss=(140*(U-V))/69
  for q in range(10,73):gains[q]=plus
  for q in range(140):
   if gains[q] is None:gains[q]=loss
   if xyz[q] is None:xyz[q]=mul(gains[q]-E[j],u[j])
  A.append(xyz)
 T=range(140)
 G=[[E[j]-length(a) for a in A[j]] for j in seeds]
 pick=[max(T,key=G[j].__getitem__) for j in seeds]
 hh=[G[i][pick[i]] for i in seeds]
 us=[mean(g) for g in G];vs=[mean(max(0,v) for v in g) for g in G]
 cs=max(mean(G[j][q] for j in seeds) for q in T)
 diffs=[abs(a-b) for a,b in zip(hh+us+vs+[cs],H+[U]*3+[V]*3+[C])]
 gain=[]; gate=True;deltas=[];near=[]
 for i,j in pairs:
  a=pick[i];w=A[i][a];dd=minus(w,natives[i])
  b=min(T,key=lambda q:dist(minus(A[j][q],natives[j]),dd))
  c=min(T,key=lambda q:dist(A[j][q],w))
  gate=gate and (a,b,c)==(i,3+i,6+i)
  f,d,p=G[j][a],G[j][b],G[j][c];gain.append((f/H[j],d/H[j],p/H[j]))
  deltas.append(abs(p-qs[i,j]));near.append(dist(A[j][c],w))
  diffs.extend([abs(f-rows[i,j][1]),abs(d-rows[i,j][2])])
 print(name,mode,'derived keys',gate,'H/F/D/C/U/V largest deviation',max(diffs),'P vs construction maximum error',max(deltas),'observed F D P pct',fmt([100*mean(v[l] for v in gain) for l in range(3)]),'mean nearest',mean(near))
 return gate,max(diffs),max(deltas)
for k in m:
 for mode in ('observed',.10,.90):synth(k,mode)
print('Three-system same-distance illustrations. No padding needed.')
for dx in (.4,):
 # Points at a fixed positive radius in 3 dimensions, copied into the ADE norm by two frames:
 # use a planar construction instead, radii dx/sqrt(3) make all inter-winner distances exactly dx.
 rad=dx/sqrt(3)
 a=[mul(rad,ui) for ui in u]
 print('one alternative each. Native radius',rad+1,'winner radius',rad,'mean nearest',mean(dist(a[i],a[j]) for i,j in pairs),'H',1,'P',1)
 print('second construction R=1,native radius 2. nearest radius 1+dx at source angle, H=1, min distance and P',dx,1-dx)
print('END OF OBSERVATIONS')