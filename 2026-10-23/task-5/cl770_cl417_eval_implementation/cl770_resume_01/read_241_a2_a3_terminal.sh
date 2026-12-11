nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free,utilization.gpu --format=csv,noheader,nounits -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec python3 -I -B -S - <<'A_TERMINAL'
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path

root = Path("/home/thsxw/cl417_exposure/cl770_eval_20261129_01")
expected = {
    "mx": ("a93dde243a8a4fddbdc3ff9f5bb9387b", "f152b9e28de74018e1db3a1776eba1aa372a335eeaef5ef9d16b4cfe624ce24d", 413700),
    "my": ("7c6db4d36cb24edea677b09ab14d1b18", "c1a4580d1781a5002ea88ce34504c4a08a479b4c0ba6aecf78e0c61790bfd1e3", 411100),
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path, limit=8 * 1024**2):
    require(path.is_file() and path.resolve(strict=True) == path, f"bad path: {path}")
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    require(len(data) <= limit, f"unexpected byte bound: {path}")
    print("FILE " + json.dumps({"path": str(path), "sha256": hashlib.sha256(data).hexdigest(),
                                "bytes": len(data), "lines": len(data.splitlines())}), flush=True)
    return data


def sha(data):
    return hashlib.sha256(data).hexdigest()


print("TAIPEI_SAMPLE", datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"), flush=True)
require(root.resolve(strict=True) == root and root.stat().st_uid == os.getuid() and root.stat().st_mode & 0o077 == 0,
        "root ownership/mode")
require(sha(read(root / "worker.sh")) == "f84de27fe92acbe431226f50053a5eacbd8868890ebddbaf2d6699edb4620d23",
        "worker differs from launch receipt")
require(sha(read(root / "verify_stage.py")) == "6a6ee5cd9cfb3011cf5c03ab6add2055f47c0d714fbfecb139de4aeaeaac118a",
        "validator differs from launch receipt")
pid = int(read(root / "worker.pid"))
events = read(root / "events.log").decode().splitlines()
require(any(f"PID {pid} " in line for line in events), "worker identity missing")
proc = Path("/proc") / str(pid)
try:
    if proc.stat().st_uid == os.getuid():
        cmdline = (proc / "cmdline").read_bytes().split(b"\x00")
        require(str(root / "worker.sh").encode() not in cmdline, "worker still has writers")
except FileNotFoundError:
    pass
require(events[-1].startswith("EXIT 0 "), "successful worker exit missing")
for arm, (native, checkpoint, step) in expected.items():
    path = root / arm
    for stage in ("ledger", "checks"):
        require(any(line.startswith(f"{arm} {stage} PASS ") for line in events), f"{arm} {stage} pass event missing")
        read(path / f"{stage}.pass")
    ledger_log = read(path / "ledger.log").decode().splitlines()
    checks_log = read(path / "checks.log").decode().splitlines()
    require(any(line.startswith("A2_PASS ") for line in ledger_log), f"{arm} A2 receipt")
    require(any(line.startswith("A3_PASS ") for line in checks_log), f"{arm} A3 receipt")
    header = json.loads(read(path / "ledger/HEADER.json"))
    model = header["model"]
    require((model["run_id"], model["checkpoint_sha256"], model["epoch_completed"], model["global_step"]) ==
            (native, checkpoint, 100, step), f"{arm} ledger trained instance")
    require((header["batch_size"], header["store"], header["split"], model["matmul_precision"],
             model["device"], model["deterministic"]) == (128, "full", "dev", "highest", "cuda:0", True),
            f"{arm} scientific contract")
    rows = [json.loads(line) for line in read(path / "ledger/LEDGER.jsonl").splitlines()]
    require(len(rows) == len({row["window_id"] for row in rows}) == 2915, f"{arm} window coverage")
    actions = sum(row["n_actions"] for row in rows)
    require(actions == 1688922, f"{arm} action total")
    t124 = json.loads(read(path / "T124.json"))
    inv = json.loads(read(path / "invariants.json"))
    supp = json.loads(read(path / "T3_supp_summary.json"))
    read(path / "T3_supp_per_input.csv")
    readout = {"arm": arm, "native_run_id": native, "checkpoint_sha256": checkpoint, "windows": len(rows),
               "actions": actions, "T124": t124, "T5_pass": inv["summary"]["T5_pass"],
               "T3_bitwise_count": len(inv["summary"]["T3_bitwise"]),
               "T3_changed_count": len(inv["summary"]["T3_changed"]),
               "T3_supp_controls": {name: g["control_R0_vs_R0prime_bitwise"] for name, g in supp["groups"].items()}}
    print("ACCEPTED " + json.dumps(readout, sort_keys=True), flush=True)
print("A2_A3_TERMINAL_PASS", pid, events[-1], flush=True)
A_TERMINAL
