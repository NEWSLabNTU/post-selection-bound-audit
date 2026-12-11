nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec /usr/bin/timeout 15s python3 -I -B -S - <<'MY_STATUS'
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path

root = Path("/home/thsxw/cl417_exposure/ctl/watch5")
assert Path("/proc/sys/kernel/random/boot_id").read_text().strip() == "f109deb2-a488-4e80-afaa-480cf6c65d59"
assert hashlib.sha256((root / "release/my").read_bytes()).hexdigest() == "998b622d0ae8442a01824705865928c835305c9c1ad3224a5a6777b334276279"
state = json.loads((root / "state.json").read_bytes())["my"]
with (root / "watch.log").open("rb") as file:
    raw = file.read(2 * 1024**2 + 1)
assert len(raw) <= 2 * 1024**2
rows = [json.loads(line) for line in raw.splitlines()[:-1 if not raw.endswith(b"\n") else None]]
released = [i for i, row in enumerate(rows) if row.get("event") == "released" and row.get("arm") == "my"]
assert len(released) <= 1
events = rows[released[0]:] if released else []
alert = root / "ALERT_my_held"
print("MY_WATCH5 " + json.dumps({"time": datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"),
      "state": state, "events": events, "alert": alert.read_text() if alert.is_file() else None}, sort_keys=True))
MY_STATUS
