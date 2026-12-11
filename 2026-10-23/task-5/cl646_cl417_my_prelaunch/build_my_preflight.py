import difflib
import hashlib
from pathlib import Path

here = Path(__file__).resolve().parent
workspace = here.parent
bundle = workspace / "cl613_cl417_cl612_gate/codex_repair_20261124/package_final/scripts/00000000_04_00.0"
launches = {
    "cl417-my-smokeb2-s20261007-v3": "c07287dd57cc7952c50716740756b99166fca4629402ad5f2b411b7a93cfa8cd",
    "cl417-my-smokeb3-s20261007-v3": "69ad253ba634db15e9ce7004e9dac25c18fd12ccc9fce48fcadcd0ed880a18f1",
    "cl417-my-s20261007-v3": "630a7c316aae025928dcc55212fe55ff54b7a229a90a2f1033d9eddb3104ff9f",
}
original = workspace / "cl131_post_seed2_tools/phase_b/ssh_log/2929_10.4.42.241/request.txt"
candidate = here / "CL417_241_FORMAL_MY_RELEASE_CANDIDATE.sh"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def write_new(name, raw):
    with (here / name).open("xb") as out:
        out.write(raw)
    print(name, sha(raw))


assert sha(original.read_bytes()) == "0180634b04536310036a6564d478d13b95488585ef97fcf7f4980b597794b522"
before = original.read_text(encoding="utf-8").splitlines(keepends=True)
after = candidate.read_text(encoding="utf-8").splitlines(keepends=True)
source = "".join(after)
compile(source.split("<<'CL417_FORMAL_WATCHER_PY'\n", 1)[1].rsplit("\nCL417_FORMAL_WATCHER_PY", 1)[0],
        candidate.name, "exec")
assert 'target = directory / "my"' in source and 'row.get("gate") == "mx_r3"' in source
assert 'for run_id in my_ids:' in source and 'digest = pins[start]' in source
write_new("MY_RELEASE_CANDIDATE_vs_2929.diff", "".join(difflib.unified_diff(
    before, after, fromfile="2929/request.txt", tofile=candidate.name)).encode())
print(candidate.name, sha(candidate.read_bytes()))

parts = ['''nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
''']
for run_id, digest in launches.items():
    raw = (bundle / run_id / "start_241.sh").read_bytes()
    assert sha(raw) == digest
    cut = '\necho "=== 7 deploy (first write)"'
    full = raw.decode().replace("\r\n", "\n")
    assert full.count(cut) == 1
    prefix = full.split(cut)[0]
    assert 'echo "=== 6 the arm frozen H manifest"' in prefix
    assert not any(word in prefix for word in ("mkdir ", " > ", "base64 -d"))
    parts.extend((f"printf '%s\\n' 'CHECK {run_id}'\n(\nset +e\n", prefix, "\n)\n"))

extra = '''import hashlib
import json
import os
from pathlib import Path
import subprocess

base = Path("/home/thsxw/cl417_exposure")
watch = base / "ctl/watch5"
run = base / "mx_r3/runtime/cl417-mx-s20261007-v3/runs/a93dde243a8a4fddbdc3ff9f5bb9387b"

def sha(path):
    assert path.resolve(strict=True) == path and path.is_file(), path
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1048576), b""):
            digest.update(block)
    return digest.hexdigest()

targets = {p: os.path.lexists(base / p) for p in
           ("my_r3/code", "my_r3/runtime", "smoke/my_r3_b2", "smoke/my_r3_b3")}
state = json.loads((watch / "state.json").read_bytes())["my"]
release_present = os.path.lexists(watch / "release/my")
gpu = subprocess.check_output(["nvidia-smi", "--query-gpu=index,pci.bus_id,uuid,memory.free",
                              "--format=csv,noheader,nounits", "-i", "1"], text=True).strip().split(", ")
assert gpu[:3] == ["1", "00000000:04:00.0", "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"]
apps = subprocess.check_output(["nvidia-smi", "--query-compute-apps=pid,gpu_uuid",
                               "--format=csv,noheader,nounits"], text=True).splitlines()
owners = {"own": 0, "other": 0, "unknown": 0}
for line in apps:
    pid, device = line.split(", ")
    if device != gpu[2]:
        continue
    try:
        uid = (Path("/proc") / str(int(pid))).stat().st_uid
    except OSError:
        owners["unknown"] += 1
    else:
        owners["own" if uid == os.getuid() else "other"] += 1
result = {"targets_present": targets, "disk_available_bytes": os.statvfs("/home/thsxw").f_bavail *
          os.statvfs("/home/thsxw").f_frsize, "my_phase": state.get("phase"),
          "release_expected": state.get("release_expected"), "release_present": release_present,
          "gpu1_free_mib": int(gpu[3]), "gpu1_compute_processes": owners,
          "manifest_sha256": sha(base / "my_r3/inputs/frozen/frozen_h_manifest.jsonl"),
          "mx_initial_sha256": {name: sha(run / name) for name in
          ("initial_model_state.pt", "initial_state_record.json", "initial_state_first_forward.json")}}
print("MY_PREFLIGHT " + json.dumps(result, sort_keys=True), flush=True)
assert not any(targets.values()) and not release_present
assert state.get("phase") == "waiting_release" and state.get("release_expected")
'''
compile(extra, "MY_PREFLIGHT", "exec")
parts.extend(("exec /usr/bin/timeout 45s python3 -I -B -S - <<'MY_PREFLIGHT_PY'\n", extra, "MY_PREFLIGHT_PY\n"))
write_new("CL417_241_MY_PREFLIGHT_READONLY.sh", "".join(parts).encode())
