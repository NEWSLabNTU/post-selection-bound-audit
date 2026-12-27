"""Fetch the logs of the 241 programs into total_1225/records and check each against the digest computed on 241.  PROGRESS lines are left out on both sides."""
import hashlib
import re
import subprocess
from pathlib import Path
H = Path(__file__).resolve().parent
S = H.parent / 'site241'
r = subprocess.run([r'C:\Program Files\Git\bin\bash.exe', 'go241.sh', 'f03_fetch.sh'], cwd=S, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=150)
t = r.stdout.decode('utf-8', 'replace').replace('\r\n', '\n')
(H / 'records').mkdir(exist_ok=True)
for m in re.finditer(r'^=====BEGIN (\S+) ([0-9a-f]{64})\n(.*?)^=====END \1$', t, re.S | re.M):
    name, sha, body = m.groups()
    ok = hashlib.sha256(body.encode('utf-8')).hexdigest() == sha
    print(name, len(body.split('\n')) - 1, 'lines', 'SAME' if ok else 'DIFFERS', sha[:8])
    if ok:
        (H / 'records' / name).write_bytes(body.encode('utf-8'))
print([x for x in t.split('\n') if x.startswith('MISSING')], 'end' if 'F02_END' in t else 'NO END')
