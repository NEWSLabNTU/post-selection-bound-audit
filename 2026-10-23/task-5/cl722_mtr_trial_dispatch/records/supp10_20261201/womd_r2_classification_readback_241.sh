nvidia-smi -L
set -euo pipefail
date -Ins
cd /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
printf '%s  %s\n' 419957098e3328e5ad57a9a123845b8b2611b659733a7b27d389540bcbe73fb5 womd_owner_mount_241_r2.py | sha256sum -c -
/usr/bin/python3 -I -S -B - <<'PY'
import json
import os
import runpy


namespace = runpy.run_path('womd_owner_mount_241_r2.py')
rows = sorted(namespace['own_activity'](os.getuid()), key=lambda row: row['pid'])
print('SUPP10_WOMD_R2_CLASSIFICATION_READBACK', json.dumps(rows, sort_keys=True))
PY
date -Ins
