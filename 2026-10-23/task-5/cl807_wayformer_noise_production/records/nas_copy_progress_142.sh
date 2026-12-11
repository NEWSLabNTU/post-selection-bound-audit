#!/usr/bin/env bash
set -eu
findmnt -T /home/thsxw/labdrive_home -o TARGET,SOURCE,FSTYPE -n
exec /usr/bin/python3 -I -S -B - <<'PY'
import json
from pathlib import Path
cache=Path('/home/thsxw/labdrive_home/wayformer_cl807/history_7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d')
names=[p.name for p in cache.iterdir()]
print('CL807_NAS_COPY_OBSERVED',json.dumps(dict(published_npz=sum(n.endswith('.npz') for n in names),
    index_published='INDEX.json' in names,copy_receipt_exists=Path('/tmp3/thsxw_wf/cl807/s06_nas_input_prep/NAS_COPY_RECEIPT_S06.json').is_file())))
PY
