import json,re
from pathlib import Path
root=Path('cl471_wayformer_training/remote/ssh142_log')
index={r['n']:r['start'] for r in map(json.loads,(root/'index.jsonl').read_text().splitlines())}
rows=[]
for folder in sorted(root.iterdir()):
    m=re.fullmatch(r'(\d+)_10\.2\.15\.142',folder.name)
    if not m or not (folder/'stdout.txt').is_file(): continue
    n=int(m[1])
    data=(folder/'stdout.txt').read_bytes()
    rows.append((n,index.get(n),b'infoROM' in data,b'infoROM is corrupted' in data,
                 b'NVIDIA-SMI' in data and b'Processes:' in data and b'A100' in data,len(data)))
rows.sort()
print('scope',len(rows),'last',rows[-1],'mentions',sum(r[2] for r in rows))
for label,group in [('first',[r for r in rows if r[2]]),('first_warning',[r for r in rows if r[3]]),('last_absent',[r for r in rows if r[0]<2879 and not r[2]][-1:]),('last_table_absent',[r for r in rows if r[0]<2879 and r[4] and not r[2]][-1:])]:
    print(label,group[:1])
print('recent warnings',[r[0] for r in rows if r[3]][-8:])
