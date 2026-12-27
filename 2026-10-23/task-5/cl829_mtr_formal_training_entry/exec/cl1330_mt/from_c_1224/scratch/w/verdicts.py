import json
from pathlib import Path
j = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1/subagents/workflows/wf_8b830df0-82f/journal.jsonl')
label = {}
for x in j.read_text('utf-8').splitlines():
    d = json.loads(x)
    if d['type'] == 'started': label[d['key']] = d['label']
    if d['type'] == 'result' and label[d['key']].startswith('verify'):
        for v in d['result']['verdicts']:
            print('\n### %s %s [%s] %s\nWHY %s\nREMEDY %s' % (label[d['key']], 'REAL' if v['real'] else 'NOT REAL', v['severity'], v['title'], v['why'], v['remedy']))
