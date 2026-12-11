nvidia-smi
set -eu
date -Ins
for p in /usr/local/cuda/bin/nvcc /usr/local/cuda-12.8/bin/nvcc \
    /usr/local/cuda-12.6/bin/nvcc /usr/local/cuda-12.4/bin/nvcc /usr/bin/nvcc; do
    if test -x "$p"; then printf 'COMPILER %s\n' "$p"; "$p" --version; fi
done
for tool in gcc g++ ninja cmake; do
    if command -v "$tool"; then :; else printf 'UNAVAILABLE %s\n' "$tool"; fi
done
if test -r "$HOME/.ssh/known_hosts"; then
    if ssh-keygen -F 10.4.42.243 -f "$HOME/.ssh/known_hosts" >/dev/null; then
        printf 'PEER_TRUST 243 present\n'
    else
        printf 'PEER_TRUST 243 absent\n'
    fi
else
    printf 'PEER_TRUST 243 no-known-hosts-file\n'
fi
CUDA_VISIBLE_DEVICES='' timeout 75s /home/thsxw/cl464/venv310/bin/python -B - <<'PY'
import glob
import hashlib
import json
import os
import re

import torch
import pytorch_lightning

work = '/tmp3/thsxw_wf/formal_v3_2'
out = '/tmp3/thsxw_wf/train'
rid = 'formal-s20261008-v1'
with open(work + '/daemon_state.json', encoding='utf-8') as source:
    run = json.load(source)['runs'][rid]
print('ACTIVE', rid, run.get('pid'), run.get('state'), run.get('card'), run.get('started'))

with open(out + '/STATUS_CL471.md', encoding='utf-8') as source:
    recent = [line.rstrip() for line in source if f' | {rid} | ' in line]
print('STATUS', recent[-1] if recent else 'NO_MATCHING_LINE')

locations = glob.glob(f'{out}/{rid}/runs/*/timing_rank0.jsonl')
for path in locations:
    stat = os.stat(path)
    print('TIMING_PATH', path, 'BYTES', stat.st_size, 'INODE', stat.st_ino)
print('TIMING_COUNT', len(locations))

cfg_path = work + '/configs/' + rid + '.json'
with open(cfg_path, 'rb') as source:
    raw = source.read()
print('CONFIG', cfg_path, 'declared', run.get('config_sha256'), 'observed', hashlib.sha256(raw).hexdigest())
cfg = json.loads(raw)
print('CONFIG_HEADERS', sorted(cfg))
print('TORCH', torch.__version__, 'CUDA_BUILD', torch.version.cuda, 'LIGHTNING', pytorch_lightning.__version__)

app_path = work + '/configs/application_' + rid + '.json'
with open(app_path, 'rb') as source:
    app = source.read()
print('APPLICATION', app_path, hashlib.sha256(app).hexdigest())
for match in sorted(set(re.findall(rb'/tmp3/[a-zA-Z0-9_./-]*train-s02-batch-0001[a-zA-Z0-9_./-]*', raw + app))):
    print('BATCH_0001_REFERENCE', match.decode())
PY
date -Ins
