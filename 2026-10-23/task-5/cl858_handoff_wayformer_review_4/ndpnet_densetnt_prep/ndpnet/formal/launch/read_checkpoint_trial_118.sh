set -eu
R=/home/thsxw/ndpnet_womd_prep_20261202
O="$R/one_center_checkpoint/20261006"
PY=/home/thsxw/cl820/cl823/venv/bin/python
PYTHONPATH="$R/deps" "$PY" - "$O" <<'PY'
import json, sys, torch
from pathlib import Path
out = Path(sys.argv[1])
for name in ("last.ckpt", "epoch32.ckpt"):
    p = out / name
    state = torch.load(p, map_location="cpu", weights_only=False, mmap=True)
    print(json.dumps(dict(name=name, epoch=state["epoch"], global_step=state["global_step"], bytes=p.stat().st_size)))
PY
grep 'ADAMW_UPDATED\|"event": "fit_end"' "$R/one_center_checkpoint/20261006.log" | tail -n 2
