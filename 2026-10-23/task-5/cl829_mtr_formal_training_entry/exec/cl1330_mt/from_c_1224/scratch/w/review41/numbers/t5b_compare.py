"""Statistics table of seed 06: the ready plain run against my two changed runs. Prints the label cells that differ."""
import json
from pathlib import Path
W = Path(__file__).resolve().parents[2]
def table(root):
    p, = (root / 'records_20261006').glob('stage_01/F_statistics')
    return json.loads(p.read_bytes().partition(b'\n')[0])['table']
right = table(Path(__file__).resolve().parent / 'unchanged_01/root')
for name in ('type_words_01', 'int_ids_01'):
    x = table(Path(__file__).resolve().parent / name / 'root')
    diff = sorted(k for k in set(right) | set(x) if right.get(k) != x.get(k))
    print(name, 'cells that differ', len(diff), 'of', len(right), '| all of them label cells:', all(k.startswith('label_') for k in diff))
    for k in diff[:60]:
        a, b = right.get(k), x.get(k)
        f = lambda c: 'absent' if c is None else {q: (round(c[q], 4) if isinstance(c[q], float) else c[q]) for q in ('n', 'mean') if q in c}
        print('   %-42s %-30s -> %s' % (k, f(a), f(b)))
