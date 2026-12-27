"""Copies to D: what only my scratch folder on C: holds: every text-like content that my task folder on D: does not have (only_c.tsv, one copy of each content), every file a report names,
and the results of my review rounds (findings and refutations) from the session record. Each file is read again on both sides and compared by SHA-256.
MANIFEST.tsv: sha256, bytes, copies of the same content on C:, path on D:, path on C:. Nothing on C: is changed. Usage: evidence_copy.py <new folder on D:>"""
import os, sys, time
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
H = Path(__file__).resolve().parent
S = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad'); C = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1')
OUT = Path(sys.argv[1]).resolve(); OUT.mkdir()
todo = {}
for x in (H / 'only_c.tsv').read_text('utf-8').splitlines():
    h, b, n, p = x.split('\t'); todo['scratch/' + p] = (S / p, n)
for p in (H / 'named_files.txt').read_text('utf-8').split('\n'):
    if p: todo.setdefault('scratch/' + p, (S / p, '1'))
for p in [*(C / 'workflows').glob('*.json'), *(C / 'workflows/scripts').glob('*.js'), *(C / 'subagents/workflows').glob('*/journal.jsonl'), *(C / 'subagents').glob('agent-*.jsonl'), *(C / 'subagents').glob('agent-*.meta.json')]:
    todo['session/' + p.relative_to(C).as_posix()] = (p, '1')
L = lambda p: '\\\\?\\' + str(p).replace('/', '\\')
def read(p):
    with open(L(p), 'rb') as f: return f.read()
def one(x):
    k, (a, n) = x
    b = OUT / k; os.makedirs(L(b.parent), exist_ok=True)
    d = read(a)
    with open(L(b), 'xb') as f: f.write(d)
    return k, a, n
def again(x):
    k, a, n = x
    u, v = read(a), read(OUT / k)
    return k, a, n, sha256(u).hexdigest(), sha256(v).hexdigest(), len(v)
with ThreadPoolExecutor(8) as x:
    r = list(x.map(again, list(x.map(one, todo.items()))))
with open(OUT / 'MANIFEST.tsv', 'x', encoding='utf-8', newline='\n') as f:
    f.write('sha256\tbytes\tcopies on C\tpath on D (below %s)\tpath on C\tequal\n' % OUT.as_posix())
    for k, a, n, u, v, b in sorted(r): f.write('%s\t%d\t%s\t%s\t%s\t%s\n' % (v, b, n, k, a.as_posix(), 'yes' if u == v else 'NO'))
print(time.strftime('%F %T'), 'files', len(r), 'equal by SHA-256', sum(z[3] == z[4] for z in r), 'bytes', sum(z[5] for z in r))
print('manifest', sha256((OUT / 'MANIFEST.tsv').read_bytes()).hexdigest())
