"""Package the signed r4 inputs and the CL799 P1 selector for 243."""

import base64
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[2]
R4 = T5 / "cl770_cl417_eval_implementation/cl770_resume_01/read_243_training_count_r4.sh"
COUNT = T5 / "cl131_post_seed2_tools/phase_b/ssh_log/3242_10.4.42.243/stdout.txt"
R4_SHA = "497be0df5a29cb9c803705342715f4c33819706a600168bd4ec6d979ff5ad006"
COUNT_SHA = "3a93b5c0d7a9ab26a292fced09df77de0b9d08f417d02f673ef74a21b3d6f466"
RECORDS = ROOT / "records"
STAGE = ROOT / "selection_package"
SSH = T5 / "cl131_post_seed2_tools/phase_b/ssh_log"
TAIPEI = timezone(timedelta(hours=8))


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def bound(path, expected):
    data = path.read_bytes()
    require(sha(data) == expected and path.resolve(strict=True) == path, f"binding differs: {path.name}")
    return data


def json_bytes(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2).encode() + b"\n"


def write_new(path, raw):
    with path.open("xb") as f:
        f.write(raw)


def prepare():
    source_raw = bound(R4, R4_SHA)
    envelope, source = source_raw.decode("utf-8").split("<<'TRAIN_COUNT'\n", 1)
    require(source.endswith("\nTRAIN_COUNT\n"), "r4 shell terminator changed")
    source, _ = source.rsplit("\nTRAIN_COUNT\n", 1)
    encoded = re.search(r' - "([A-Za-z0-9+/=]+)"\s*$', envelope)
    require(encoded is not None, "missing r4 frozen input argument")
    plan = json.loads(base64.b64decode(encoded.group(1), validate=True))
    require(set(plan) == {"manifest_pins", "previous", "removed"}, "unexpected r4 selection structure")
    data = {"r4_source.py": source.encode("utf-8") + b"\n",
            "r4_selection.json": json_bytes({"manifest_pins": plan["manifest_pins"], "removed": plan["removed"]}),
            "3242_stdout.txt": bound(COUNT, COUNT_SHA), "train_selection.py": (ROOT / "train_selection.py").read_bytes()}
    STAGE.mkdir()
    for name in ("r4_source.py", "train_selection.py"):
        compile(data[name], name, "exec")
    for name, payload in data.items():
        write_new(STAGE / name, payload)
        print(f"INPUT {name} sha256={sha(payload)} bytes={len(payload)}", flush=True)
    inputs = {name: sha(payload) for name, payload in data.items()}
    write_new(STAGE / "input_pins.json", json_bytes(inputs))
    freeze = {'source_sha256': R4_SHA, 'reference_sha256': COUNT_SHA, 'inputs': inputs,
              'acceptance_plan_sha256': sha((ROOT / 'ACCEPTANCE_CL799_SELECTION.md').read_bytes()),
              'frozen_taipei': datetime.now(TAIPEI).isoformat(timespec='milliseconds')}
    write_new(RECORDS / "03_selection_source_pins.json", json_bytes(freeze))


def receipt(path, request_sha, stdout_sha):
    meta = json.loads((path / "meta.json").read_bytes())
    require(meta["rc"] == 0 and meta["stdout_sha256"] == stdout_sha and meta["request_sha256"] == request_sha,
            f"remote prerequisite receipt differs: {path.name}")
    return bound(path / "stdout.txt", stdout_sha).decode("utf-8").splitlines()


