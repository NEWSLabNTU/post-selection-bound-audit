import json
from pathlib import Path
j = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1/subagents/workflows/wf_8b830df0-82f/journal.jsonl')
label = {}
for x in j.read_text('utf-8').splitlines():
    d = json.loads(x)
    if d['type'] == 'started':
        label[d['key']] = d['label']
    if d['type'] == 'result' and label[d['key']].startswith('review'):
        n = label[d['key']].replace(':', '_')
        out = ['## ' + n, 'CHECKED'] + ['- ' + c for c in d['result']['checked']]
        for i, f in enumerate(d['result']['findings'], 1):
            out += ['', '### %s %d [%s] %s' % (n, i, f['severity'], f['title']), 'WHERE ' + f['where'], 'SCENARIO ' + f['scenario'], 'EVIDENCE ' + f['evidence'], 'REMEDY ' + f['remedy']]
            print(n, i, f['severity'], f['title'][:230])
        Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/review26/%s.md' % n).write_text('\n'.join(out), 'utf-8')
