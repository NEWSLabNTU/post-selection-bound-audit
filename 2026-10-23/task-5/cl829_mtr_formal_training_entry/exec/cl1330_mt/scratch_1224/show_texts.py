import json,sys
from pathlib import Path
J=Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1/subagents/workflows/wf_0058ed73-c14/journal.jsonl')
rs=[json.loads(l) for l in J.read_text('utf-8').splitlines()]
rs=[r['result'] for r in rs if r.get('type')=='result']
finds=[r for r in rs if 'findings' in r]; verds=[r for r in rs if 'verdicts' in r]
out=[]
for f in finds:
    v=[x for x in verds if x['verdicts'] and any(x['verdicts'][0]['sentence'][:25]==g['sentence'][:25] for g in f['findings'])]
    v=v[0]['verdicts'] if v else []
    out.append('######## %d findings, %d verdicts, real %d'%(len(f['findings']),len(v),sum(x['real'] for x in v)))
    out.append(f['looked_at'][:6000])
    for i,g in enumerate(f['findings'],1):
        m=v[i-1] if len(v)==len(f['findings']) else {}
        out.append('--- %d [%s] real=%s\nS: %s\nW: %s\nE: %s\nV: %s'%(i,g['weight'],m.get('real'),g['sentence'],g['wrong'],g['evidence'],m.get('why')))
Path(sys.argv[1]).write_text('\n'.join(out),'utf-8')
print(len('\n'.join(out)),[o for o in out if o.startswith('####')])
