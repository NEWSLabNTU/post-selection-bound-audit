#!/bin/bash
set -euo pipefail
export LC_ALL=C
gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1)
printf '%s\n' "$gpu"
test "$gpu" = '1, 00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void
exec /usr/bin/timeout 20s python3 -I -B -S - <<'CL417_R2_EXIT_PY'
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import time

root = Path("/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r2")
boot_path = Path("/proc/sys/kernel/random/boot_id")
boot = "f109deb2-a488-4e80-afaa-480cf6c65d59"
ready_sha = "78244d80b4c1197b474741d37ac3b00d07cc0e7d1270d6f0a602177a8eb2ffd4"
assert root.resolve(strict=True) == root and root.stat().st_uid == 1000090
assert boot_path.read_text().strip() == boot


def inspect(relative, max_bytes=65536):
    path = root / relative
    try:
        arr = path.lstat()
    except FileNotFoundError:
        return {"path": relative, "status": "ABSENT"}
    assert (stat.S_ISREG(arr.st_mode) and arr.st_uid == 1000090 and arr.st_nlink == 1
            and path.resolve(strict=True) == path and arr.st_size <= max_bytes)
    raw = path.read_bytes()
    return {"path": relative, "status": "PRESENT", "sha256": hashlib.sha256(raw).hexdigest(),
            "text": raw.decode("utf-8")}


ready = inspect("records/controller_ready.json")
assert ready["sha256"] == ready_sha
binding = json.loads(ready["text"])
assert binding["boot_id"] == boot and os.readlink("/proc/self/ns/pid") == binding["host_pid_view"]
assert os.environ.get("SSH_CONNECTION")


def inspect_birth(pid, ticks):
    try:
        entry = Path(f"/proc/{pid}/stat").read_text()
    except FileNotFoundError:
        return "ABSENT"
    now = int(entry.rsplit(") ", 1)[1].split()[19])
    return "REUSED" if now != ticks else "SAME_BIRTH"


births = {"transport_witness": (2467976, 591198438), "controller": (2469336, 591198477),
          "private_pid1": (2469606, 591198485)}
first = {role: inspect_birth(*values) for role, values in births.items()}
time.sleep(1)
second = {role: inspect_birth(*values) for role, values in births.items()}
nvml = subprocess.run(["/usr/bin/nvidia-smi", "--query-compute-apps=pid,gpu_uuid", "--format=csv,noheader,nounits"],
                      capture_output=True, text=True, timeout=5, check=False)
processes = [[part.strip() for part in row.split(",")] for row in nvml.stdout.splitlines()]
target = "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"
clear = (nvml.returncode == 0 and not nvml.stderr
         and all(len(row) == 2 and row[0].isascii() and row[0].isdecimal() for row in processes)
         and not ({pid for pid, _ in births.values()} & {int(row[0]) for row in processes if len(row) == 2 and row[1] == target}))
terminal = inspect("records/controller_terminal.json")
marker = inspect("records/attempt_started.json")
exit_births = inspect("records/exit_births.json")
if exit_births["status"] == "PRESENT":
    first_transport = json.loads(exit_births["text"])["first_transport"]
    assert first_transport and first_transport != os.environ["SSH_CONNECTION"]
evidence = {"boot": boot, "ready_sha256": ready_sha, "owned_births": births, "first": first, "second": second,
            "terminal": terminal, "hold": inspect("control/launch_hold.json"), "attempt": marker,
            "exit_births": exit_births,
            "nvml": {"rc": nvml.returncode, "stdout": nvml.stdout, "stderr": nvml.stderr, "clear": clear}}
assert boot_path.read_text().strip() == boot
end = json.loads(terminal["text"]) if terminal["status"] == "PRESENT" else {}
verified = (all(val in ("ABSENT", "REUSED") for row in (first, second) for val in row.values())
            and end.get("attempt_id") == root.name and end.get("scope_wrapper_rc") == 0
            and marker["status"] == "ABSENT" and clear)
print(json.dumps({"event": "R2_INDEPENDENT_EXIT_AFTER_SCOPED_STOP", "verified": verified, "value": evidence}, sort_keys=True), flush=True)
raise SystemExit(0 if verified else 2)
CL417_R2_EXIT_PY
