import base64,gzip,json,hashlib
from pathlib import Path
root=Path(__file__).parent
for line in (root/'records/source_inventory_241.txt').read_text().splitlines():
    if line.startswith('INDEX '):
        row=json.loads(line[6:]); raw=gzip.decompress(base64.b64decode(row.pop('gzip_b64')))
        dest=root/'indexes'/row['name']; dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as f:f.write(raw)
        print(row,'recovered_sha',hashlib.sha256(raw).hexdigest())
        if dest.suffix=='.jsonl':
            rows=[json.loads(x) for x in raw.splitlines()]; print('COUNT',len(rows),'FIRST',rows[:1])
        else:print(raw.decode()[:5000])
    elif line.startswith(('SHARD ','TIME ')):print(line)
