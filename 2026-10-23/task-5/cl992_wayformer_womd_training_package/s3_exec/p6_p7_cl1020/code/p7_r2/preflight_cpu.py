"""CPU preflight after P6 lands, before the P7 release is signed: preflight_cpu.py PARAMS_JSON PARAMS_SHA256 WINDOWS
Loads the moved checkpoint into the moved source (strict key and shape match, epoch 150), then forwards the first
WINDOWS windows twice on the CPU.  Prints only pass facts; stores no prediction and writes no file."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

import ref_xy30 as R


def main():
    raw = Path(sys.argv[1]).read_bytes()
    R.need(hashlib.sha256(raw).hexdigest() == sys.argv[2], 'parameter file digest differs')
    p = json.loads(raw)
    R.need(set(p) == R.NEED, 'parameter names differ')
    from wfledger import adapter as A
    import h5py
    import torch
    files, rows = R.landing(p)
    model = A.load_wayformer_checkpoint(R.model_factory(files, rows), files / p['checkpoint'], p['checkpoint_sha256'],
                                        config_sha256=p['config_sha256'], source_sha256='0' * 64, device='cpu')
    R.need(R.sha_file(p['cache']) == p['cache_sha256'], 'P5 cache digest differs')
    with h5py.File(p['cache'], 'r') as cache:
        ids = sorted(cache.keys(), key=lambda s: s.encode('utf-8'))
        R.need(len(ids) == p['windows'], 'window count differs')
        names = ids[:int(sys.argv[3])]
        fields = {f: np.stack([cache[n][f][()] for n in names]) for f in R.FIELDS}
    one, two = model.forward(fields), model.forward(fields)
    same = all(a.tobytes() == b.tobytes() for a, b in zip(one, two))
    print('PREFLIGHT_PASS', json.dumps(dict(
        windows=len(names), parameters=sum(v.numel() for v in model.model.parameters()), epoch=model.identity['epoch'],
        checkpoint_sha256=model.identity['checkpoint_sha256'], finite=bool(np.isfinite(one[0]).all()), repeat_identical=same,
        torch=str(torch.__version__), unitraj_modules=sorted(k for k, v in sys.modules.items() if k.startswith('unitraj') and getattr(v, '__file__', None)))), flush=True)


if __name__ == '__main__':
    main()
