import sys,tarfile,hashlib,json
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');host=sys.argv[1]
if host=='52950':
 names=['item1','item2','item3','item4','item5','item6','item7','snapshots','logs','source/prep_followup1']
else:
 names=['item7','item9','item8','snapshots','source/prep_followup1','item10/recheck_all10']
 names += [str(p.relative_to(N)) for p in (N/'item10').iterdir() if p.is_file() and p.suffix in ['.json','.csv','.txt','.sha256','.diff','.py']]
paths=[]
for name in names:
 p=N/name
 if p.is_file():paths.append(p)
 elif p.is_dir():paths.extend(q for q in p.rglob('*') if q.is_file())
paths=sorted(set(paths));assert all(p.stat().st_size<100_000_000 for p in paths)
out=N/('evidence_'+host+'.tgz')
with tarfile.open(out,'w:gz') as t:
 for p in paths:t.add(p,arcname=str(p.relative_to(N)),recursive=False)
receipt=dict(host=host,files=len(paths),bytes=out.stat().st_size,sha256=hashlib.sha256(out.read_bytes()).hexdigest(),excluded='raw DBs, maps, production ScenarioNet outputs, H5 caches and checkpoints')
(N/('evidence_'+host+'.json')).write_text(json.dumps(receipt,indent=1));print(json.dumps(receipt))
