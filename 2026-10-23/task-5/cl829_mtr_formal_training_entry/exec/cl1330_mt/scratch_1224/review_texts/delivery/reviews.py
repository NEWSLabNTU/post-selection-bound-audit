import json, sys
from pathlib import Path
D = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
fs = sorted((D/'from_c_1224/session').rglob('journal.jsonl')) + sorted((D/'first_read_final/records/reviews_1224').glob('*.jsonl'))
for f in fs:
    print('=====', f.relative_to(D), f.stat().st_size)
    lab = {}
    nf = nt = nr = 0
    for l in f.read_text('utf-8').splitlines():
        x = json.loads(l)
        if x.get('type') == 'started': lab[x['agentId']] = x.get('label')
        if x.get('type') == 'result':
            r = x['result']
            if isinstance(r, dict):
                fi, ve = r.get('findings'), r.get('verdicts')
                if fi is not None:
                    nf += len(fi)
                    print('  ', lab.get(x['agentId']), 'findings', len(fi))
                    for y in fi: print('      F', (y.get('title') or y.get('sentence') or str(y))[:230].replace('\n', ' '))
                if ve is not None:
                    nt += sum(bool(v.get('real')) for v in ve); nr += sum(not v.get('real') for v in ve)
                    print('  ', lab.get(x['agentId']), 'verdicts', len(ve), 'real', sum(bool(v.get('real')) for v in ve))
                    for v in ve:
                        if not v.get('real'): print('      REFUTED', v.get('title', '')[:230])
                if fi is None and ve is None: print('  ', lab.get(x['agentId']), 'keys', list(r)[:8])
            else: print('  ', lab.get(x['agentId']), str(r)[:200])
    print('   total findings', nf, 'real', nt, 'refuted', nr)
