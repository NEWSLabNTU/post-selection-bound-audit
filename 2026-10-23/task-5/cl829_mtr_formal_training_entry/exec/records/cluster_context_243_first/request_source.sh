nvidia-smi || exit $?
env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ionice -c3 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - 243 <<'CL829_STATUS'
"""Read the owning CL722 source route, cluster library defaults and native anchor digests."""

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import sklearn
from sklearn.cluster import KMeans


host, = sys.argv[1:]
if host == '241':
    root = Path('/home/thsxw/cl722_supp06_20261129')
    expected = '9c12bbdbb28e006afd42755215b92f2ec3dc4f346a4a6ad904674fef1f24a90f'
    source = Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
elif host == '243':
    root = Path('/mnt/disk1/thsxw/cl722_supp06_20261129')
    expected = '12070f48c2f491a09eca143988b9e982b89838c9b5dd3839a78854098158f036'
    source = None
else:
    raise ValueError('Unknown cluster host')
binding = root / 'build_bindings.json'
raw = binding.read_bytes()
if hashlib.sha256(raw).hexdigest() != expected:
    raise ValueError('Owning build binding changed')
shared = json.loads(raw)['shared']
if source is None:
    source = Path(shared['unitraj_root'])
anchors = []
for horizon in (6, 8):
    path = source / f'unitraj/models/mtr/cluster_64_center_dict_{horizon}s.pkl'
    if path.resolve(strict=True) != path or not path.is_file():
        raise ValueError('Native anchor path is not canonical')
    payload = path.read_bytes()
    anchors.append({'path': str(path), 'bytes': len(payload), 'sha256': hashlib.sha256(payload).hexdigest()})
print(json.dumps({'host': host, 'numpy': np.__version__, 'sklearn': sklearn.__version__,
                  'sklearn_source': sklearn.__file__, 'kmeans_defaults': KMeans(n_clusters=64).get_params(),
                  'source_root': str(source), 'native_anchors': anchors,
                  'binding_sha256': expected}, sort_keys=True), flush=True)

CL829_STATUS
