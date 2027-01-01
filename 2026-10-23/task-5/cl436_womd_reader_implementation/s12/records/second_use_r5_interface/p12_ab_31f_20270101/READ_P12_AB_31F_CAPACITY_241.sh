nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'P12_CAPACITY'
import json, os, socket
from datetime import datetime, timedelta, timezone
from pathlib import Path
spec = json.loads('{"disk_budget":8500000000,"ram_budget":25769803776,"run_root":"/home/thsxw/cl436_womd_reader/formal_dev35_evo20/p12_ab_31f_run_20270101","site":"/home/thsxw/cl436_womd_reader/formal_dev35_evo20/p12_ab_31f_20270101"}')
run = Path(spec["run_root"])
stage = Path(spec["site"])
if socket.gethostname() != "newslab-server-241" or (stage / "audit/reader.exit").read_text(encoding="ascii").strip() != "4":
    raise SystemExit(4)
if any(os.path.lexists(run / "run" / f"ACCESS_{seed}.jsonl") for seed in (20261006, 20261007, 20261008)):
    raise SystemExit(4)

def free(path):
    item = os.statvfs(path)
    return item.f_bavail * item.f_frsize

evo = Path("/mnt/evo")
evo_bytes = free(evo) if evo.is_dir() else None
run_bytes = free(run)
reserve = 70000000000 if evo_bytes is not None and evo.stat().st_dev == run.stat().st_dev else 1000000000
ram = next(int(line.split()[1]) * 1024 for line in Path("/proc/meminfo").read_text(encoding="ascii").splitlines()
           if line.startswith("MemAvailable:"))
print(json.dumps({
    "at_taipei": datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"),
    "run_free_bytes": run_bytes, "run_min_bytes": spec["disk_budget"] + reserve,
    "run_ok": run_bytes - spec["disk_budget"] >= reserve,
    "evo_free_bytes": evo_bytes, "evo_min_bytes": 70000000000,
    "evo_ok": evo_bytes is None or evo_bytes >= 70000000000,
    "mem_available_bytes": ram, "mem_min_bytes": spec["ram_budget"], "mem_ok": ram >= spec["ram_budget"],
}, sort_keys=True))
P12_CAPACITY
