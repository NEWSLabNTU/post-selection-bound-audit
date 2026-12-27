import json
from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
d=json.loads((R/'dress/FACTS_1.json').read_text('utf-8'))
for s,x in d['ledgers'].items():
    for a,y in x.items(): print(s,a,y['root'],{k:v[:12] for k,v in y['pins'].items()},[k for k in y if k not in('root','pins')])
print({k:v for k,v in d['origins'].items()} if isinstance(d['origins'],dict) else d['origins'])
