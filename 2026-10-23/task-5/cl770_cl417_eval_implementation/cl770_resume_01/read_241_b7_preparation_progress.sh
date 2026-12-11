nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec python3 -I -B -S - <<'COUNTS'
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path

root = Path('/home/thsxw/cl417_exposure/cl770_b7_synthetic_20261129_01')
assert root.resolve(strict=True) == root and root.stat().st_uid == os.getuid()
views = ('mx/w', 'my/w', 'scenes', 'scenes_edge')
print('CL770_B7_PREP_COUNTS ' + json.dumps({
    'at': datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
    'counts': {name: sum(1 for e in os.scandir(root / name) if e.is_file(follow_symlinks=False))
               if (root / name).is_dir() else 0 for name in views}
}, sort_keys=True), flush=True)
COUNTS
