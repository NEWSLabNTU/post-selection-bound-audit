from pathlib import Path
import hashlib,json,difflib,datetime
D=Path(__file__).resolve().parent; T=D.parents[2]
dispatch=T/'cl861_cl286_s4_gate/SUPPLEMENT_CL849_S5_LOCAL_REGRESSION.md'
rows=[]
for line in dispatch.read_text(encoding='utf-8').splitlines():
    parts=[x.strip() for x in line.split('|')]
    if len(parts)==4 and parts[1] in ('sha','exec'):
        p=T/parts[2].removeprefix('T5\\').replace('\\','/')
        got=hashlib.sha256(p.read_bytes()).hexdigest()
        rows.append(dict(claim=parts[0],path=str(p),expected=parts[3],observed=got,match=got==parts[3]))
with (D/'STEP0.json').open('x') as f:json.dump(rows,f,indent=2)
if not all(r['match'] for r in rows):raise ValueError('bound file mismatch')
old=(D.parent/'audit_candidate.py').read_text()
new=old.replace('BASE = D.parent',"BASE = Path("+repr(str(D.parents[1]))+")")
with (D/'audit_candidate.py').open('x',encoding='utf-8') as f:f.write(new)
with (D/'root_location.diff').open('x',encoding='utf-8') as f:f.write(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'original','fresh-location')))
print('bound_files',len(rows));print('root_checker_sha256',hashlib.sha256((D/'audit_candidate.py').read_bytes()).hexdigest())
