"""PC only, research 11, 2026-12-22. File-level difference of two package folders: removed, added and changed files
with both digests; unified line diff for the binding files named on the command line (short text files only).
usage: diff5.py <A code root> <B code root> <out txt (new)> [relative file for a line diff ...]"""
import difflib, hashlib, sys
from pathlib import Path
A, B, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(sys.argv[3])
show = sys.argv[4:]


def tree(r):
    return {p.relative_to(r).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in r.rglob('*') if p.is_file()}


a, b = tree(A), tree(B)
lines = ['A %s  FILES.json %s  (%d files)' % (A, a.get('FILES.json'), len(a)),
         'B %s  FILES.json %s  (%d files)' % (B, b.get('FILES.json'), len(b))]
for k in sorted(set(a) - set(b)):
    lines.append('REMOVED  %s  %s' % (k, a[k]))
for k in sorted(set(b) - set(a)):
    lines.append('ADDED    %s  %s' % (k, b[k]))
for k in sorted(set(a) & set(b)):
    if a[k] != b[k]:
        lines.append('CHANGED  %s  %s -> %s' % (k, a[k], b[k]))
lines.append('unchanged: %d' % sum(a[k] == b[k] for k in set(a) & set(b)))
for k in show:
    x = (A / k).read_text('utf8').splitlines() if k in a else []
    y = (B / k).read_text('utf8').splitlines() if k in b else []
    lines.append('---- line diff ' + k)
    lines.extend(l[:260] for l in difflib.unified_diff(x, y, 'A/' + k, 'B/' + k, n=0, lineterm=''))
text = '\n'.join(lines) + '\n'
with out.open('x', encoding='utf8') as f:
    f.write(text)
print(text, end='')
