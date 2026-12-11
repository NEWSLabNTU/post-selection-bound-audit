"""Read one frozen output. Distinguish instantaneous GPU1 observation from later gates."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = ROOT.parents[2] / "cl131_post_seed2_tools/phase_b/ssh_log/2832_10.4.42.241/stdout.txt"


def out(name, value, boundary):
    print(json.dumps({"field": name, "observed": value, "criterion": boundary}, sort_keys=True))


lines = RAW.read_text(encoding="utf-8").splitlines()
idx, bdf, uuid, used, total, driver = [v.strip() for v in lines[0].split(",")]
out("sample time", lines[1], "instantaneous only")
out("bound card", [int(idx), bdf, uuid, driver], [1, "00000000:04:00.0", "confirm UUID again", "observe driver"])
out("GPU1 free MiB", int(total) - int(used), ">= 16384 MiB at respective gates")
app_rows = [line for line in lines if re.match(r"^\|\s+1\s+\S+\s+\S+\s+\d+\s+\S+", line)]
mps = [line for line in app_rows if (" M " in line or "nvidia-cuda-mps-server" in line)]
out("GPU1 native table MPS rows", len(mps), "0 at respective gates")
pids = [json.loads(line[8:]) for line in lines if line.startswith("GPU_PID ")]
out("GPU1 compute PID owner summary", {"total": len(pids), "own": sum(r["own"] is True for r in pids),
                                     "unknown": sum(r["own"] is None for r in pids)},
    "candidate watcher requires no own compute and later job rechecks")
anchor = next(i for i, r in enumerate(lines) if r.startswith("OUTPUT path=/home/thsxw/cl417_exposure "))
disk = int(lines[anchor+2].split()[1])
out("existing output parent free bytes", disk, 150000000000 + 4294967296)
out("planned shadow parent present", not any(line == "OUTPUT_MISSING /home/thsxw/cl417_exposure/ab_shadow" for line in lines),
    "actual output path and mount require later verification")
print("SHARED_SNAPSHOT_ONLY approvals=0 starts=0")
