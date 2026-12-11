nvidia-smi --query-gpu=pci.bus_id,uuid --format=csv,noheader -i 1 </dev/null || exit "$?"
set -eu
gpu="$(nvidia-smi --query-gpu=pci.bus_id,uuid --format=csv,noheader -i 1 </dev/null)"
test "$gpu" = '00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
test "$(id -un)" = thsxw
exec python3 -I -B -S - <<'CL417_S1_DIRECT'
from datetime import datetime, timezone, timedelta
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import stat

ROOT = Path("/home/thsxw/cl417_exposure/s1_v3v2_live_20261125_3022")
MANIFEST_SHA = "6cac2e139420adceb11e2365ec86b88c7acacc106d6137f601131a85ec549d89"
STREAMS = {"stdout.txt": ("comparator", "stdout"), "stderr.txt": ("comparator", "stderr"),
           "judge_stdout.txt": ("judge", "stdout"), "judge_stderr.txt": ("judge", "stderr")}


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path, optional=False, limit=2 * 1024**2):
    try:
        descriptor = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    except FileNotFoundError:
        if optional:
            return None
        raise
    with os.fdopen(descriptor, "rb") as stream:
        check(stat.S_ISREG(os.fstat(stream.fileno()).st_mode), f"nonregular file: {path}")
        data = stream.read(limit + 1)
        check(len(data) <= limit, f"read bound exceeded: {path}")
    return data


def optional_json(path):
    data = read(path, optional=True)
    return json.loads(data) if data is not None else None


def process(pid):
    try:
        proc = Path("/proc") / str(pid)
        fields = (proc / "stat").read_text().rsplit(")", 1)[1].split()
        if fields[0] in {"Z", "X"}:
            return None
        return {"pid": pid, "birth_ticks": int(fields[19]), "sid": int(fields[3]),
                "uid": proc.stat().st_uid,
                "argv": (proc / "cmdline").read_bytes().decode().rstrip("\0").split("\0")}
    except (FileNotFoundError, ProcessLookupError):
        return None


def held_lock(root, state):
    if not state:
        return None
    with (root / "owner.lock").open("rb") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_SH | fcntl.LOCK_NB)
        except BlockingIOError:
            return True
        fcntl.flock(lock, fcntl.LOCK_UN)
        return False


def read_receipt(root, location, owner, config):
    path = Path(location)
    check(path.parent == root / "records" and re.fullmatch(r"after_\d{3}", path.name)
          and path.resolve() == path, f"unexpected receipt path: {path}")
    raw_receipt = read(path / "receipt.json")
    receipt = json.loads(raw_receipt)
    check(receipt["owner"] == owner and receipt["manifest_sha256"] == MANIFEST_SHA
          and receipt["run_ids"] == {k: v["id"] for k, v in config["runs"].items()},
          f"unbound receipt: {path}")
    hashes = {"receipt.json": sha(raw_receipt)}
    evidence = {}
    for name, (stage, stream) in STREAMS.items():
        raw = read(path / name)
        hashes[name] = sha(raw)
        check(hashes[name] == receipt[stage][stream + "_sha256"], f"stream digest differs: {path / name}")
        if name == "stdout.txt":
            lines = raw.decode().splitlines()
            evidence["stdout_head_tail"] = [line for line in lines if
                                            line.startswith(("R_BEGIN ", "B_PAIR|", "R_END|"))]
        if name == "judge_stdout.txt":
            lines = raw.decode().splitlines()
            evidence["judge_summaries"] = [line for line in lines if line.startswith(("SUMMARY ", "JUDGE "))]
    output = {key: receipt[key] for key in ("previous_verified_epoch", "target_epochs",
              "trigger_publications", "run_ids", "comparator", "judge", "saved_at")}
    output["verdict"] = {key: val for key, val in receipt["verdict"].items() if key != "checkpoint_sha256"}
    return {"path": location, "sha256": hashes, "receipt": output, **evidence}


def inspect(root):
    check(root.resolve() == root and root.is_dir(), "unexpected path for control directory")
    manifest = read(root / "MANIFEST.json")
    check(sha(manifest) == MANIFEST_SHA, "manifest differs")
    config = json.loads(manifest)
    check(config["root"] == str(root), "root differs from manifest")
    observed = {"host": socket.gethostname(), "uid": os.getuid(),
                "boot_id": Path("/proc/sys/kernel/random/boot_id").read_text().strip()}
    check(observed == config["host_identity"], "host or boot differs")
    pins = {name: sha(read(root / name)) for name in config["files"]}
    check(pins == config["files"], "installed pins differ")
    state = optional_json(root / "state.json")
    act = optional_json(root / "ACTIVATION.json")
    spawn = optional_json(root / "SPAWN.json")
    owner = state["owner"] if state else None
    from_state = {k: v for k, v in owner.items() if k != "boot_id"} if owner else None
    tagged = from_state or (spawn["process"] if spawn else None)
    live = process(tagged["pid"]) if tagged else None
    matches = bool(owner and act and spawn and live == from_state == spawn["process"]
                   and live["pid"] == live["sid"] and live["uid"] == observed["uid"]
                   and owner["boot_id"] == observed["boot_id"] and live["argv"] == act["argv"]
                   and act["manifest_sha256"] == spawn["manifest_sha256"] == state["manifest_sha256"] == MANIFEST_SHA)
    receipts = {}
    if state:
        for key in ("first_receipt", "last_receipt"):
            if state.get(key) not in (None, *receipts):
                receipts[state[key]] = read_receipt(root, state[key], owner, config)
    log = read(root / "observer.log", optional=True)
    return {"root": str(root), "site": observed, "pins": pins, "manifest_sha256": MANIFEST_SHA,
            "observed_at": datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"),
            "activation": act, "spawn": spawn, "state": state, "owner_readback": live,
            "owner_matches": matches, "lock_held": held_lock(root, state), "receipts": receipts,
            "observer_log_tail": log.decode(errors="replace").splitlines()[-10:] if log is not None else None}


if __name__ == "__main__":
    print("S1_DIRECT " + json.dumps(inspect(ROOT), sort_keys=True), flush=True)
CL417_S1_DIRECT
