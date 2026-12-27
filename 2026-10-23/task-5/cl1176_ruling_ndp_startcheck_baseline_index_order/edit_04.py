"""CL1176: claim C18 had a bar inside its pattern, which the claims format cannot carry; three line claims instead."""
import hashlib, re, sys
from pathlib import Path
p = Path(sys.argv[1]); t = p.read_text(encoding='utf-8')
old = [x for x in t.split('\n') if x.startswith('C18 |')]
print('claim lines C18', len(old), 'expected 1')
if len(old) != 1: sys.exit(1)
F = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_05'
new = '\n'.join('%s | line | %s | %d | contains "top mode over 1e-2 %d"' % (c, F, n, k) for c, n, k in (('C18', 49, 8), ('C22', 51, 10), ('C23', 53, 9)))
t = t.replace(old[0], new)
a = '首选轨迹因此差过 1 cm 的每颗有 8 到 10 条 [C18]。'
print('sentence', t.count(a), 'expected 1')
if t.count(a) != 1: sys.exit(1)
t = t.replace(a, a.replace('[C18]', '[C18][C22][C23]'))
m = re.search(r'写于 (\S+ \S+?)，会话', t); print('written-at field now:', m.group(1))
p.write_bytes(t.encode('utf-8')); print(hashlib.sha256(p.read_bytes()).hexdigest())
