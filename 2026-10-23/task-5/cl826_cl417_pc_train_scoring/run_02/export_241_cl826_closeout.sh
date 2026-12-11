#!/usr/bin/env bash
set -euo pipefail
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$py" -I -B - /home/thsxw/cl417_exposure/cl826_pc_train_scoring_20261201_02_r2 241 <<'CL826_EXPORT_PY'
import base64
import gzip
import hashlib
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])
kind = sys.argv[2]
if kind == "241":
    c = root / "score_control"
    if (c / "exit_code").read_text().strip() != "0":
        raise ValueError("score process did not exit successfully")
    products = [
        "score/READOUT.json", "score/OUTPUTS.json",
        "score/J_daily_tables.json", "score/H_daily_tables.json", "score/Hdel_daily_tables.json",
        "score/M_X_per_window.json", "score/M_Y_per_window.json",
        "score/M_X/windows.csv", "score/M_X/SUMMARY.json", "score/M_Y/windows.csv", "score/M_Y/SUMMARY.json",
        "score_control/stdout.txt", "score_control/stderr.txt", "score_control/exit_code",
        "records/p1.stdout.txt", "records/p1.stderr.txt",
        "records/score_synthetic.stdout.txt", "records/score_synthetic.stderr.txt",
    ]
    raw_manifest = json.loads((root / "score/OUTPUTS.json").read_bytes())
    for model in ("M_X", "M_Y"):
        raw = f"{model}/actions.csv"
        path = root / "score" / raw
        entry = raw_manifest[raw]
        if not path.is_file() or path.is_symlink() or path.stat().st_size != entry["bytes"]:
            raise ValueError("action artifact identity differs: " + raw)
        print("CL826_ACTION_ORIGINAL", json.dumps(dict(path=str(path), **entry), sort_keys=True))
else:
    if (root / "capture_control/exit_code").read_text().strip() != "0":
        raise ValueError("training target capture did not exit successfully")
    products = [
        "capture/history.pass.json", "capture/targets.pass.json", "capture/label_read_started.json",
        "capture_control/stdout.txt", "capture_control/stderr.txt", "capture_control/exit_code",
        "records/p2_synthetic.stdout.txt", "records/p2_synthetic.stderr.txt",
    ]
for name in products:
    path = root / name
    if not path.is_file() or path.is_symlink():
        raise ValueError("missing artifact: " + name)
    raw = path.read_bytes()
    compressed = gzip.compress(raw, mtime=0)
    print("CL826_PRODUCT", json.dumps(dict(site=kind, name=name, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(),
                                          compressed_sha256=hashlib.sha256(compressed).hexdigest()), sort_keys=True))
    encoded = base64.b64encode(compressed).decode("ascii")
    for start in range(0, len(encoded), 10000):
        print("CL826_BYTES", encoded[start:start + 10000])
    print("CL826_END", name)
print("CL826_EXPORT", kind, len(products))
CL826_EXPORT_PY