def launch():
    result = json.loads((RECORDS / "selection_selftest.meta.json").read_bytes())
    tests = (RECORDS / "selection_selftest.stdout.txt").read_bytes()
    freeze = json.loads((RECORDS / "03_selection_source_pins.json").read_bytes())
    require(result["rc"] == 0 and tests.count(b"SELECTION_SELFTEST_PASS") == 1 and
            freeze['acceptance_plan_sha256'] == sha((ROOT / 'ACCEPTANCE_CL799_SELECTION.md').read_bytes()),
            "pre-run selection evidence incomplete")
    receipt(SSH / "3412_10.4.42.241", "4bcc4cccdf26d6a36a6aebb04923cfdfad242fd99bb7e71baea6ec3166369c3e",
            "3c0d7e3b06bba018d0ba37f17efbfda8f58f4ee75ad2bca18510b5e3adcfcb1e")
    site = receipt(SSH / "3413_10.4.42.243", "0076229ed5c63f0ef2117eb7cf627ec330bc029dc62829941dedf201557da14f",
                   "424c6505c53eac7e8d6457133e0c0c1f67aedb896012eaf882efb05d37ce4e4e")
    require(site[-1] == 'SITE243_READONLY_COMPLETE', '243 site receipt did not complete')
    volume, = [json.loads(line.split(' ', 1)[1]) for line in site if line.startswith('VOLUME ')]
    require(volume['target'] == '/mnt/disk1/thsxw/cl417_exposure/cl799_train_20261130_01' and
            volume['exists'] is False and volume['writable'], '243 reservation baseline not available')
    files = {name: bound(STAGE / name, digest) for name, digest in freeze["inputs"].items()}
    pins = (STAGE / "input_pins.json").read_bytes()
    require(json.loads(pins) == freeze["inputs"], "deployment pin JSON differs")
    files["input_pins.json"] = pins
    prefix = """nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -euo pipefail
[[ "$(hostname -s)" == newslab-server243 && "$(id -u)" == 1000090 ]]
parent=/mnt/disk1/thsxw/cl417_exposure
root=$parent/cl799_train_20261130_01
py=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
[[ "$(realpath -e "$parent")" == "$parent" && ! -e "$root" && ! -L "$root" && -x "$py" ]]
umask 077
mkdir -- "$root"
[[ "$(realpath -e "$root")" == "$root" && -O "$root" ]]
mkdir -- "$root/runtime"
"""
    stages = [prefix]
    for i, (name, raw) in enumerate(files.items()):
        marker = f"CL799_INPUT_{i}"
        stages.append(f'base64 -d > "$root/{name}" <<\'{marker}\'\n{base64.encodebytes(raw).decode()}{marker}\n')
        stages.append(f'printf \'%s  %s\\n\' \'{sha(raw)}\' "$root/{name}" | sha256sum --check\n')
    stages.append("""cat > "$root/selection_worker.sh" <<'CL799_WORKER'
set -euo pipefail
root=$1
py=$2
export CUDA_VISIBLE_DEVICES= PYTHONUNBUFFERED=1 OMP_NUM_THREADS=1
export TMPDIR="$root/runtime" XDG_CACHE_HOME="$root/runtime" MPLCONFIGDIR="$root/runtime"
flock -n 9
trap 'rc=$?; printf "EXIT %s %s\\n" "$rc" "$(TZ=Asia/Taipei date -Iseconds)"' EXIT
printf 'START %s pid=%s boot=%s\\n' "$(TZ=Asia/Taipei date -Iseconds)" "$$" "$(cat /proc/sys/kernel/random/boot_id)"
printf '%s\\n' "$$" > "$root/worker.pid"
nice -n 19 "$py" -I -B "$root/train_selection.py" "$root"
CL799_WORKER
/usr/bin/bash -n "$root/selection_worker.sh"
sha256sum "$root/selection_worker.sh"
nohup setsid /usr/bin/bash "$root/selection_worker.sh" "$root" "$py" </dev/null \\
  >"$root/selection.stdout.txt" 2>"$root/selection.stderr.txt" 9>"$root/.selection.lock" &
sleep 2
[[ -s "$root/worker.pid" ]]
pid=$(cat "$root/worker.pid")
[[ "$pid" =~ ^[0-9]+$ && -d "/proc/$pid" ]]
printf 'CL799_SELECTION_LIVE root=%s pid=%s sampled=%s\\n' "$root" "$pid" "$(TZ=Asia/Taipei date -Iseconds)"
head -n 4 -- "$root/selection.stdout.txt"
""")
    request = "".join(stages).encode("utf-8")
    req = ROOT / "launch_243_selection.sh"
    write_new(req, request)
    write_new(RECORDS / "04_selection_request_pins.json", json_bytes({"path": req.name, "sha256": sha(request),
              "frozen_taipei": datetime.now(TAIPEI).isoformat(timespec="milliseconds"), "plan_sha256": freeze["acceptance_plan_sha256"],
              "site_receipt": 3413, "a0_receipt": 3412}))
    print(f"REQUEST {req.name} sha256={sha(request)} bytes={len(request)}", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "prepare":
        prepare()
    elif sys.argv[1] == "launch":
        launch()
    else:
        raise ValueError("expected prepare or launch")
