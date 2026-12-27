"""Second copy to D:, after a reviewer found run folders that reports name by relative paths and that were only on C:. No choice is made any more: every content below 3 MB in the listed entries that no file of the task
folder on D: has (only.tsv of the review folder lost_for_good; left out by it: npz, npy, pyc and files without an extension of 60 KB and more, which are the made-up sets), the eleven files of the comparison over 5,867
scenes, and the full records of the reviewing sessions. Each file is read again on both sides and compared by SHA-256. MANIFEST.tsv as in from_c_1224. Nothing on C: is changed. Usage: evidence_copy2.py <new folder on D:>"""
import os, sys, time
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
H = Path(__file__).resolve().parent
S = 'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/'; C = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1')
OUT = Path(sys.argv[1]).resolve(); OUT.mkdir()
L = lambda p: '\\\\?\\' + str(p).replace('/', '\\')
todo, want = {}, {}
for x in (H / 'review_delete/lost_for_good/only.tsv').read_text('utf-8', 'surrogatepass').splitlines():
    h, b, n, p = x.split('\t'); p = p.replace('\\', '/'); todo['scratch/' + p] = (S + p, n); want['scratch/' + p] = h
for e in os.scandir(L(S + 'w/review26/labels/full')):
    if e.is_file(): todo.setdefault('scratch/w/review26/labels/full/' + e.name, (S + 'w/review26/labels/full/' + e.name, '1'))
for p in (C / 'subagents').rglob('agent-*.json*'):
    if 'wf_8e935fb0-6a8' in p.parts or 'wf_18b23e87-b07' in p.parts: continue          # tonight's reviews of the deletion script are still being written; they stay in the session record
    todo['session/' + p.relative_to(C).as_posix()] = (p.as_posix(), '1')
def read(p):
    with open(L(p), 'rb') as f: return f.read()
def one(x):
    k, (a, n) = x
    b = str(OUT) + '/' + k; os.makedirs(os.path.dirname(L(b)), exist_ok=True)
    d = read(a)
    with open(L(b), 'xb') as f: f.write(d)
def again(x):
    k, (a, n) = x
    u, v = sha256(read(a)).hexdigest(), read(str(OUT) + '/' + k)
    return k, a, n, u, sha256(v).hexdigest(), len(v)
with ThreadPoolExecutor(12) as x:
    list(x.map(one, todo.items(), chunksize=64)); r = list(x.map(again, todo.items(), chunksize=64))
with open(OUT / 'MANIFEST.tsv', 'x', encoding='utf-8', newline='\n') as f:
    f.write('sha256\tbytes\tcopies on C\tpath on D (below %s)\tpath on C\tequal\n' % OUT.as_posix())
    for k, a, n, u, v, b in sorted(r): f.write('%s\t%d\t%s\t%s\t%s\t%s\n' % (v, b, n, k, a, 'yes' if u == v else 'NO'))
print(time.strftime('%F %T'), 'files', len(r), 'equal by SHA-256', sum(z[3] == z[4] for z in r), 'as the reviewer had hashed them', sum(want.get(z[0], z[4]) == z[4] for z in r), 'bytes', sum(z[5] for z in r))
print('manifest', sha256((OUT / 'MANIFEST.tsv').read_bytes()).hexdigest())
