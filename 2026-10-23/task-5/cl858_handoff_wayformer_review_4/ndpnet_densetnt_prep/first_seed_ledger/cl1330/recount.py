import json,sys,hashlib
from pathlib import Path
p=Path(sys.argv[1])
b=p.read_bytes()
a=json.loads(b)
w=a['windows']
assert a['product']=='N2' and a['seed']==20261006 and len(w)==len(set(i['window'] for i in w))==10
print(p,hashlib.sha256(b).hexdigest(),len(b.splitlines()))
keys=['F1|F2','Z1|Z2','F1|Z1','F1|Z2','F2|Z1','F2|Z2']
print('window',*keys,'F1_vs_formal_top_changes','Z1_vs_batch_top_changes')
rows=[]
for i in w:
 d=i['same_path']|i['between_paths']
 assert set(i['between_paths'])==set(keys[2:]) and set(i['same_path'])==set(keys[:2])
 for v in d.values():
  assert v['rows']==v['same_bytes']>0 and all(v[k]==0 for k in ['other_first_choice','max_coordinate_m','max_score','rows_with_other_path_bytes','rows_with_other_score_bytes','differ_in_bytes_but_not_in_value'])
 r=[d[k]['rows'] for k in keys]
 assert len(set(r[1:]))==1 and r[0]-r[1]==31
 f=i['against_formal_ledger'];z=i['against_original_batch']
 assert all(v['same_bytes']==0 for v in [*f.values(),*z.values()])
 r.extend([f['F1|formal']['other_first_choice'],z['Z1|batch']['other_first_choice']])
 print(i['window'],*r);rows.append(r)
print('totals',*map(sum,zip(*rows)))
print('RESULT: PASS')
