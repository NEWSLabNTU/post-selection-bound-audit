nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec /usr/bin/timeout 60s python3 -I -B -S - <<'CL770_A0'
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess

formal = Path("/home/thsxw/cl131/formal_s20261007")
source = Path("/mnt/evo/thsxw/unitraj_av2_v1")
dev = source / "data/dev_cl133"
inputs = dev / "code/task_CL75_h5_serial_v4/inputs"
arm = Path("/home/thsxw/cl417_exposure")
new_root = arm / "cl770_eval_20261129_01"
gpu_uuid = "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"


def emit(kind, **values):
    print(kind + " " + json.dumps(values, sort_keys=True), flush=True)


def sha(path, cap=128 * 1024**2):
    if not path.is_file() or path.stat().st_size > cap:
        raise ValueError(f"missing or oversized bound input: {path}")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1048576), b""):
            digest.update(block)
    return digest.hexdigest()


def pin(path, wanted, size=None):
    got = sha(path)
    info = path.stat()
    emit("PIN", path=str(path), resolved=str(path.resolve(strict=True)), sha256=got, expected_sha256=wanted,
         bytes=info.st_size, expected_bytes=size, mode=oct(stat.S_IMODE(info.st_mode)))
    if got != wanted or (size is not None and info.st_size != size):
        raise ValueError(f"bound bytes differ: {path}")


emit("SNAPSHOT", at=datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"),
     candidate_root=str(new_root), candidate_absent=not os.path.lexists(new_root),
     candidate_parent_canonical=arm.resolve(strict=True) == arm)
space = os.statvfs(arm)
apps = subprocess.check_output(["nvidia-smi", "--query-compute-apps=gpu_uuid,pid",
                               "--format=csv,noheader,nounits"], text=True)
owners = {"own": 0, "other": 0, "unknown": 0}
for line in apps.splitlines():
    uuid, pid = [x.strip() for x in line.split(",", 1)]
    if uuid != gpu_uuid:
        continue
    try:
        uid = (Path("/proc") / str(int(pid))).stat().st_uid
    except OSError:
        owners["unknown"] += 1
    else:
        owners["own" if uid == os.getuid() else "other"] += 1
emit("GPU1_AND_STORAGE", compute_processes=owners, available_bytes=space.f_bavail * space.f_frsize)

pin(formal / "ckpt/epoch=100-b32f9d9371c094e85.ckpt",
    "e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645", 18228455)
pin(formal / "cache_v2/HEADER.json", "b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002")
pin(formal / "cache_v2/WINDOWS.jsonl", "0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57")
pin(formal / "ledger/HEADER.json", "26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e")
pin(formal / "ledger/LEDGER.jsonl", "c872e38861939093cd8cd47ce296bf305d6b0d84220ed40b95647da21486ca2d")
package = formal / "code/cl131"
aggregate = hashlib.sha256()
for path in sorted(package.iterdir()):
    if path.suffix == ".py":
        aggregate.update(path.name.encode() + b"\0" + bytes.fromhex(sha(path)))
observed = aggregate.hexdigest()
expected = "914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26"
emit("PACKAGE", path=str(package), sha256=observed, expected_sha256=expected)
if observed != expected:
    raise ValueError("CL131 deployed bundle differs")
pin(inputs / "dev_targets_ego.csv.gz", "b8437ddb1b3bac204eeed86d3a992d6efeeb65127414cdf5af593395439c8b28")
pin(inputs / "dev_scene_manifest.json", "31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75")
pin(formal / "sevena/development_v2_full_recordings.csv", "8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df")
pin(Path("/home/thsxw/cl131/cl149_gate/development_v2_matched_recordings.csv"),
    "fcbe0c2d94d85558d448c0eee92b1fbfba409a09bef02d74159d5a2fbc313c3d")
pin(formal / "code/base_dataset_provenance_cl133.py", "651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7")
pin(formal / "inplace_equiv/THROUGHPUT_7bT_WINDOWS.csv", "01b3d9c8525d4d667b5741185813981adb621948e25530ffd44b2fe09976b238")
cache = json.loads((formal / "cache_v2/HEADER.json").read_bytes())
h5 = dev / "h5_b1/0.h5"
h5_stat = h5.stat()
emit("DEV_CONTAINER_METADATA", path=str(h5), bytes=h5_stat.st_size, expected_bytes=23043800111,
     mtime=int(h5_stat.st_mtime), expected_mtime=1794389719, registered_sha256=cache["h5_sha256"],
     contents_read=False)
if (h5_stat.st_size, int(h5_stat.st_mtime)) != (23043800111, 1794389719):
    raise ValueError("dev container metadata differs")
emit("RESULT", status="READBACK_COMPLETE")
CL770_A0
