from pathlib import Path
import sys,hashlib,re,itertools,math
from statistics import mean
print(sys.version)
print('Reading approved local study reports, code and named aggregates. No draws.')
inputs={"l1":["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_LOSS_SPLIT_AND_CLAIM_20261226.md","3df88f4a3159a9d0ee4bf9341db754ca3e0f3342c47a67fd59d9fdbb6e387a64"],"l2":["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_OWN_MENU_INFORMATION.md","9d97d5f397963bb241e8735e0e227ce85bc4579557a65b57c58d0b845e32c2f4"],"l3":["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],"l4":["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md","a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6"],"l5":["cl_mainline_private_20261226/what_transfers_20261226/WHAT_TRANSFERS_REVIEW_20261226_r2.md","4a90388971ca79582f557f249f0b3edf66a22bb19defa8b5c4e27bbb86ffbb1e"],"B":["cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],"ln":["cl_mainline_n6_method_check_20261223/OWNER_N6_1043_20261223.txt"],"lo":["cl_mainline_owner_20261226/OWNER_CLAIM_DENSETNT_ROW_AND_MTR_ROW_2142_20261226.txt"],"lc1":["cl_mainline_owner_20261226/OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt"],"lg":["cl1329_keyan11/da29/r2/collect_01/fit29/cl298_core.py"],"l259":["cl1329_keyan11/da29/r2/collect_01/fit29/cl259_core.py"],"lr0":["cl1329_keyan11/b2_1226/pc_handover_1226_01/STEP1_WOMD_R5_20261226.md","ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f"],"b2code":["cl1329_keyan11/b2_1226/b2_item4_03.py","890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"],"b2a":["cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"],"dpcode":["cl1329_keyan11/deep_1225/deep_02.py","72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"],"dp1":["cl1329_keyan11/deep_1225/deliv/DELIV_DEEPEN_B1_20261225_r2.md","8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463"],"lq":["cl1329_keyan11/b2_1226/look_item4_03_done.txt"],"zdeep":["cl1329_keyan11/deep_1225/l241/deep_read_02_call03.txt"],"c259":["cl259_direction_prior_selection_controls/code/cl259_core.py","1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"],"WA":["cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md","73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff"],"u2spec":["cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md","bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254"],"r259":["cl259_direction_prior_selection_controls/REPORT_CL259.md","0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37"],"Wsup":["cl_mainline_meeting_20261223/SUPPLEMENT.txt","78b4d9aa3ead0f26318004b6dd3fcd74462ce12932d9b00190f928410c0c7edc"],"R3":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md","e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"],"zso":["cl_mainline_private_20261226/transfer_review_20261226/records/science.txt","b4ebde821ace15a57c9cb8cffcf21b0b94dbdd623cf2b925a813138bcdf63c46"]}
def check(title,obs,exp,tol=None):
 print(title,'observed',obs,'expected',exp,('tol '+str(tol) if tol else ''))
 if not (abs(obs-exp)<tol if tol else obs==exp):raise SystemExit(3)
for key,(fn,*hh) in inputs.items():
 obs=hashlib.sha256(Path(fn).read_bytes()).hexdigest()
 if hh:check(key,obs,hh[0])
 else:print('locate',key,fn,obs,'source named, no separate hash in two new papers')
def load(k):return Path(inputs[k][0]).read_text(encoding='utf-8-sig').splitlines()
q=load('lq')
c=load('zdeep')
def field(row,key):return float(row.split(' '+key+'=')[1].split()[0])
def once(line,prefix):
 row=q[line-1]
 check('line '+str(line)+' prefix',row[:len(prefix)],prefix)
 return row
for model,(m,k,a,r,b,s,arms,fail) in {
'AutoBot':(4972,115,337,376,392,431,[363,366,370],[5,6,3]),
'Wayformer':(3247,None,467,506,513,552,[493,496,500],None),
'NDPNet':(3247,104,219,258,272,311,[245,248,252],[1,0,0])}.items():
 print('BEGIN',model)
 prefix='I4_Q '+model+' '
 h=field(once(a,prefix+'all n=5858 H='),'H')
 hr=field(once(b,prefix+'own n='+str(m)+' H='),'H')
 check('all vs own H',hr*m/5858,h,1e-9)
 pair={}
 for i,row in enumerate(c,1):
  if row.startswith('C_PAIR '+model+' '):
   key=row.split()[2];pair[key]=tuple(field(row,x) for x in ('H_t_mean','id_mean','dp_mean','pa_mean'))
   print('Pair',i,key,*pair[key])
 check('6 ordered directions',sorted(pair),sorted(x+'->'+y for x,y in itertools.permutations(['06','07','08'],2)))
 H,F,D,P=map(mean,zip(*pair.values()))
 check('same all H',H,h,1e-9)
 u,v=field(q[r-1],'r1m'),field(q[r],'r1f')
 uv,vv=field(q[s-1],'r1m'),field(q[s],'r1f')
 pos=field(q[s-5],'rm1')
 check('raw U all',uv*m/5858,u,1e-10)
 check('fraction all',vv*m/5858,v,1e-10)
 print('uniform own frequency, mean, average when gain, average when <=0; all frequency, mean',vv,uv,pos/vv,(uv-pos)/(1-vv),v,u)
 print('H F D P, H-F, H-P, rank floor %',H,F,D,P,H-F,H-P,100*(P-F)/(H-F))
 if k:
  rows=[once(k+i,'I4_MODE_SEED '+model+' 2026100'+str(6+i)+' ') for i in range(3)]
  w=[int(field(x,'winners')) for x in rows]
  check('miss', [m-j for j in w],fail)
  print('counts and percent',sum(w),3*m,100*sum(w)/(3*m),'S rates, percent',*[100*field(x,'s_acting')/m for x in rows])
  maxf=4*sum(fail);minf=4*(max(fail)-min(fail))
  print('min-max discordant',minf,maxf,'of',6*m,'max frequency %',100*maxf/(6*m))
  print('cost per discordance to reach old allowance in m; at 10x own H share %',6*5858*(H-P)/maxf/1000,100*10*hr*maxf/(6*5858*(H-F)))
  print('mean cost m needed for 1, 5, 10, 50% of loss',*[x*6*5858*(H-F)/maxf/1000 for x in (.01,.05,.10,.5)])
  if model=='NDPNet':
   # Exactly one 06 miss, both other fits always have an improving replacement.
   # Inbound targets 06 have exactly the same forced penalty. Outbound costs need only nonnegative leftover.
   cap={i:t[0]-max(t[1:]) for i,t in pair.items()}
   gatecap=(cap['06->07']+cap['06->08']+2*min(cap['07->06'],cap['08->06']))/6
   print('NDP conditional on aligned per-scene support cap, after-choice floor %, pair 07 and 08 F losses',gatecap,100*(1-gatecap/(H-F)),pair['07->08'][0]-pair['07->08'][1],pair['08->07'][0]-pair['08->07'][1])
 else:print('no WF mode table',q[210][:84])
 z={}
 for j0,n in zip(arms,['N6','CG','Sdonor']):
  row=once(j0,'I4_SMINUS '+model+' all '+n+'|F0 ')
  z[n]=field(row,'diff')
  print('paired',model,n,z[n],row.split('A95=')[1].split()[0])
 print('N6-B, fraction %, CG-B, fraction %',z['Sdonor']-z['N6'],100*(1-z['N6']/z['Sdonor']),z['Sdonor']-z['CG'],100*(1-z['CG']/z['Sdonor']))
 print('END',model)
print('approved B2 output marker line 569, no private content',q[568].split(' sha256')[0])
