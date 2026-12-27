"""Writes delete_c.py from template_delete.py: measures the entries of 10 MB and more of the list and puts paths and counts in, letter by letter. It counts with its own walk, not with
the one of the template, and says beforehand what would make the script stop: links that lead out, second names of files outside of the list, special entries. Removes nothing.
Usage: make_delete.py <list _ALL.tsv> <manifest folders on D:, with a comma between> <receipt path> <new script>"""
import os
import stat
import sys
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path

LIST, KEPT, RECEIPT, OUT = sys.argv[1:5]
BASE = 'C:\\Users\\12254\\AppData\\Local\\Temp\\claude\\s\\424216203035\\scratchpad'
rows = [x.split('\t') for x in Path(LIST).read_text('utf-8').splitlines()[1:]]
big = [r[5] for r in rows if int(r[0]) >= 10_000_000]


def count(p):
    f = d = l = b = 0
    second, out = {}, []
    for a, ds, fs in os.walk('\\\\?\\' + p, followlinks=False):
        for x in list(ds):
            q = os.path.join(a, x)
            if os.path.islink(q) or os.path.isjunction(q):
                l += 1
                ds.remove(x)
                t = os.path.normcase(os.path.realpath(q).replace('\\\\?\\', ''))
                if not t.startswith(os.path.normcase(BASE) + '\\'):
                    out.append((q, t))
            else:
                d += 1
        for x in fs:
            q = os.path.join(a, x)
            s = os.lstat(q)
            if s.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
                out.append((q, 'special file'))
            f += 1
            b += s.st_size
            if s.st_nlink > 1:
                x = second.setdefault((s.st_dev, s.st_ino), [s.st_nlink, 0, q])
                x[1] += 1
    return p, f, d, l, b, second, out


with ThreadPoolExecutor(8) as x:
    got = list(x.map(count, big))
names, out = {}, []
for g in got:
    out += g[6]
    for k, (n, here, q) in g[5].items():
        names.setdefault(k, [n, 0, q])[1] += here
print('entries', len(got), 'files', sum(g[1] for g in got), 'folders', sum(g[2] for g in got), 'links', sum(g[3] for g in got), 'bytes', sum(g[4] for g in got))
print('links that lead out, special entries:', out)
print('files with more names', len(names), 'with a name outside of the list', [x for x in names.values() if x[0] != x[1]][:5])
old = {r[5]: (int(r[1]), int(r[0])) for r in rows}
print('other count or size than in the list of 00:52:', [(p, old[p], (f, b)) for p, f, _, _, b, _, _ in got if old[p] != (f, b)])
t = Path(__file__).with_name('template_delete.py').read_text('utf-8')
sub = {'@BASE@': BASE, '@KEPT@': '\n'.join("    (r'%s', '%s')," % (k.replace('/', '\\'), sha256((Path(k) / 'MANIFEST.tsv').read_bytes()).hexdigest()) for k in KEPT.split(',')), '@RECEIPT@': RECEIPT.replace('/', '\\'),
       '@ENTRIES@': '\n'.join("    (r'%s', %d, %d, %d, %d)," % g[:5] for g in got)}
for k, v in sub.items():
    assert t.count(k) == 1, k
    t = t.replace(k, v)
with open(OUT, 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('script', OUT, sha256(Path(OUT).read_bytes()).hexdigest())
