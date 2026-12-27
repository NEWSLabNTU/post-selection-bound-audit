"""expand_return.py DRAFT OUT [KEY=VALUE ...]: short paths, line numbers found by text (@LINE: one match, @LINE1: first match), digests, and KEY=@file:A-B blocks."""
import hashlib, re, sys
from pathlib import Path
D = Path(__file__).resolve().parents[1]
T5 = D.parents[2]
P = r'T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020'
t = Path(sys.argv[1]).read_text(encoding='utf-8')
for a in sys.argv[3:]:
    k, v = a.split('=', 1)
    if v.startswith('@'):
        name, span = v[1:].rsplit(':', 1)
        first, last = (int(x) for x in span.split('-'))
        v = '\n'.join((D / 'records' / name).read_text(encoding='utf-8').splitlines()[first - 1:last])
    assert k in t, k
    t = t.replace(k, v)
t = t.replace('@R\\', P + '\\records\\').replace('@P\\', P + '\\')
out = []
for line in t.split('\n'):
    path = lambda: T5 / line.split(' | ')[2].strip()[3:].replace('\\', '/')
    m = re.search(r'\| @LINE(1?):(.*?) \| contains', line)
    if m:
        all_lines = path().read_text(encoding='utf-8').splitlines()
        rows = [i for i, x in enumerate(all_lines, 1) if m.group(2) in x]
        assert rows and (m.group(1) or len(rows) == 1), (m.group(2), rows)
        assert re.search(r'contains "(.*)"$', line).group(1) in all_lines[rows[0] - 1], line
        line = line.replace('@LINE' + m.group(1) + ':' + m.group(2), str(rows[0]))
    if line.endswith('| @SHA'):
        line = line[:-4] + hashlib.sha256(path().read_bytes()).hexdigest()
    out.append(line)
Path(sys.argv[2]).write_bytes('\n'.join(out).encode())
print('expanded', sum(1 for x in out if re.match(r'[CN]\d\d \|', x)))
