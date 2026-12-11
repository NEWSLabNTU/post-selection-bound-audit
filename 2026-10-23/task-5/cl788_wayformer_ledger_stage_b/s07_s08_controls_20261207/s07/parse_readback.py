"""Extract recorded control metadata; no model or remote calls."""
from pathlib import Path
import argparse,json
p=argparse.ArgumentParser();p.add_argument('raw');p.add_argument('prefix');a=p.parse_args()
lines=Path(a.raw).read_text(encoding='utf-8-sig').splitlines()
rows=[json.loads(x.split(' ',1)[1]) for x in lines if x.startswith('S07_CONTROL_READBACK ')]
if len(rows)!=1:raise ValueError('exactly one original readback row required')
r=rows[0];prefix=Path(a.prefix)
for suffix,v in [('INDEX.json',r['inventory']),('METADATA.json',r['metadata'])]:
    with Path(str(prefix)+'_'+suffix).open('x',encoding='utf-8') as f:json.dump(v,f,sort_keys=True,indent=2);f.write('\n')
m=r['metadata']
print('OBSERVED_AT',r['at'])
for key in ('execution/TERMINAL.json','execution/ERROR.json','t3/POSITIVE_CONTROL.json','t3/T3_RECEIPT.json','t3/ERROR.json','batch/CHANGED_BATCH_RECEIPT.json','batch/ERROR.json'):
    if key in m:print(key,json.dumps(m[key],sort_keys=True))
for key in ('t3/LOADED.json','batch/LOADED.json'):
    if key in m:print(key,json.dumps({k:m[key][k] for k in ('at','model','adapter','injection','provider','forward')},sort_keys=True))
for k,v in m.items():
    if k.endswith('stderr.txt') and v:print('ORIGINAL_STDERR',k,v)
    if k.endswith('stdout.txt'):print('STDOUT_TAIL',k,v[-2500:])
print('ARTIFACTS',len(r['inventory']))
