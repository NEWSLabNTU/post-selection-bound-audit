#!/usr/bin/env bash
nvidia-smi || exit 30
set -euo pipefail
cd /mnt/evo/thsxw/womd_eval/formal_v1
python3 -B - <<'PY'
import json
import math
import shutil
import subprocess
from pathlib import Path

def used(path):
    return int(subprocess.check_output(['du', '-sB1', path], text=True).split()[0]) if Path(path).exists() else 0

formal_bytes = used('.')
cache_bytes = used('cache')
index = Path('cache/WINDOWS.jsonl')
complete = [json.loads(row) for row in index.read_bytes().splitlines(keepends=True) if row.endswith(b'\n')] if index.exists() else []
with Path('stage0/windows.jsonl').open() as stream:
    sizes = [(w['context_occupancy'], w['L']) for w in map(json.loads, stream)]
assert len(sizes) == 5867
before_actions = sum(1 + 2*n + 14*outside for n, outside in sizes)
assert len(complete) <= len(sizes)
estimate = math.ceil(cache_bytes*len(sizes)/len(complete)) if complete else None
free = shutil.disk_usage('/mnt/evo').free
xy30 = before_actions*(6*30*2*4+163)+len(sizes)*(6*60*5*4+16384)
post_inputs = free-max(0,estimate-cache_bytes) if estimate is not None else None
print('CL250_CACHE_PROJECTION '+json.dumps(dict(
    formal_bytes=formal_bytes,cache_bytes=cache_bytes,windows_done=len(complete),
    population=len(sizes),projected_cache_bytes=estimate,available_bytes=free,
    xy30_one_seed_bytes_conservative=xy30,projected_free_after_inputs_bytes=post_inputs,
    projected_R_xy30_bytes=post_inputs-3*xy30-10_000_000_000 if post_inputs is not None else None,
    markers=sorted(p.name for p in Path.cwd().glob('DONE_*'))+sorted(p.name for p in Path.cwd().glob('STOP_*')),
)))
PY
