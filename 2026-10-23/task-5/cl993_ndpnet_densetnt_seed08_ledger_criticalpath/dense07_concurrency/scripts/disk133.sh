nvidia-smi --query-gpu=uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
# Read-only: available bytes of the 133 project volume and the 06 database size, 7 samples 20 s apart (2 min),
# to measure how fast other users are filling the volume. Writes nothing; sends no signal; leaves no process.
python3 -B - <<'PY'
import datetime, json, os, time
from pathlib import Path
W = Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
db = W / 'ledger_densetnt_20261006/predictions.sqlite'
for i in range(7):
    v = os.statvfs(str(W))
    print(json.dumps(dict(time=datetime.datetime.now().astimezone().isoformat(), available_bytes=v.f_bavail * v.f_frsize,
                          sqlite06_bytes=db.stat().st_size, loadavg=Path('/proc/loadavg').read_text().strip())), flush=True)
    if i < 6:
        time.sleep(20)
PY
