nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec python3 -I -B -S - <<'CL645'
import base64
import hashlib
import json
import os
from pathlib import Path
import stat

base = Path("/home/thsxw/cl417_exposure")
records = base / "s1_v3v2_live_20261125_3022/records"
mx = base / "mx_r3"
files = {
    "stdout.txt": records / "after_099/stdout.txt",
    "judge_stdout.txt": records / "after_099/judge_stdout.txt",
    "receipt.json": records / "after_099/receipt.json",
    "terminal.json": mx / "code/job/terminal.json",
    "run_record.json": mx / "runtime/cl417-mx-s20261007-v3/runs/a93dde243a8a4fddbdc3ff9f5bb9387b/run_record.json",
}
if records.resolve(strict=True) != records:
    raise RuntimeError("unexpected records path")
print("CL645_RECORD_NAMES " + json.dumps(sorted(os.listdir(records))))
for name, path in files.items():
    if path.resolve(strict=True) != path:
        raise RuntimeError(f"unexpected path: {path}")
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), "rb") as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_uid != 1000090:
            raise RuntimeError(f"unexpected file type or owner: {path}")
        raw = stream.read(2 * 1024**2 + 1)
    if len(raw) > 2 * 1024**2:
        raise RuntimeError(f"read bound exceeded: {path}")
    print("CL645_FILE " + json.dumps({
        "name": name, "path": str(path), "sha256": hashlib.sha256(raw).hexdigest(),
        "bytes": len(raw), "base64": base64.b64encode(raw).decode("ascii"),
    }), flush=True)
CL645
