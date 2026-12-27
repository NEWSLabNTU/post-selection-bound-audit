nvidia-smi
set -euo pipefail
umask 077
ulimit -c 0
exec env -i PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -c 'import json,os,socket,time
from pathlib import Path
if socket.gethostname()!='"'"'newslab-server-241'"'"':raise ValueError('"'"'host'"'"')
p=Path('"'"'/home/thsxw/cl788/wfpdiff_cuda_standin/events.jsonl'"'"')
if p.resolve()!=p:raise ValueError('"'"'path'"'"')
rows=p.read_text().splitlines()
for row in rows:print(row,flush=True)
for leg in '"'"'ab'"'"':
    g=p.with_name('"'"'gpu_%s.tsv'"'"'%leg)
    if g.is_file():
        t=g.read_text().splitlines()
        print('"'"'gpu'"'"',leg,len(t),t[-1] if t else '"'"''"'"')
if json.loads(rows[-1])['"'"'event'"'"'] not in ('"'"'done'"'"','"'"'STOP'"'"'):
    os.getpgid(json.loads(rows[0])['"'"'pid'"'"'])
    print('"'"'runner present'"'"',time.time_ns())'
