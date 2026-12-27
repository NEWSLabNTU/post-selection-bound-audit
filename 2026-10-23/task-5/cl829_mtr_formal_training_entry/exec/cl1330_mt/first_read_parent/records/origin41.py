"""Every program in code/ that was not written for the parent is the same file as an accepted one: the final programs of the first read fields
(delivery c29eb015) or the collected registered package. Prints where each comes from and what is found nowhere."""
import hashlib
from pathlib import Path
Q = Path(__file__).resolve().parents[1]
T5 = Q.parents[3]
H = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
places = {'first_read_fields': Q.parent / 'first_read_fields', 'collect_01': T5 / 'cl1329_keyan11/da29/r2/collect_01',
          'da29/r2': T5 / 'cl1329_keyan11/da29/r2', 'cl1323_keyan10': T5 / 'cl1323_keyan10', 'cl1324_keyan10': T5 / 'cl1324_keyan10', 'cl1330_mt': Q.parent, 'cl1311_mtr139_r2': Q.parent.parent / 'cl1311_mtr139_r2'}
got, none = {}, []
for p in sorted((Q / 'code').rglob('*')):
    k = p.relative_to(Q / 'code').as_posix()
    if not p.is_file() or k.endswith('41.py'):
        continue
    where = [n for n, r in places.items() if (r / k).is_file() and H(r / k) == H(p)]
    if where:
        got.setdefault(where[0], []).append(k)
    else:
        none.append((k, H(p)[:12], [n for n, r in places.items() if (r / k).is_file()]))
for n, x in got.items():
    print(n, len(x), 'files the same')
print('found nowhere:', none)
