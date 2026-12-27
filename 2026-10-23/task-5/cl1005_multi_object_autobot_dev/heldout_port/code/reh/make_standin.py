"""Synthetic labels for the rehearsal.  The future of a window = sealed S0 of system 20261006 + a t + b t^2 + noise, drawn from
PCG64(SeedSequence([20261214, 1183, 3])).  Nothing real beyond the sealed label-free package is read.
usage: python -I -B make_standin.py CODE_DIR PRELABEL_CONFIG ROOT      ROOT must not exist"""
import hashlib
import json
import os
import sys
code, cfg_path, root = sys.argv[1:]
sys.path.insert(0, code)
import h5py  # noqa: E402
import numpy as np  # noqa: E402
import ho_common as U  # noqa: E402
import join_labels as JL  # noqa: E402
os.umask(0o077)
cfg = json.load(open(cfg_path))
m = type('M', (), {'JL': JL})
pop, sealed = U.population(cfg, m)
n, S0 = pop.n, sealed[20261006]['actions']['S0']
g = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261214, 1183, 3])))
t = (np.arange(1, 31) * 0.1)[None, :, None]
y = S0 + g.normal(0, .25, (n, 1, 2)) * t + g.normal(0, .04, (n, 1, 2)) * t ** 2 + g.normal(0, .02, (n, 30, 2))
for d in ('', '/cache', '/cache/w', '/rel'):
    os.mkdir(root + d)
np.savez(root + '/labels.npz', y=y)
rows = []
for e, k in enumerate(pop.keys):
    b = json.dumps({'window_id': k, 'status': 'cached', 'h5_group': 'g_%05d' % e}).encode()
    open(root + '/cache/w/%05d.json' % e, 'xb').write(b)
    rows.append(json.dumps({'window_id': k, 'status': 'cached', 'meta_file': 'w/%05d.json' % e, 'meta_sha256': hashlib.sha256(b).hexdigest()}))
open(root + '/cache/HEADER.json', 'x').write(json.dumps({'synthetic': True}))
open(root + '/cache/WINDOWS.jsonl', 'x').write('\n'.join(rows) + '\n')
with h5py.File(root + '/standin.h5', 'w') as f:
    for e in range(n):
        q = f.create_group('g_%05d' % e)
        fut = np.zeros((60, 4))
        fut[:30, :2], fut[30:, :2] = y[e], y[e][-1]
        q['center_gt_trajs'], q['center_gt_trajs_mask'] = fut, np.ones(60, bool)
open(root + '/approval.md', 'x').write('synthetic approval stand-in (CL1183 rehearsal)\n')
open(root + '/ruling.md', 'x').write('synthetic owner ruling stand-in (CL1183 rehearsal)\n')
seal = sys.stdin.read().strip()
extra = {'standin_binding': {'approval_sha256': U.sha_file(root + '/approval.md'), 'a1_manifest_sha256': seal, 'heldout_h5_sha256': U.sha_file(root + '/standin.h5'),
                             'dev_h5_path': root + '/no_dev.h5', 'dev_h5_sha256': '0' * 64, 'dev_cache_windows_sha256': '0' * 64, 'standin_root': root},
         'reader': {'h5': root + '/standin.h5', 'cache_dir': root + '/cache', 'cache_windows_sha256': U.sha_file(root + '/cache/WINDOWS.jsonl'),
                    'approval_path': root + '/approval.md', 'approval_sha256': U.sha_file(root + '/approval.md')}}
U.put_json(root + '/extra.json', extra)
print('windows', n, 'h5', extra['standin_binding']['heldout_h5_sha256'])
