nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
set -euo pipefail
umask 077
W=/home/thsxw/mtr_eval_118_20261212/prod_r1/ckpt_s08_local
mkdir $W
cd $W
cat > prep_ckpt_s08.py <<'EOF_F'
"""Copy the seed-08 final checkpoint to this machine's disk in parallel pieces, compute its digest, and compare every tensor with the digests that the
training side wrote beside the replica.  Reads weights only.  usage: python -B prep_ckpt_s08.py REPLICA DEST_DIR"""
import hashlib
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

src, d = sys.argv[1], Path(sys.argv[2])
dst, t, part = d / Path(src).name.replace('.replica', ''), time.time(), 4 << 20
before = os.stat(src)
with open(dst, 'xb') as f:
    f.truncate(before.st_size)


def piece(at):
    end = min(before.st_size, at + part)
    with open(src, 'rb') as r, open(dst, 'r+b') as w:
        r.seek(at)
        w.seek(at)
        while at < end:
            b = r.read(min(1 << 20, end - at))
            if not b:
                raise SystemExit('REFUSED: short read')
            w.write(b)
            at += len(b)


with ThreadPoolExecutor(20) as ex:
    list(ex.map(piece, range(0, before.st_size, part)))
after = os.stat(src)
if (after.st_size, after.st_mtime_ns) != (before.st_size, before.st_mtime_ns):
    raise SystemExit('REFUSED: the replica changed while it was read')
h = hashlib.sha256()
with open(dst, 'rb') as f:
    for b in iter(lambda: f.read(1 << 22), b''):
        h.update(b)
print('COPY', dst, before.st_size, h.hexdigest(), 'seconds', round(time.time() - t, 1), flush=True)
import torch  # noqa: E402
raw = open(src + '.tensor_digests.json', 'rb').read()
want = json.loads(raw)['components']
ck = torch.load(dst, map_location='cpu', weights_only=False)
state = ck['state_dict']
checked = wrong = missing = 0
keys = {k: v for k, v in want.items() if 'sha256' in v and 'state_dict' in k}
for name, x in state.items():
    hit = [k for k in keys if k.replace('"', '').split('state_dict/', 1)[-1] == name]
    if len(hit) != 1:
        missing += 1
        continue
    v = keys[hit[0]]
    same = hashlib.sha256(x.detach().contiguous().numpy().tobytes()).hexdigest() == v['sha256'] and list(x.shape) == v['shape']
    checked += 1
    wrong += not same
print('TENSORS', json.dumps(dict(state=len(state), checked=checked, wrong=wrong, missing=missing, receipt_state_entries=len(keys), receipt_sha256=hashlib.sha256(raw).hexdigest(), epoch=ck.get('epoch'),
                                 global_step=ck.get('global_step'), top_keys=sorted(map(str, ck))[:20])), flush=True)
print('run ids', [str(v)[:80] for k, v in ck.items() if 'run' in str(k).lower() or 'ident' in str(k).lower()][:4], flush=True)
EOF_F
date -Is
CUDA_VISIBLE_DEVICES= /home/thsxw/cl820/cl823/venv/bin/python -B prep_ckpt_s08.py /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008/a0002/epoch=040-b6ed211df6bff4dea.ckpt.replica $W
date -Is
echo CKPT_DONE
