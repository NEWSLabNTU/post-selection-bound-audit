"""Reviewer-owned aggregate and synthetic work only. No row-level data or API access."""
from pathlib import Path
import json,hashlib,math,sys,re
items=json.loads(r'''[[1,"cl_mainline_second_use_20261226/MECHANISM_AUDIT_DEEPENING_D_AND_G_20261227.md","a573d4e6cb272e1b732be09bd9fecb303ab7ba806b7e8d70d26bf582d921dd7d"],[2,"cl_mainline_private_20261226/cl_mtr_womd_1227/JUDGEMENT_CODEX_MTR_AND_MECHANISM_R3_20261227.md","9b6465760e901035ce00ac4ec7e1de52d78cbdd46df0f38b03b0406cbbe766c8"],[3,"cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r7_MERGED_FINAL.md","f1304e9730b733fd2f348b4e41981b3b370d28d4b88dec9fac3e9433558a4cec"],[4,"cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md","cda05daec3f06fc9a05c12d8736c72285211e865aba463a227414f7f5cf5e9cf"],[5,"cl_mainline_private_20261226/mtr_sci_review_1227_01/MTR_MAIN_AND_MECHANISM_REVIEW_20261227_r3.md","25dd9892d50df094b02269286ab532373cebf9e728d99fd8a0f0e0e9acc21658"],[6,"cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],[7,"cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],[8,"cl_mainline_owner_20261226/OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt","c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc"],[9,"cl_mainline_consult_deepen_20261225/LEDGER_SNAPSHOT_20261225.txt","d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"],[11,"cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r6_MERGED_FINAL.md","7f35a79d8884a232ca1487323528b6bec21e67bab3f2084e5cdc51f3de1664a3"],[15,"cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"],[17,"cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md",null],[18,"cl_mainline_geometry_audit_20261220/REVIEW_r2.md",null],[19,"cl1329_keyan11/b2_1226/deliv/B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md",null],[20,"cl989_keyan3_dispatch_womd_open_readings/exec/PROJECTION_SIGN_FIELDS_20261211.json",null],[21,"cl1329_keyan11/deep_1225/deliv/DELIV_DEEPEN_B1_20261225_r2.md",null],[22,"cl1329_keyan11/b2_1226/null_core.py",null],[23,"cl1329_keyan11/b2_1226/b2_null_run_01.py",null],[24,"cl1329_keyan11/b2_1226/deliv/B2_NULL_PERSEED_TABLE_20261226.md",null]]''')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
print(sys.version,'only stdlib, no random draws')
f={}
for i,s,pin in items:
 p=Path(s)
 h=digest(p)
 print('pin',i,h,'expected',pin or 'record local, no new supplied digest',p.name)
 if pin: assert pin==h
 f[i]=p
def table(i):return f[i].read_text('utf-8-sig').splitlines()
for i in (17,18,19,20,21,24):
 p=f[i];r=p.with_name('CLAIMS_'+p.stem+'.txt')
 if r.exists():
  z=r.read_text('utf-8-sig');print('adjacent',i,r.name,z.splitlines()[-1],digest(p) in z)
src=table(24)
db={}
for i,t in enumerate(src,1):
 if t.startswith('## '): model=t[3:].strip()
 if t.startswith('| 颗 |'): menu_table=t.startswith('| 颗 | 菜单 |')
 if not t.startswith(('| 2026100','| 三颗均值')):continue
 if not menu_table:
  print('distinct tightness table',i,t)
  continue
 a,b,c,n,x,y,r,s=map(str.strip,t.strip('|').split('|'))
 db[model,a,b,c]=(float(x),float(y),float(r),i,n)
print('rows observed expected',len(db),108)
assert len(db)==108
a3='三颗均值'; fits=['20261006','20261007','20261008'];comb=[*fits,a3]
mods=['NDPNet','AutoBot','Wayformer'];modes=['linear','constant','square']
st=table(19)
cnt=0
for ind,m in enumerate(mods):
 for j,k in enumerate(('all','maxdisp','rep8')):
  for u,sh in enumerate(modes):
   a=21+ind*9+j*3+u
   vals=list(map(float,st[a-1].strip('|').split('|')[3:6]))
   ref=db[m,a3,k,sh]
   z=[db[m,fit,k,sh] for fit in fits]
   mean=[sum(a[c] for a in z)/3 for c in (0,1)]
   approx=mean[0]/mean[1]
   # Each displayed mean is to three decimals (per seed and pooled).
   print('check',m,k,sh,'from seed displays',*[round(g,7) for g in mean+[approx]],'pooled printed',ref[:3],'expected from batch table',vals)
   assert list(ref[:3])==vals
   assert max(abs(mean[c]-vals[c]) for c in (0,1))<0.00101
   assert abs(approx-vals[2])<0.00005+0.000501*(1+vals[2])/(mean[1]-0.000501)
   cnt+=1
print('same aggregates checked',cnt,'expected 27')
excess=[]; print('EXPLORATORY based on already rounded 0.001 mm means; no new intervals')
for m in mods:
 for fit in comb:
  for sh in modes:
   n,h,_,line,supp=db[m,fit,'all',sh]
   g,j,_,lr,_=db[m,fit,'rep8',sh]
   gap=(n-g)-(h-j)
   print('compression',m,fit,sh,'source lines',line,lr,'true loss / blind-oracle loss / excess / true and null retained % / intermittent at r=.5',*(round(a,5) for a in (h-j,n-g,gap,100*j/h,100*g/n,n/2)))
   if fit!=a3:excess.append((gap,m,fit,sh))
print('extra loss count (rounding robust, 0.002 mm)',sum(x[0]>.002 for x in excess),len(excess),'range',min(excess),max(excess))
print('nonpositive or close to resolution',[(round(g,5),m,c,sh) for g,m,c,sh in excess if g<=.002])
print('old approval versus actual discussion')
for i in [30,31,32,33,35,37,79,80,81,97,98,101,209,234,235,236]:
 print('board',i,table(6)[i-1][:165])
for m,s,c in [('AB',16.615,14.305),('WF',2.033,1.05),('NDP',.597,.597-.291)]:
 print('rounded descriptive S/CG',m,s,c,s/c,'S-CG',s-c)
proj=table(20)
for i in [94,95,105,106,115,116,125,126,1273,1274]:print('old S1',i,proj[i-1].strip())
for i in (1,2,3,4,7,17,18,19,20,22,24):
 print('evidence',i,digest(f[i]))
print('RESULT: PASS')