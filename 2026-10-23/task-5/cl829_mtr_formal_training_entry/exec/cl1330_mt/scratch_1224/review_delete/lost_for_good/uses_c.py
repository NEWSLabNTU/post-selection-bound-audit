"""Files of the three delivery folders and of scratch_1224 (not review_delete, not w) that name a path below the scratch folder on C:; does the path lie in an entry of the list, is it there now, is its content on D:."""
import os, re
from collections import Counter, defaultdict
from pathlib import Path
import common_lost as K
R = Path(K.R)
pat = re.compile(r'424216203035[/\\]+scratchpad((?:[/\\]+[A-Za-z0-9_.,=+%~-]+)*)')
out = defaultdict(lambda: defaultdict(set)); n = 0
roots = [R / d for d in ('first_read_fields', 'first_read_parent', 'first_read_final')]
for r in roots:
    for a, ds, fs in os.walk(r):
        for x in fs:
            p = os.path.join(a, x)
            if os.path.getsize(K.L(p)) > 3e6 or x.endswith(('.npz', '.pkl', '.npy', '.pyc')): continue
            n += 1
            t = open(K.L(p), 'rb').read().decode('utf-8', 'replace')
            for m in pat.findall(t):
                q = re.sub(r'[/\\]+', '\\\\', m).strip('\\').rstrip('.,')
                e = K.ent(K.S + '\\' + q) if q else None
                out[os.path.splitext(x)[1]][(e or ('outside: ' + q.split('\\')[0] if q else 'scratchpad itself'))].add(p[len(K.R) + 1:])
print('files looked at', n)
for k, v in out.items():
    print('##', k)
    for e, s in sorted(v.items(), key=lambda z: -len(z[1]))[:18]: print('   %-34s %4d files, e.g. %s' % (e, len(s), sorted(s)[:3]))
