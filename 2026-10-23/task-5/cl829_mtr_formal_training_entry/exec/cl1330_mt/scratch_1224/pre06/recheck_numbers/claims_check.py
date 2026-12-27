import re
from hashlib import sha256
from pathlib import Path
from datetime import datetime
R = Path('D:/Codex/2026-10-23/task-5')
D = R / 'cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/DELIVERY_DRAFT_B_20261226.md'
t = D.read_text('utf-8')
print('draft sha', sha256(D.read_bytes()).hexdigest())
block = t.split('```claims')[1].split('```')[0]
ids = set()
for l in block.strip().split('\n'):
    p = [x.strip() for x in l.split(' | ')]
    ids.add(p[0])
    if p[1] == 'nocode':
        continue
    f = R / p[2].replace('T5\\', '').replace('\\', '/')
    b = f.read_bytes()
    if p[1] == 'sha':
        print(p[0], 'sha', sha256(b).hexdigest() == p[3], f.name)
    else:
        lines = b.decode('utf-8', 'replace').replace('\r', '').split('\n')
        n = int(p[3]); want = l.split('contains "', 1)[1].rsplit('"', 1)[0]
        print(p[0], 'line', want in lines[n - 1], f.name, n)
body = t.split('```claims')[0]
used = set(re.findall(r'\[([CN]\d\d)\]', body))
print('used not defined', sorted(used - ids), '| defined not used', sorted(ids - used))
S = lambda x: datetime.strptime(x, '%H:%M:%S')
def m(a, b): return (S(b) - S(a)).total_seconds() / 60
for a, b in (('00:07:41', '10:48:49'), ('00:07:41', '00:25:13'), ('00:07:41', '00:25:18'), ('06:47:41', '10:48:43'), ('07:08:10', '09:48:49'), ('06:47:41', '07:08:10'), ('07:08:10', '08:42:55'), ('08:42:55', '09:48:49'), ('09:48:49', '09:49:25'), ('09:49:25', '10:48:38'), ('06:47:41', '08:42:55'), ('06:47:41', '09:48:49')):
    print(a, b, '%.2f min = %.3f h' % (m(a, b), m(a, b) / 60))
print(181994481281 / 14462 / 1e6, 181994481281 / 40e6 / 60, 181994481281 / 40 / 2**20 / 60, 22918 / 3600, 22702 / 60, 22918 / 60, 14462 / 60)
