"""Text, section 2: after finish() every file has the bytes of a run without a fault. Compared as files, nothing left out."""
import json
from pathlib import Path
T = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff9_t4')
ok = T / 'refuse/ok'
for name, seed in (('2 finished s06_write_twice', 's06_write_twice'), ('2 finished s06_write_none', 's06_write_none'), ('1 finished paths_stream', 's06_paths_stream')):
    f = T / 'refuse' / name
    print(name, '| joint members with other bytes:', [p.name for p in sorted(ok.iterdir()) if p.read_bytes() != (f / p.name).read_bytes()])
    for p in sorted((T / seed / 'later').iterdir()):
        arm = p.name.rsplit('_', 1)[0]; a, b = p.read_bytes(), (T / 's06' / arm).read_bytes()
        print('    %-16s same bytes %s, same but for its own name %s' % (p.name, a == b, a.replace(p.name.encode(), arm.encode(), 1) == b))
x, y = (json.loads((T / 'refuse' / q / 'MTR_F_PROJECTION_PRIVATE.json').read_bytes()) for q in ('ok', '2 finished s06_write_twice'))
print({k: (x.get(k), y.get(k)) for k in x if x[k] != y[k]})
