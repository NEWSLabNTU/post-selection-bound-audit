"""Files straight in %TEMP% whose name my own session record writes as $TEMP/<name> or /tmp/<name>; links inside my scratch folder and where they lead. Names, sizes, link targets only."""
import os, re, sys, time
from pathlib import Path
J = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1.jsonl')
names = set()
with open(J, encoding='utf-8', errors='replace') as f:
    for line in f:
        names.update(re.findall(r'(?:\$TEMP|\$\{TEMP\}|/tmp|AppData/Local/Temp)/([A-Za-z0-9_.-]+)', line))
T = Path(os.environ['TEMP'])
got = [p for p in T.iterdir() if p.name in names and p.name not in ('claude',)]
tot = 0
for p in sorted(got, key=lambda p: p.stat().st_mtime):
    s = p.stat(); n = s.st_size
    if p.is_dir():
        n = sum(q.stat().st_size for q in p.rglob('*') if q.is_file())
    tot += n
    print('%10d  %s  %s%s' % (n, time.strftime('%F %H:%M', time.localtime(s.st_mtime)), p.as_posix(), '/' if p.is_dir() else ''))
print('in TEMP:', len(got), 'bytes', tot)
S = T / 'claude/s/424216203035/scratchpad'
links, todo = [], [str(S)]
while todo:
    for e in os.scandir(todo.pop()):
        if e.is_symlink() or e.is_junction():
            links.append((e.path, os.readlink(e.path)))
        elif e.is_dir(follow_symlinks=False):
            todo.append(e.path)
out = {}
for a, b in links:
    k = b.replace('\\\\?\\', '').replace('\\', '/')
    inside = k.startswith(S.as_posix())
    out.setdefault('inside my scratch' if inside else k, []).append(a)
for k, v in sorted(out.items(), key=lambda z: -len(z[1])):
    print('links', len(v), '->', k, '| e.g.', v[0].replace('\\', '/')[len(S.as_posix()):])
for p in (Path('C:/tmp'), Path('C:/g'), Path('C:/Users/12254/bin')):
    print(p, sorted(x.name for x in p.iterdir())[:20] if p.exists() else 'not there')
