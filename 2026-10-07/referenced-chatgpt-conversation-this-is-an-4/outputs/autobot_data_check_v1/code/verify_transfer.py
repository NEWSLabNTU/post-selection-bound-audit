import json,hashlib
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');P=Path('/root/autodl-tmp/autobot_prepare_v1')
manifest=json.loads((N/'item7/CACHE_MANIFEST.json').read_text());rows=[]
for r in manifest['files']:
 p=P/r['path'];h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8<<20),b''):h.update(b)
 rows.append(dict(path=r['path'],bytes=p.stat().st_size,sha256=h.hexdigest(),equal=h.hexdigest()==r['sha256'] and p.stat().st_size==r['bytes']))
result=dict(files=len(rows),bytes=sum(r['bytes'] for r in rows),all_equal=all(r['equal'] for r in rows),rows=rows)
(N/'item8/transfer_hashes.json').write_text(json.dumps(result,indent=1));assert result['all_equal']
print('HASHES_PASS',len(rows),result['bytes'])
