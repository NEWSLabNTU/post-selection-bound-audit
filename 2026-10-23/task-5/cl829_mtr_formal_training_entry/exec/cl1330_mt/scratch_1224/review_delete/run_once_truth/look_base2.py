"""Read only: lstat of everything below the session's own scratch folder. Holds no list, removes nothing. Stops by itself after 50 s."""
import json, os, stat, sys, time
from collections import Counter
from pathlib import Path
BASE = r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad'
OUT = Path(sys.argv[1]); dup = [0, 0]; big = [0, 0]
t0 = time.time()
q = BASE
while len(q) > 3:
    s = os.lstat(q); print('above', q, hex(s.st_file_attributes)); q = os.path.dirname(q)
print('real', os.path.realpath(BASE))
per, tags, ro, links, odd, multi, recent = {}, Counter(), Counter(), [], [], {}, []
deep = longest = n = 0
todo = [('\\\\?\\' + BASE, 0, None)]
while todo:
    if time.time() - t0 > 50:
        print('TIME, left', len(todo)); break
    d, depth, key = todo.pop()
    try:
        es = list(os.scandir(d))
    except OSError as e:
        odd.append(('scandir', d, repr(e))); continue
    for e in es:
        n += 1
        p = e.path
        rel = p[len(BASE) + 5:]
        parts = rel.split('\\')
        try:
            s = os.lstat(p)
        except OSError as x:
            odd.append(('lstat', p, repr(x))); continue
        k = '\\'.join(parts[:3 if parts[0] == 'w' and len(parts) > 1 and parts[1] == 'run41' else 2 if parts[0] == 'w' else 1])
        c = per.setdefault(k, [0, 0, 0, 0, 0, 0])   # files folders links bytes newest_mtime newest_ctime
        deep = max(deep, depth + 1); longest = max(longest, len(p) - 4)
        a = s.st_file_attributes
        if a & 0x400:
            tags[hex(s.st_reparse_tag)] += 1
            links.append((p[4:], os.readlink(p), os.path.realpath(p)))
            c[2] += 1; continue
        try:
            p.encode('gbk')
        except UnicodeEncodeError:
            odd.append(('not gbk', ascii(p[4:]), ''))
        if parts[-1] != parts[-1].rstrip(' .'):
            odd.append(('ends with dot or space', ascii(p[4:]), ''))
        if stat.S_ISDIR(s.st_mode):
            if rel != k: c[1] += 1
            ro['dir ro'] += bool(a & 1)
            todo.append((p, depth + 1, k))
        else:
            c[0] += 1; c[3] += s.st_size
            ro['file ro'] += bool(a & 1); ro['hidden/system'] += bool(a & 6); ro['offline/cloud'] += bool(a & 0x401000)
            if a & 0xA00: big[0] += 1; big[1] += s.st_size
            if s.st_nlink > 1 and (s.st_dev, s.st_ino) in multi: dup[0] += 1; dup[1] += s.st_size
            if s.st_nlink > 1:
                x = multi.setdefault((s.st_dev, s.st_ino), [s.st_nlink, 0, set()]); x[1] += 1; x[2].add(k)
        c[4] = max(c[4], s.st_mtime)
        c[5] = max(c[5], getattr(s, 'st_birthtime', 0))
print('things', n, 'seconds', round(time.time() - t0, 1), 'deepest', deep, 'longest', longest, 'tags', dict(tags), dict(ro))
b = os.path.normcase(BASE) + '\\'
bad = [x for x in links if not os.path.normcase(x[2].replace('\\\\?\\', '')).startswith(b)]
print('links', len(links), 'lead out', len(bad), bad[:5], 'sample', links[:2])
print('files with more names', len(multi), 'names not all seen', [(v[0], v[1], sorted(v[2])) for v in multi.values() if v[0] != v[1]][:5])
print('odd', len(odd), Counter(x[0] for x in odd), odd[:12])
print('second names: files, bytes counted twice', dup, 'sparse or compressed', big)
OUT.write_text(json.dumps(dict(per=per, now=time.time())), 'utf-8')
