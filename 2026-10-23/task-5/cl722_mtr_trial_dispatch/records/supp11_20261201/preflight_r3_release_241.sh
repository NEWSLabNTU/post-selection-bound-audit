nvidia-smi -L
set -euo pipefail
date -Ins
cd /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
/usr/bin/python3 -I -S -B - <<'PY'
import hashlib
import json
import os
import signal
import socket
from pathlib import Path

runtime = Path('/home/thsxw/cl722_supp06_20261129/supp09_owner_mount')
target = Path('/home/thsxw/labdrive_home/mtr_womd_lzf_v1')
assert socket.gethostname() == 'newslab-server-241' and os.getuid() == 1000090
assert Path.cwd() == runtime and runtime.resolve(strict=True) == runtime
assert hasattr(signal, 'pidfd_send_signal')
os.close(os.pidfd_open(os.getpid()))
mount, = [line.split() for line in Path('/proc/self/mountinfo').read_text().splitlines() if line.split()[4] == str(target.parent)]
assert mount[mount.index('-') + 1:mount.index('-') + 3] == ['fuse.sshfs', 'thsxw@140.112.28.100:/home']
assert target.resolve(strict=True) == target and target.stat().st_dev == target.parent.stat().st_dev
assert os.access(target, os.W_OK)
for name, digest in {'source_manifest.json':'da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1',
                     'womd_owner_mount_241_r2.py':'419957098e3328e5ad57a9a123845b8b2611b659733a7b27d389540bcbe73fb5'}.items():
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest() == digest
names = ('womd_owner_mount_241_r3.py', 'controller_binding_r3.json', 'womd_switch_r3_241.py', 'trial_run03.pid', 'full_run03.pid')
occupied = [name for name in names if os.path.lexists(name)]
assert not occupied, occupied
space = os.statvfs(target)
free = space.f_bavail * space.f_frsize
assert free >= 207770522588
old_pid = int(Path('trial_run02.pid').read_text())
old_exit = Path('trial_run02.exit')
print('SUPP12_WOMD_PREFLIGHT', json.dumps({'owner_mount': mount[0], 'free_bytes': free, 'old_wrapper_pid': old_pid,
      'prior_exit': old_exit.read_text().strip() if old_exit.exists() else None, 'pidfd_available': True}))
PY
date -Ins
