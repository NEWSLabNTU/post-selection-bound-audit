#!/bin/bash
set -eu
set -o pipefail
export LC_ALL=C
gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1)
printf '%s\n' "$gpu"
test "$gpu" = '1, 00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
exec /usr/bin/timeout 25s python3 -I -B -S - <<'CL417_EXACT_RECEIPT_PY'
import hashlib
import json
import os
from pathlib import Path
import stat

root = Path("/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r2")
boot_path = Path("/proc/sys/kernel/random/boot_id")
boot = boot_path.read_text().strip()
assert root.resolve(strict=True) == root and root.stat().st_uid == 1000090
assert boot == "f109deb2-a488-4e80-afaa-480cf6c65d59"
paths = (
    "records/controller_ready.json", "control/site_lock.json", "control/approval.json",
    "records/launch_handoff.json", "records/attempt_started.json",
    "records/controller.stdout", "records/controller_terminal.json", "records/transport_lost.json",
    "control/launch_hold.json", "records/sequence.stdout", "records/sequence.stderr",
    "records/sequence_result.json", "records/host_entry.json", "records/exit_births.json",
    "control/watcher/watch.log", "control/watcher/state.json", "control/watcher/release/mx",
    "mx_shadow/code/job/job.pid",
)
for name in paths:
    path = root / name
    try:
        st = path.lstat()
    except FileNotFoundError:
        print(json.dumps({"file": name, "state": "ABSENT"}), flush=True)
        continue
    assert path.resolve(strict=True) == path and st.st_uid == 1000090 and stat.S_ISREG(st.st_mode)
    with path.open("rb") as handle:
        raw = handle.read(65537)
    assert len(raw) <= 65536
    digest = hashlib.sha256(raw).hexdigest()
    expected = {
        "records/controller_ready.json": "78244d80b4c1197b474741d37ac3b00d07cc0e7d1270d6f0a602177a8eb2ffd4",
        "control/approval.json": "c3784856fa54ae6c4e000f768e46667ad695fc737edf6e51f75ea310a3b9cb23",
        "control/site_lock.json": "a53bc9932c226e51f82b62445a97d1a5f826f7f4b91d74699a0cf75b78ecf64f",
    }.get(name)
    assert expected is None or expected == digest
    print(json.dumps({"file": name, "bytes": len(raw), "sha256": digest,
                      "text": raw.decode(errors="replace" )}, sort_keys=True), flush=True)

for role, pid, ticks in (("witness", 2467976, 591198438),
                         ("controller", 2469336, 591198477), ("private_pid1", 2469606, 591198485)):
    try:
        actual = int(Path(f"/proc/{pid}/stat").read_text().rsplit(") ", 1)[1].split()[19])
    except FileNotFoundError:
        actual = None
    print(json.dumps({"role": role, "pid": pid, "expected_ticks": ticks, "observed_ticks": actual,
                      "state": "ABSENT" if actual is None else "BOUND" if actual == ticks else "DIFFERENT_BIRTH"}),
          flush=True)
assert boot_path.read_text().strip() == boot
CL417_EXACT_RECEIPT_PY
