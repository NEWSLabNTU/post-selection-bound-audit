import json
from pathlib import Path
r=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/w/run41/v2/plain_13')
d=json.loads((r/'root/admin/RELEASE.json').read_bytes()); p=json.loads((r/'root/admin/PRELABEL_20261006.json').read_bytes())
s={a:sum(f.stat().st_size for f in Path(x['root']).rglob('*') if f.is_file()) for a,x in d['ledgers']['20261006'].items() if isinstance(x,dict)}
print(s,sum(s.values()),p['bytes'],p['files'],'ratio of what was read to the ledgers',p['bytes']/sum(s.values()))
for a in s: print(a,p['bytes']/s[a])
real=2*55.03+2*2.618; read=250.2
print('real ledgers of one seed GB',real,'expected in all if the ratio holds',real*p['bytes']/sum(s.values()),'read so far',read)
