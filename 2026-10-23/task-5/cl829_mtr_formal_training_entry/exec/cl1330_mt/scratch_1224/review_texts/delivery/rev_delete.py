import json
from pathlib import Path
D = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/records/reviews_1224')
for f in sorted(D.glob('*.jsonl')):
    t = f.read_text('utf-8')
    print('=====', f.name, len(t), 'delete_c' in t, sorted({w for w in ('draft%d.py' % i for i in range(1, 11)) if w in t}), 'delete_c_1224.py' in t)
    if 'delete_c' not in t: continue
    lab = {}
    for l in t.splitlines():
        x = json.loads(l)
        if x.get('type') == 'started': lab[x['agentId']] = x.get('label')
        if x.get('type') == 'result' and isinstance(x['result'], dict):
            r = x['result']
            print('--', lab.get(x['agentId']), x.get('at') or x.get('ts') or '', 'looked:', str(r.get('looked_at') or r.get('notes') or '')[:1500])
            for y in r.get('findings') or []: print('   F', json.dumps(y, ensure_ascii=False)[:700])
            for y in r.get('verdicts') or []: print('   V', json.dumps(y, ensure_ascii=False)[:400])
