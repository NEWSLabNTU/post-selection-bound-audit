import json,sys
from pathlib import Path
Q=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
d=json.loads((Q/'RELEASE_DRAFT_MTR_WOMD_20261224.json').read_bytes())
p=json.loads((Q/'dress/receipts_4/RELEASE.json').read_bytes())
for k,v in d.items():
    if k in('code',): print(k,len(v),'same as pass',v==p.get('code')); continue
    s=json.dumps(v,ensure_ascii=False)
    print(k,'| same as pass',v==p.get(k,'(none)'),'|',s[:1500])
print('only in pass',sorted(set(p)-set(d)),'only in draft',sorted(set(d)-set(p)))
a,b=json.loads((Q/'records/edits/before_run1/RELEASE_DRAFT_MTR_WOMD_20261224.json').read_bytes()),d
for k in b:
    if a.get(k)!=b[k]: print('changed by run1:',k,json.dumps(a.get(k),ensure_ascii=False)[:300],'->',json.dumps(b[k],ensure_ascii=False)[:300])
w=json.loads((Q/'records/edits/before_run1/wrong_code_root/RELEASE_DRAFT_MTR_WOMD_20261224.json').read_bytes())
for k in b:
    if w.get(k)!=b[k]: print('wrong one:',k,json.dumps(w.get(k),ensure_ascii=False)[:300])
