"""Copies the made-up sets of the tests from C: to D: and turns the paths in the three lists; every data file is compared by SHA-256. Nothing on C: is changed."""
import shutil, sys
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
A = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w'); B = Path(__file__).resolve().parent / 'w'
H = lambda p: sha256(p.read_bytes()).hexdigest()
def one(x):
    a, b = x; b.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(a, b); return H(a) == H(b)
todo = [(p, B / p.relative_to(A)) for d in ('run41/v2/varied_ppp', 'run41/v2/varied_prp', 'run41/v2/varied_rrr', 'run41/gen60/set') for p in (A / d).rglob('*') if p.is_file() and p.name != 'parts.json']
with ThreadPoolExecutor(8) as x:
    r = list(x.map(one, todo))
print('files', len(r), 'equal', sum(r))
f = lambda p: str(p).replace('\\', '\\\\')
for n in ('run41/v2/varied_ppp/parts.json', 'run41/v2/varied_prp/parts.json', 'run41/v2/varied_rrr/parts.json', 'run41/gen60/generated.json', 'tq/parts_wrapped.json'):
    t = (A / n).read_text('utf-8'); (B / n).parent.mkdir(parents=True, exist_ok=True)
    t2 = t.replace(f(A), f(B)).replace(A.as_posix(), B.as_posix())
    (B / n).write_text(t2, 'utf-8', newline='\n')
    print(n, 'paths turned', t.count('424216203035'), 'left', t2.count('424216203035'))
