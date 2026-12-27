"""One pass over a folder of my own on C:: size, number of files and last change of every entry one level down, and for the named ones two levels down. Reads names and sizes only."""
import os, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def total(p):
    n = b = 0; last = 0; links = 0
    todo = [str(p)]
    while todo:
        q = todo.pop()
        try:
            it = list(os.scandir(q)) if os.path.isdir(q) else None
        except OSError:
            continue
        if it is None:
            s = os.stat(q); return s.st_size, 1, s.st_mtime, 0
        for e in it:
            if e.is_symlink() or e.is_junction():
                links += 1; continue
            if e.is_dir(follow_symlinks=False):
                todo.append(e.path)
            else:
                s = e.stat(follow_symlinks=False); b += s.st_size; n += 1; last = max(last, s.st_mtime)
    return b, n, last, links


items = []
for a in sys.argv[2:]:
    items += sorted(Path(a).iterdir())
with ThreadPoolExecutor(8) as x:
    got = list(x.map(total, items))
with open(sys.argv[1], 'w', encoding='utf-8') as f:
    for p, (b, n, t, l) in sorted(zip(items, got), key=lambda z: -z[1][0]):
        f.write('%12d\t%7d\t%s\t%d\t%s\n' % (b, n, time.strftime('%F %H:%M', time.localtime(t)) if t else '-', l, p.as_posix()))
print('entries', len(items), 'GB %.2f' % (sum(g[0] for g in got) / 1e9), 'files', sum(g[1] for g in got))
