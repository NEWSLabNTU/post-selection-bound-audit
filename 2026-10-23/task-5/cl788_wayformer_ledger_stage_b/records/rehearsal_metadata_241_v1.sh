#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from datetime import datetime
import csv
import gzip
import hashlib
import json
from pathlib import Path
import shutil

base = Path('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer')
old = Path('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs')
h5 = base / 'real/h5/dev-v1-wayformer-full/0.h5'
reader = base / 'code/wayformer_read_config.json'
config = json.loads(reader.read_bytes())
settings = {k: config.get(k) for k in ('past_len', 'future_len', 'max_num_agents', 'starting_frame')}
targets = old / 'dev_targets_ego.csv.gz'
with gzip.open(targets, 'rt', encoding='utf-8-sig', newline='') as f:
    columns = csv.DictReader(f).fieldnames
bound = Path('/home/thsxw/cl133/inputs/dev2915.cbound.json')
anchor = json.loads(bound.read_bytes())['rows']
print('CL788_241_METADATA', json.dumps(dict(
    time=datetime.now().astimezone().isoformat(), h5_size_bytes=h5.stat().st_size,
    h5_inode=h5.stat().st_ino, h5_device=h5.stat().st_dev,
    h5_path=str(h5), h5_expected_bytes=50936357525,
    reader=str(reader), reader_sha256=hashlib.sha256(reader.read_bytes()).hexdigest(),
    settings=settings, target_columns=columns, bound_anchor_rows=len(anchor), bound_anchor_fields=sorted(anchor[0]),
    home_free_bytes=shutil.disk_usage('/home/thsxw').free
), sort_keys=True))
CL788_PY
