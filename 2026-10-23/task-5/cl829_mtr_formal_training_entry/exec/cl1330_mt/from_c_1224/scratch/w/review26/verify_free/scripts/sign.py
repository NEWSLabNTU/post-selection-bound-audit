"""F_decision with changed signs, given to the acceptance. sign.py <package> <root of a finished run> <new folder>"""
import json, shutil, sys
from pathlib import Path
import numpy as np
pkg, root, out = (Path(x).resolve() for x in sys.argv[1:4])
sys.path[:0] = [str(pkg / 'code')]
import check_records42 as K
out.mkdir(parents=True)
for seed in (20261006, 20261007, 20261008):
    there = [p for f in json.loads((root / ('admin/HANDED_%d.json' % seed)).read_bytes())['folders'] for p in Path(f).iterdir() if '.' not in p.name]
    blob = next(p for p in there if p.name == 'F_decision').read_bytes()
    line, _, rest = blob.partition(b'\n')
    n = json.loads(line)['arrays'][0][1][0]
    assert json.loads(line)['arrays'][0][0] == 'projection'
    x = np.frombuffer(rest[:8 * n], '<f8')
    print(seed, 'projections positive', int((x > 0).sum()), 'negative', int((x < 0).sum()))
    for name, y in (('as sealed', x), ('all turned', -x), ('no signs', abs(x)), ('half of it', x / 2)):
        d = out / ('%d_%s' % (seed, name.replace(' ', '_'))); d.mkdir()
        for p in there:
            shutil.copy(p, d / p.name)
        (d / 'F_decision').write_bytes(line + b'\n' + (y + 0.).astype('<f8').tobytes() + rest[8 * n:])
        rc, *more = K.verdict(d)
        print('   ', name, '| rc', rc, '|', str(more[0])[:200])
