import json, sys
from pathlib import Path
E = [e for k in 'ABCDEF' for e in json.loads((Path(sys.argv[1]) / (k + '.json')).read_text('utf-8'))]
for e in E:
    if e['reached'] in ('after_open', 'joint', 'acceptance') and e['kind'] in ('LABEL', 'LEDGER', 'BOTH'):
        print(e['id'], '|', e['source'].replace('D:/Codex/2026-10-23/task-5/', ''), '| DEP', e['main_depends'], '| TIES', str(e['ties'])[:90], '| NOTE', str(e['note'])[:200])
