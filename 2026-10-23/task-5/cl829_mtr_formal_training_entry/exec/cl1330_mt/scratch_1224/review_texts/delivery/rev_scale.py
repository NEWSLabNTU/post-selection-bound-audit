import json
from pathlib import Path
D = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/records/reviews_1224')
for f in sorted(D.glob('*.jsonl')):
    lab = {}
    for i, l in enumerate(f.read_text('utf-8').splitlines(), 1):
        x = json.loads(l)
        if x.get('type') == 'started': lab[x['agentId']] = x.get('label')
        if x.get('type') == 'result' and isinstance(x['result'], dict):
            if lab.get(x['agentId']) in ('scale', 'third', 'evidence', 'refute-third', 'refute-evidence'):
                print('=====', f.name, 'line', i, lab[x['agentId']]); print(json.dumps(x['result'], ensure_ascii=False, indent=1)[:9000])
