"""A6 original sources only. No checker or document gate invocation."""
from pathlib import Path
import os, json
D=Path(__file__).resolve().parent.parent
for p in ('records/extent/gate_x.txt','F_EXTENT_PLAN.md','scan_f.py','scan_fr.py','records/scan_f.txt','records/posix/scan_r.txt'):
    print(p)
    for j,x in enumerate((D/p).read_text(encoding='utf-8-sig').splitlines(),1):
        if x.startswith(('REFUSE ','SUMMARY ','C1081 |','C1100 |','for i,e in enumerate','COVERAGE ','SHELL REVIEW COUNT','NATIVE INPUTS','PREMISE ROWS','SCAN COMPLETE','server command heads','UNREFERENCED ')) or '[C1081]' in x or 'SUPERSEDED-OK scan_' in x:
            print(j,x)
for p in ('records/calls_f.json','records/posix/calls_r.json'):
    x=json.loads((D/p).read_bytes())
    print(p,x['source'],len(x['events']),x['events'][0].get('add'),x['events'][-1].get('tag'))
print('directory command: sorted(os.listdir(D))')
print(sorted(os.listdir(D)))
