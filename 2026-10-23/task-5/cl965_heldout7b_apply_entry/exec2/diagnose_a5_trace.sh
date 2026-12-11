set -eu
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
free -g
root=/home/thsxw/cl965_stage2/a5
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nice -n 19 "$py" -I -B - "$root" <<'PY'
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
normal = ('/usr/', '/lib/', '/etc/', '/proc/', '/dev/', '/mnt/evo/thsxw/unitraj_av2_v1/env/')
for case in ('allowed', 'protected'):
    for line in (root / f'{case}.trace').read_text().splitlines():
        match = re.search(r'\)\s*=\s*\d+<(/[^>]+)>', line)
        if match is not None and not match[1].startswith((*normal, str(root / 'code') + '/')):
            print(case, re.sub(r'[0-9]{4}(\.[0-9]{2}){5}_veh-[0-9]+', '<REC>', line))
PY
