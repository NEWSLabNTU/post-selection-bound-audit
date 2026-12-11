set -euo pipefail
date -Ins
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader,nounits
export PYTHONDONTWRITEBYTECODE=1
python3 -I -S -B - <<'PY'
import json, os
from pathlib import Path

root = Path("/home/thsxw/cl870_mtr_5090_short")
for mode in ("compute", "supply"):
    path = root / mode / "result.json"
    print("CL870_RECOVERY_" + mode.upper(),
          json.dumps(json.loads(path.read_text()) if path.is_file() else {"status": "absent"}))
for proc in Path("/proc").iterdir():
    if not proc.name.isdigit():
        continue
    try:
        if proc.stat().st_uid == os.geteuid() and os.readlink(proc / "cwd") == str(root):
            print("CL870_RECOVERY_PID", proc.name, os.getpgid(int(proc.name)))
    except (OSError, ValueError):
        continue
print("CL870_RECOVERY_IPC", json.dumps(sorted(name for name in os.listdir("/dev/shm")
                                         if name.startswith(("sem.cl870-", "torch_1590237_", "torch_1587235_")))))
PY
