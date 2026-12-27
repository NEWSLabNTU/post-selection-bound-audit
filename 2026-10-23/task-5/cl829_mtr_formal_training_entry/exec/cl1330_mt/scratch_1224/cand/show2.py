"""Writes the second checker's result out of the output of wf_01dd6da4-b09."""
import json, sys
from pathlib import Path
r = json.loads(Path(sys.argv[1]).read_text('utf-8'))['result']
r = json.loads(r) if isinstance(r, str) else r
for w in r[1]['wrong']:
    print('---', w['weight'], '|', w['sentence'], '\n  WHY', w['why'], '\n  NEW', w['corrected'])
print('RIGHT'); print('\n'.join(r[1]['right'])); print('NOT'); print('\n'.join(r[1]['not_checked']))
