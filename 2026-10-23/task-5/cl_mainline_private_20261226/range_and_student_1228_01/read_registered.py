from pathlib import Path
import hashlib
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
bb={"C02":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\HANDOFF_STUDENT_28C.md","f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975"],"C05":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\PLAN_STUDENT_28C.md",""],"C07":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\contract_r3_frozen\\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",""],"C08":["cl_mainline_private_20261226\\cl_dg_1227\\real_width_check.txt",""],"C09":["cl_mainline_coord_resume_20261226\\takeover\\AUX_REGISTER_20261228_r3.md",""],"C16":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],"C19":["cl_mainline_private_20261226\\cl_dg_1227\\speed_mix_check.txt",""],"C21":["cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"],"C27":["cl_mainline_private_20261226\\review_stationary_20261226\\OPINION_STATIONARY_MTR_WOMD_20261226.md","756a2cafd6838b2f634359d4970af5347655dea19d76663b6939d19170942420"],"C29":["cl_mainline_range_table_20261224\\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md","1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc"],"C30":["cl_mainline_owner_20261224\\OWNER_AGREE_MEMO_AND_RANGE_TABLE_20261224.txt","a186aaef64cf5140215f315fff04621a46d5408cd2a3aedc9e2cb5ed40c10d02"]}
for k,(s,d) in bb.items():
 p=Path(s)
 if p.suffix=='.md':
  adj=sorted(p.parent.glob('CLAIMS_'+p.stem+'*.txt'))
  for a in adj:
   t=a.read_text('utf-8-sig')
   print('adj',k,a.name,t.strip().splitlines()[-1],h(p) in t.lower())
 print('META',k,h(p),'expected',d or 'catalogue')
 if d: assert h(p)==d
 if k in ['C29','C30','C19','C08','C05','C09','C21','C07']:
  for i,l in enumerate(p.read_text('utf-8-sig').splitlines(),1):
   if k=='C05' and not (8<=i<=16): continue
   if k=='C08' and i<37: continue
   if k=='C07' and not 27<=i<=32: continue
   if k=='C09' and not (79<=i<=84):continue
   if k=='C21' and not (i in (29,30) or 110<=i<=118):continue
   if l.startswith('```claims'):break
   print(k,i,l)
for s in ["cl_mainline_private_20261226\\cl_dg_1227\\real_width_check.py","cl_mainline_private_20261226\\cl_dg_1227\\speed_mix_check.py"]:
 p=Path(s)
 print('script',p.name,'present',p.is_file(),h(p) if p.is_file() else 'missing')
 if p.is_file():
  for i,l in enumerate(p.read_text('utf-8-sig').splitlines(),1): print(p.stem,i,l)
print('RESULT: PASS')