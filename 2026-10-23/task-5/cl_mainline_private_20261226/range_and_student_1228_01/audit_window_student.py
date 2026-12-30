"""Only the cited existing aggregate tables and a synthetic generator. No station or new observational data."""
from pathlib import Path
from hashlib import sha256
from itertools import product
import re, numpy as np, runpy
files=[["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_STUDENT_PASS_AND_DATASETS_20261228.md","0e49f8ba0a2e3f147b6645ab5378404a493b5c5b533bde29e01fc1f579d9c6d1"],["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\HANDOFF_STUDENT_28C.md","f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975"],["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\PLAN_STUDENT_28C.md",""],["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\contract_r3_frozen\\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",""],["cl_mainline_private_20261226\\cl_dg_1227\\real_width_check.txt",""],["cl_mainline_coord_resume_20261226\\takeover\\AUX_REGISTER_20261228_r3.md",""],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_private_20261226\\cl_dg_1227\\speed_mix_check.txt",""],["cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"],["cl_mainline_private_20261226\\review_stationary_20261226\\OPINION_STATIONARY_MTR_WOMD_20261226.md","756a2cafd6838b2f634359d4970af5347655dea19d76663b6939d19170942420"],["cl_mainline_range_table_20261224\\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md","1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc"],["cl_mainline_owner_20261224\\OWNER_AGREE_MEMO_AND_RANGE_TABLE_20261224.txt","a186aaef64cf5140215f315fff04621a46d5408cd2a3aedc9e2cb5ed40c10d02"],["cl_mainline_private_20261226\\cl_dg_1227\\real_width_student.py",""],["cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl240_core.py",""],["cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl243_core.py",""],["cl413_rulings_1635_freeze_heldout\\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md",""],["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\records\\result28c.json","322cf54240a3fb12a97276fb3d66be2ad9f1799d1b63c48d660deac77601f2a3"]]
np.set_printoptions(precision=7,suppress=True)
def chk(k,o,e):
 print(k,'observed',o,'expected',e)
 assert o==e
index=[]
for i,(p,h) in enumerate(files):
 b=Path(p).read_bytes()
 actual=sha256(b).hexdigest()
 if h:chk("doc "+str(i+1),actual,h)
 index.append((p,actual))
def read(i):return Path(files[i-1][0]).read_text(encoding='utf-8-sig').splitlines()
for i in [14,15]:
 print('producer', i,[(j,l) for j,l in enumerate(read(i),1) if ('SPEED_CUTS' in l or 'speed_tier(' in l)])
pop=read(9)
def fields(n):return [s.strip() for s in pop[n-1].strip('|').split('|')]
ns={}
for ln,label,cut_lo,top,expected_total,ne,ref in [(103,'NDPNet',108,125,5858,3247,[1.102,.013]),(104,'AutoBot',113,140,5858,4972,[8.293,.010])]:
 b=fields(ln)
 chk('B3-2',b[0],label)
 n,e=[np.array(list(map(int,x.split(',')))) for x in b[1:3]]
 chk('window totals',(int(n.sum()),int(e.sum())),(expected_total,ne))
 cuts=np.array([[float(z) for z in fields(j)[3].split(',')] for j in range(cut_lo,cut_lo+5)])
 print(label,'third and fourth cut',cuts[:,2:4].T)
 chk('boundaries allow both .05 and .50 in v3 despite rounding',bool(cuts[:,2].max()+.00005<.05 and cuts[:,3].min()-.00005>.5),True)
 chk('P3 count source',sum('1963,1439,2456' in s for s in pop[86:92]),6)
 print('overall fractions',np.array([1963,1439,2456])/5858)
 ns[label]=a=int(n[:3].sum())
 c=int(e[:3].sum())
 k=1963-a
 inside=[j for j in range(k+1) if j<=e[3] and k-j<=n[3]-e[3]]
 lo,hi=c+min(inside),c+max(inside)
 print('P3 low among eligible:',a,c,'add from v3 raw',k,'v3 eligible/all',e[3],n[3],'bounds',lo,hi,100*lo/ne,100*hi/ne)
 rows=[]
 for j in range(10):
  r=fields(top+j)
  chk(label+' B3-3 '+str(j),(r[0],int(r[1])),('v'+str(j),int(n[j])))
  cg,N,S,d=[float(r[t].split()[0]) for t in [5,6,8,9]]
  rows.append([cg,N,S,d,S-N,S-cg])
 z=np.array(rows)
 print('max rounded discrepancy S-CG',np.max(abs(z[:,3]-z[:,5])),'expected <= .0015')
 assert np.max(abs(z[:,3]-z[:,5]))<=.00150001
 print('mm from rounded display CG,N6,S,D=row S-CG,S-N6,S-CG by arms. Final two = contributions to full mean D and S-N6')
 for u,v in [(0,3),(3,10),(3,7),(7,10),(0,10)]:
  q=np.average(z[u:v],weights=n[u:v],axis=0)
  print(label,'v%d-v%d'%(u,v-1),'n',n[u:v].sum(),q,q[3:5]*n[u:v].sum()/n.sum())
  if (u,v) in [(0,3),(3,10)]:
   print('D absolute discrepancy to draft',abs(q[3]-ref[int(u>0)]),'expected <= .0015 after rounding')
   assert abs(q[3]-ref[int(u>0)])<=.00150001
 print('low share of net D,S-N6',n[:3]@z[:3,3:5]/(n@z[:,3:5]))
chk('lower bound NDP rest v0<.05',ns['AutoBot']-ns['NDPNet'],134)
print('Synthetic nonidentification check: simplified 5-fold teacher, independent fair signs, ALL 32 outcomes')
arr=[]
for y in product((-1,1),repeat=5):
 y=np.array(y,float)
 s=np.array([np.delete(y,f).mean() for f in range(5)])
 loose=s[1:].mean()
 clean=np.mean([np.delete(y,[0,f]).mean() for f in range(1,5)])
 arr.append([y[0],s[0],loose,clean])
arr=np.array(arr)
chk('E[y0 * student] ordinary-teacher reuse vs two exclusions',tuple(arr[:,0]@arr[:,2:]/32),(.25,0.))
chk('E[abs(student - teacher0)] ordinary-teacher reuse vs two exclusions',tuple(np.mean(abs(arr[:,2:]-arr[:,[1]]),axis=0)),(.25,0.))
print('Same imitation loss, same actions. Actual teacher +1, student +0.9 everywhere, bottom 0')
for y in [0.,1.]:
 print('target',y,'imitation 1-MSE ratio',1-.1**2,'substitution cost',abs(y-.9)-abs(y-1))
gen=runpy.run_path(files[12][0])
D=gen['make'](4000,28122026,True,29)
for label in ['binary','scorer']:
 X,t=gen['world'](D,label)
 P=X[:,-61:-1]
 r=np.linalg.matrix_rank(P-P.mean(0))
 cols=int(sum(np.ptp(X,axis=0)>0))
 print('synthetic only',label,'n/d',X.shape,'varying',cols,'pS rank',r,'share of squared distance after standardization',60/cols)
 chk('synthetic geometry '+label,(cols,int(r)),(90 if label=='binary' else 89,4))
print('Same standardized F, same tier. If pS is 60 duplicate copies of coord 1, ratio of the squared distances for a change to coord 1 vs 2')
for t in [0,60]:
 z=np.array([(i,j,*([i]*t)) for i,j in product((-1,1),repeat=2)])
 chk('distance ratio d='+str(2+t),np.sum((z[2]-z[0])**2)/np.sum((z[1]-z[0])**2),t+1)
for p,h in index:
 assert sha256(Path(p).read_bytes()).hexdigest()==h
import json
with (Path(__file__).parent/'records'/'inputs.json').open('x',encoding='utf8') as f:json.dump(index,f,ensure_ascii=False,indent=1)
print('inputs expected unchanged, observed same SHA for',len(index))
print('RESULT: PASS')