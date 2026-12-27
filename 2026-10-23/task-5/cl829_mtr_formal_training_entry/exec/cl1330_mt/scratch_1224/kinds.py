"""What kinds of files lie in the review folders of my scratch folder: extension, count, bytes; and every report-like file by name. Names and sizes only."""
import collections, os, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
S = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad')
roots = sorted([p for p in (S / 'w').iterdir() if re.search(r'review|rev\d|_rev|refute|verify|verdict', p.name)] + [p for p in S.iterdir() if re.search(r'review|refute|verify|verdict', p.name)])
def walk(p):
    if p.is_file():
        return [(str(p), p.stat().st_size)]
    r, todo = [], [str(p)]
    while todo:
        for e in os.scandir(todo.pop()):
            if e.is_symlink() or e.is_junction(): continue
            if e.is_dir(follow_symlinks=False): todo.append(e.path)
            else: r.append((e.path, e.stat().st_size))
    return r
with ThreadPoolExecutor(8) as x:
    all_ = dict(zip(roots, x.map(walk, roots)))
ext = collections.defaultdict(lambda: [0, 0])
for v in all_.values():
    for p, b in v:
        e = ext[os.path.splitext(p)[1].lower()]; e[0] += 1; e[1] += b
for k, (n, b) in sorted(ext.items(), key=lambda z: -z[1][1])[:30]:
    print('%-14s %7d files %10.2f MB' % (k or '(none)', n, b / 1e6))
print()
for r, v in all_.items():
    md = [p for p, b in v if re.search(r'\.md$|find|verdict|report|review|refut|answer|result', os.path.basename(p), re.I) and not p.endswith(('.npz', '.npy'))]
    print(r.name, len(v), 'files %.1f MB' % (sum(b for _, b in v) / 1e6), '| report-like', len(md), sorted({os.path.basename(p) for p in md})[:12])
