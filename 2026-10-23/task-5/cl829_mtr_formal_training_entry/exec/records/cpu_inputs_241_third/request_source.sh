nvidia-smi || exit $?
python3 -I -B - 241 <<'CL829_STATUS'
"""Read the current allowed H5 descriptor of the two already observed CPU scanners."""

import json
import os
import sys
from datetime import datetime
from pathlib import Path


JOBS = {
    '241': (2799073, '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python',
            ('/home/thsxw/cl722_supp06_20261129/products/', '/home/thsxw/cl417_evo_relocated/womd_train/cache_v2/')),
    '243': (1827059, '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python',
            ('/mnt/disk1/thsxw/cl722_supp04_20261129/', '/mnt/disk1/thsxw/cl722_supp06_20261129/products/',
             '/mnt/disk1/thsxw/cl447_wayformer_h5/h5/')),
}


def main():
    host = sys.argv[1]
    pid, interpreter, allowed = JOBS[host]
    process = Path(f'/proc/{pid}')
    if not process.exists():
        print(json.dumps({'pid': pid, 'exists': False}), flush=True)
        return
    args = (process / 'cmdline').read_bytes().split(b'\0')[:-1]
    expected = [item.encode() for item in (interpreter, '-I', '-B', '-')]
    if process.stat().st_uid != os.getuid() or args != expected:
        raise ValueError('Known scanner process identity changed')
    active = []
    for descriptor in (process / 'fd').iterdir():
        target = os.readlink(descriptor)
        if target.endswith('.h5'):
            if not target.startswith(allowed):
                raise ValueError('Scanner has an H5 outside the approved input scopes')
            active.append(target)
    print(json.dumps({'time': datetime.now().astimezone().isoformat(), 'pid': pid, 'active_training_h5': active,
                      'io': (process / 'io').read_text()}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()

CL829_STATUS
