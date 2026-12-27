import json,hashlib,sys
from pathlib import Path as P
draw=json.loads(sys.stdin.read())
a=P('/var/tmp/thsxw_mtr_womd07_139_20261210')
inputs=a/'full_inputs'
items=json.loads((inputs/'INPUT.json').read_bytes())['windows']
for s in ('07','08'):
    root=a if s=='07' else P('/var/tmp/thsxw_mtr_womd08_139_20261212')
    for phase in ('formal','certificate','inputs'):
        base=inputs if phase=='inputs' else root/'production'/phase
        records=items if phase=='inputs' else (base/'LEDGER.jsonl').read_bytes().splitlines()
        for key,(n,f,c) in draw[s]['pins'].items():
            k=int(key)
            assert k<(5858 if s=='07' else 3645)
            r=records[k] if phase=='inputs' else json.loads(records[k])
            if phase!='inputs':assert r['sha256']==(f if phase=='formal' else c) and r['n_actions']==int(n)
            path=base/r['file']
            assert base in path.resolve().parents
            actual=hashlib.sha256(path.read_bytes()).hexdigest()
            print(r['sha256'],path,sep='  ',flush=True)
            assert actual==r['sha256']
