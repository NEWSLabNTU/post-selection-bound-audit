"""The present look41.py on admin files of an earlier or incomplete form. Made-up run counts_01, copied. Usage: forms.py <root of a made-up run> <new folder>"""
import json, shutil, subprocess, sys
from pathlib import Path
L = Path(__file__).resolve().parent
src, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir()
def look(name, change, *more):
    new = out / name
    for k in ('admin', 'orders'):
        shutil.copytree(src / k, new / k)
    change(new / 'admin')
    r = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(L / 'pkg/watch/look41.py'), str(new), *more], capture_output=True, text=True, encoding='utf-8')
    told = [x[:200] for x in r.stdout.splitlines() if 'TELL THE OWNER' in x or '20261008: EXIT rc' in x or 'HOLD_' in x]
    print(name, '| exit', r.returncode, '|', (r.stderr.strip().splitlines() or ['no error'])[-1], '\n     ', '\n      '.join(told))
def edit(f, g):
    def do(a):
        p = a / f
        p.write_bytes(g(p.read_bytes()))
    return do
J = lambda g: lambda b: json.dumps(g(json.loads(b))).encode()
drop = lambda *k: J(lambda x: {a: v for a, v in x.items() if a not in k})
H, C, W = 'HANDED_20261006.json', 'CHECK_20261008_01.json', 'HOLD_20261007_03.json'
look('as_it_is', lambda a: None)
look('handed_without_differs', edit(H, drop('differs')))
look('handed_differs_null', edit(H, J(lambda x: dict(x, differs=None))))
look('check_without_a_word', edit(C, J(lambda x: dict(x, out=''))))
look('check_one_line', edit(C, J(lambda x: dict(x, out='F ACCEPTED, C accepted\n'))))
look('check_cut_off', edit(C, lambda b: b[:200]))
look('check_empty', edit(C, lambda b: b''))
look('hold_cut_off', edit(W, lambda b: b[:100]))
look('hold_without_counts_and_differs', edit(W, drop('differs', 'counts')))
look('handed_cut_off', edit(H, lambda b: b[:100]))
