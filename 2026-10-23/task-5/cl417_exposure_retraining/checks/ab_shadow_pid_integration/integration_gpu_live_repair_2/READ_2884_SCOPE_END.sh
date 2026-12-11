#!/bin/bash
set -eu
export LC_ALL=C
gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1)
test "$gpu" = '1, 00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
python3 -I -B -S - <<'PY'
from pathlib import Path
import stat, os
root = Path('/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r1')
assert root.resolve(strict=True) == root
for name in ('records/controller.stdout','records/controller_ready.json','records/controller_terminal.json','records/witness_origin.json','control/launch_hold.json','records/transport_lost.json','records/attempt_started.json'):
    p = root / name
    try:
        s = p.lstat()
    except FileNotFoundError:
        print(name, 'ABSENT')
        continue
    assert p.resolve()==p and stat.S_ISREG(s.st_mode) and s.st_uid==os.getuid() and s.st_nlink==1
    with p.open('rb') as fh:
        print(name, s.st_size, fh.read(8192).decode(errors='replace'))
PY
