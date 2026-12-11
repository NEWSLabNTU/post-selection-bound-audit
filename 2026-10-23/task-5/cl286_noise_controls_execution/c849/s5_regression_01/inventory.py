from pathlib import Path
import hashlib,json
D=Path(__file__).resolve().parent
rows=[]
for p in sorted(D.rglob('*')):
 if p.is_file() and p.name!='ARTIFACTS.json':
  rows.append(dict(path=p.relative_to(D).as_posix(),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
with (D/'ARTIFACTS.json').open('x',encoding='utf-8') as f:json.dump(rows,f,indent=2)
print('inventory_files',len(rows),'bytes',sum(r['bytes'] for r in rows))
