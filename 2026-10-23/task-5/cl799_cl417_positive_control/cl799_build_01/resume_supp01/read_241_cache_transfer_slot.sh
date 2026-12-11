nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec /usr/bin/timeout 20s python3 -I -B -S - <<'PY'
import hashlib
import json
import os
from pathlib import Path

root = Path('/home/thsxw/cl417_exposure/cl799_train_20261130_01')
filename = root / 'incoming.CACHE_TRAIN.tar.gz'
membership = root / 'membership.pass.json'
if root.resolve(strict=True) != root or root.stat().st_uid != os.getuid() or membership.resolve(strict=True) != membership:
    raise ValueError('not the established membership root')
raw = membership.read_bytes()
if json.loads(raw)['status'] != 'P2_PASS':
    raise ValueError('membership not verified')
space = os.statvfs(root)
print('CL799_TRANSFER_SLOT', json.dumps({'membership_sha256': hashlib.sha256(raw).hexdigest(),
      'target': str(filename), 'exists': os.path.lexists(filename), 'device': root.stat().st_dev,
      'available_bytes': space.f_bavail * space.f_frsize}, sort_keys=True), flush=True)
if os.path.lexists(filename):
    raise SystemExit(2)
PY
