"""What edit23 left alone: every program but seed41.py and parent41.py, and in seed41.py all that reads, computes and writes while the
labels are open (Truth, acceptance, Seed). before = records/before23, the version of the full-size trial a03. Usage: same23.py"""
import ast
import hashlib
import json
from pathlib import Path

Q = Path(__file__).resolve().parents[1]
B = Q / 'records/before23/code'
changed = sorted(p.relative_to(B).as_posix() for p in B.rglob('*.py') if p.read_bytes() != (Q / 'code' / p.relative_to(B)).read_bytes())
print('programs in code/ that differ from the version before:', changed)


def parts(p):
    t = p.read_text('utf-8')
    return {x.name: hashlib.sha256(ast.get_source_segment(t, x).encode()).hexdigest() for x in ast.parse(t).body if hasattr(x, 'name')}


ok = changed == ['parent41.py', 'seed41.py']
for f in changed:
    a, b = parts(B / f), parts(Q / 'code' / f)
    print(f, 'same', sorted(k for k in a if a[k] == b.get(k)), '| changed', sorted(k for k in a if k in b and a[k] != b[k]), '| new', sorted(set(b) - set(a)), '| gone', sorted(set(a) - set(b)))
    if f == 'seed41.py':
        ok &= all(a[k] == b[k] for k in ('Truth', 'acceptance', 'Seed'))
    else:
        ok &= [k for k in a if a[k] != b[k]] == ['step']
names = [q.relative_to(Q).as_posix() for q in (Q / 'code').rglob('*.py')] + ['rehearsal/%s.py' % k for k in ('generated41', 'hooks41', 'issue41', 'run_generated41', 'run41', 'direct41', 'programs41')]
old = lambda k: Q / 'records/before23' / k if (Q / 'records/before23' / k).exists() else Q / k
one = hashlib.sha256(json.dumps({k: hashlib.sha256(old(k).read_bytes()).hexdigest() for k in names}, sort_keys=True).encode()).hexdigest()
said, = {x.split()[1] for x in (Q / 'records/s13_look_a03_2.txt').read_text('utf-8').splitlines() if x.startswith('programs ')}
print('the version before is the one trial a03 ran:', one == said, one, len(names), 'files')
ok &= one == said
print('while the labels are open, all the same:', ok)
