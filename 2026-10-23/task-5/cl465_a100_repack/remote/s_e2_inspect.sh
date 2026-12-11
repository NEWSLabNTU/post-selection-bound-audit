nvidia-smi -L >/dev/null
/home/thsxw/cl464/venv310/bin/python -B - <<'PYEOF'
import h5py, numpy as np
p = '/tmp3/thsxw_wf/data/train-s02-batch-0001-wayformer-full-a2/0.h5'
f = h5py.File(p, 'r')
print('libver', f.libver, 'userblock', f.userblock_size, 'file attrs', dict(f.attrs))
gcpl = f.id.get_create_plist(); print('root link creation order flags', gcpl.get_link_creation_order())
keys = list(f.keys()); print('groups', len(keys), keys[:3], keys[-2:])
g = f[keys[0]]
print('group attrs', dict(g.attrs), 'group crt order', g.id.get_create_plist().get_link_creation_order())
tot = 0
for k in g.keys():
    d = g[k]; dc = d.id.get_create_plist()
    print('%-28s %-12s %-18s chunks=%s comp=%s layout=%s attrs=%s nbytes=%d' % (k, d.dtype, d.shape, d.chunks, d.compression, dc.get_layout(), dict(d.attrs), d.id.get_storage_size()))
    tot += d.id.get_storage_size()
print('first-group storage bytes', tot)
sizes = set(tuple(sorted(f[k].keys())) for k in keys[:200]); print('distinct key sets in first 200', len(sizes))
PYEOF
