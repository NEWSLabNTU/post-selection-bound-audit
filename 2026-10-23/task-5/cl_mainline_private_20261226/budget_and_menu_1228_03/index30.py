from pathlib import Path
from hashlib import sha256
paths=["cl_mainline_private_20261226\\cl_dg_1227\\menu_bound_check.txt","cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\try53.py"]
for pp in paths:
 p=Path(pp)
 print("index",p.name)
 if p.suffix=='.md':
  for c in sorted(p.parent.glob('CLAIMS_'+p.stem+'*.txt')):
   b=c.read_bytes();lines=b.decode('utf-8-sig').splitlines()
   print('receipt',c.name,sha256(b).hexdigest(),lines[1],lines[-1])
 print('digest',sha256(p.read_bytes()).hexdigest())
print('original summary rows, checked in subsequent script')