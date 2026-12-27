import csv,json,zlib,base64,collections
from pathlib import Path
p=Path('cl131_post_seed2_tools/phase_b/ssh_log/7581_10.4.42.243/stdout.txt')
j=json.loads(zlib.decompress(base64.b64decode(next(l[5:] for l in p.read_text('utf8').splitlines() if l.startswith('BLOB ')))))
for k,raw in j['records'].items():
 rows=list(csv.reader(raw.splitlines()))
 freq=collections.Counter(x[0] for x in rows)
 for i,x in enumerate(rows,1):
  if freq[x[0]]>1 or len(x)!=3:print(k,i,repr(x))
for s in Path('wayformer_posttraining_ports/policy31/cl1134_xhost/records/inventory51.txt').read_text('utf8').splitlines():
 if s.startswith('candidate ') and 'nvidia-cuda-' in s:
  import re
  print(s.split()[1],set(re.findall(rb'nvidia-cuda-[a-zA-Z0-9_-]+',Path(s.split()[1]).read_bytes())))
