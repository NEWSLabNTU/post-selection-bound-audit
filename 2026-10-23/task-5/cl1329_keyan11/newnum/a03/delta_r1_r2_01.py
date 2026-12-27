"""PC-only. Shows that build r2 differs from the reviewed build r1 by the owner's two confirmation files and the
digests that follow from them, and by nothing else. Every changed line is normalised by replacing the known
r1 value with the known r2 value; a line that is still different afterwards is reported.
Usage: python -I -B delta_r1_r2_01.py <a03 folder> <output file (new)>"""
import hashlib, json, sys
from pathlib import Path

K = Path(sys.argv[1])
A, B = K / 'r1', K / 'r2'
sha = lambda b: hashlib.sha256(b).hexdigest()
skip = {'PLACEHOLDER_verdict.txt', 'S1_CHECK.sha256', 'CHANGES.diff', 'BUILD.json'}
files = lambda r: {p.relative_to(r).as_posix(): p.read_bytes() for p in r.rglob('*') if p.is_file() and p.name not in skip}
a, b = files(A), files(B)
out = ['files r1 %d r2 %d same names %s' % (len(a), len(b), set(a) == set(b))]
ba, bb = json.loads((A / 'BUILD.json').read_bytes()), json.loads((B / 'BUILD.json').read_bytes())
pairs = {ba['bind'][k]: bb['bind'][k] for k in ba['bind'] if ba['bind'][k] != bb['bind'][k]}
out.append('bound values that differ: %s' % sorted(k for k in ba['bind'] if ba['bind'][k] != bb['bind'][k]))
pairs[ba['remedy_file']] = bb['remedy_file']
pairs[ba['request_file']] = bb['request_file']
pairs['newnum/a03/r1/'] = 'newnum/a03/r2/'
changed = [n for n in sorted(a) if a[n] != b.get(n)]
for n in changed:
    pairs[sha(a[n])] = sha(b[n])
bad = 0
for n in changed:
    t = a[n].decode('utf-8')
    for old, new in pairs.items():
        t = t.replace(old, new)
    ok = t.encode('utf-8') == b[n]
    bad += not ok
    out.append('%s | %s | %s -> %s' % ('explained' if ok else 'NOT EXPLAINED', n, sha(a[n])[:12], sha(b[n])[:12]))
out.append('unchanged byte for byte: %d of %d' % (len(a) - len(changed), len(a)))
out.append('RESULT %s, %d changed files, %d not explained' % ('PASS' if not bad and set(a) == set(b) else 'FAIL', len(changed), bad))
with Path(sys.argv[2]).open('x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
