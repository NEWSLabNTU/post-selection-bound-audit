from pathlib import Path
import hashlib,json,sys
D=Path(__file__).resolve().parent;B=D.parents[1]
roots=[D.parent,B/'amendment04_revision11_candidate',B/'amendment04_revision12_candidate']
rows={}
for root in roots:
    for p in sorted(root.rglob('*')):
        if p.is_file() and not p.is_relative_to(D):rows[str(p)]=hashlib.sha256(p.read_bytes()).hexdigest()
if sys.argv[1]=='before':
    with (D/'before.json').open('x') as f:json.dump(rows,f,indent=2)
    print('files',len(rows))
else:
    old=json.loads((D/'before.json').read_bytes())
    diff=[p for p in old.keys()|rows.keys() if old.get(p)!=rows.get(p)]
    result=dict(compared=len(old),expected_differences=[],observed_differences=diff,passed=not diff)
    with (D/'after.json').open('x') as f:json.dump(result,f,indent=2)
    print(json.dumps(result));sys.exit(bool(diff))
