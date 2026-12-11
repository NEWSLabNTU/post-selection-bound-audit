set -euo pipefail
date -Ins
export PYTHONDONTWRITEBYTECODE=1
python3 -I -S -B - <<'PY'
import json, os
from pathlib import Path

root = Path("/home/thsxw/cl870_mtr_5090_short")
for mode in ("compute", "supply"):
    file = root / mode / "result.json"
    if file.is_file():
        row = json.loads(file.read_text())
        print(mode, row["status"], len(row["rows"]))
    else:
        print(mode, "started" if file.parent.is_dir() else "pending")
for entry in Path("/proc").iterdir():
    if not entry.name.isdigit():
        continue
    try:
        if entry.stat().st_uid != os.geteuid() or (entry / "cwd").resolve(True) != root:
            continue
        cmd = (entry / "cmdline").read_bytes().split(b"\0")
        for name in (b"supervisor.py", b"run_241.py", b"operator_fixture.py"):
            if name in cmd:
                print("task_pid", entry.name, name.decode())
    except (OSError, RuntimeError):
        continue
PY
