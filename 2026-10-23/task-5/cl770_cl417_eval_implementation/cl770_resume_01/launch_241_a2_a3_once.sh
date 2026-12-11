gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free,utilization.gpu --format=csv,noheader,nounits -i 1 </dev/null) || exit "$?"
set -euo pipefail
printf 'GPU1 %s\n' "$gpu"
IFS=', ' read -r index bus uuid free util <<< "$gpu"
[[ "$index" == 1 && "$bus" == 00000000:04:00.0 && "$uuid" == GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581 ]]
[[ "$free" =~ ^[0-9]+$ && "$free" -ge 8192 ]]
[[ "$(hostname -s)" == newslab-server-241 && "$(id -u)" == 1000090 ]]
base=/home/thsxw/cl417_exposure
root=$base/cl770_eval_20261129_01
c=/home/thsxw/cl131/formal_s20261007
u=/mnt/evo/thsxw/unitraj_av2_v1
py=$u/env/miniforge3/envs/unitraj_cu128/bin/python
[[ "$(realpath -e "$base")" == "$base" && ! -e "$root" && ! -L "$root" ]]
avail=$(df -B1 --output=avail "$base" | tail -1 | tr -d ' ')
[[ "$avail" =~ ^[0-9]+$ && "$avail" -ge 250000000000 ]]
printf 'A0_CL237_BASELINE_SHA256 433b1018291beaf862e60cc26438c049b78ddb786ced40f917f929e221b59040\n'
printf 'SOURCE_P4_READBACK #3132; A4_READBACK #3133; ROOT_AVAILABLE_BYTES %s\n' "$avail"
test -x "$py"
python3 -I -B -S - "$c" "$base" "$u" <<'PINS'
from pathlib import Path
import hashlib
import json
import sys

c, b, u = map(Path, sys.argv[1:])


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def pin(path, digest, size=None):
    require(path.resolve(strict=True) == path and path.is_file(), f"noncanonical input: {path}")
    stat = path.stat()
    require(size is None or stat.st_size == size, f"input size differs: {path}")
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    require(actual == digest, f"input SHA differs: {path}")
    print("A0_PIN", stat.st_size, oct(stat.st_mode & 0o777), actual, path, flush=True)


pin(c / "cache_v2/HEADER.json", "b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002")
pin(c / "cache_v2/WINDOWS.jsonl", "0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57")
pin(c / "ledger/HEADER.json", "26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e")
pin(c / "ledger/LEDGER.jsonl", "c872e38861939093cd8cd47ce296bf305d6b0d84220ed40b95647da21486ca2d")
pin(c / "ckpt/epoch=100-b32f9d9371c094e85.ckpt", "e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645", 18228455)
pin(c.parent / "formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt",
    "2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381", 18228519)
original = b.parent / "unitraj_formal/runtime"
pin(original / "task_CL125_formal_s20261007/formal-s20261007-v1/RUN_LINEAGE.jsonl",
    "cc2e129ec9ad6c64a9bdf68257daf576dcb1df8ae13bb9895830c4e1de8ebc0d", 66934)
pin(original / "task_CL129_formal_s20261008/formal-s20261008-v1/RUN_LINEAGE.jsonl",
    "d63b374ceb764e56be5a14b15376e039fd85a33a460c10870fda35d4dbe47a0c", 66934)
pin(c / "code/bound_seed2.json", "f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6", 1663)
pin(c / "code/THROUGHPUT_7bT_WINDOWS.txt", "cc7d9d5d92180c753437182d5f1b7a50d487d17f9de88b421e8d4b2b694217de", 4800)
pin(c / "inplace_equiv/THROUGHPUT_7bT_WINDOWS.csv", "01b3d9c8525d4d667b5741185813981adb621948e25530ffd44b2fe09976b238")
pin(c / "code/cl135_steps.py", "cbba03e2d04d1de7e47c5aefbc9be33464fe66026282764088a8016c63c5b1c3")
pin(c.parent / "cl143_t3/cl143_t3.py", "ed438257bdbadf01a1c926c0e1e4b6041cffa6b7026c3129db0205782025bb85")
package = c / "code/cl131"
bundle = hashlib.sha256()
for source in sorted(package.glob("*.py")):
    require(source.resolve(strict=True) == source, f"noncanonical tool: {source}")
    bundle.update(source.name.encode() + b"\x00" + hashlib.sha256(source.read_bytes()).digest())
require(bundle.hexdigest() == "914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26",
        "CL131 tools digest differs")
print("CL131_TOOLS", bundle.hexdigest(), flush=True)
ur = u / "isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"
for name, digest in json.loads((c / "code/bound_seed2.json").read_bytes()).items():
    relative = Path(name)
    require(not relative.is_absolute() and ".." not in relative.parts, "invalid binding path")
    pin(ur / relative, digest)
container = u / "data/dev_cl133/h5_b1/0.h5"
meta = container.stat()
require((meta.st_size, int(meta.st_mtime)) == (23043800111, 1794389719), "dev container stat differs from #3132")
print("DEV_H5_SAME_REGISTERED_STAT_NO_CONTENT_READ", meta.st_size, int(meta.st_mtime), flush=True)
for arm, prefix, identity, native, digest, steps in (
    ("mx", "mx_r3", "cl417-mx-s20261007-v3", "a93dde243a8a4fddbdc3ff9f5bb9387b",
     "f152b9e28de74018e1db3a1776eba1aa372a335eeaef5ef9d16b4cfe624ce24d", 413700),
    ("my", "my_r3", "cl417-my-s20261007-v3", "7c6db4d36cb24edea677b09ab14d1b18",
     "c1a4580d1781a5002ea88ce34504c4a08a479b4c0ba6aecf78e0c61790bfd1e3", 411100),
):
    runtime = b / prefix / "runtime" / identity
    lineage = runtime / "RUN_LINEAGE.jsonl"
    require(lineage.resolve(strict=True) == lineage, f"{arm}: lineage path alias")
    last = json.loads(lineage.read_bytes().splitlines()[-1])
    checkpoint = runtime / "checkpoints" / f"epoch=100-b{native[:16]}.ckpt"
    require((last["kind"], last["run_id"], last["epoch"], last["global_step"], last["checkpoint_path"],
             last["checkpoint_sha256"], last["publication"]["sha_readback"]) ==
            ("checkpoint_complete", native, 100, steps, str(checkpoint), digest, True), f"{arm}: final lineage differs")
    pin(checkpoint, digest, last["publication"]["logical_bytes"])
    print("A2_IDENTITY", arm, native, hashlib.sha256(lineage.read_bytes()).hexdigest(), flush=True)
PINS

umask 077
mkdir -- "$root"
[[ "$(realpath -e "$root")" == "$root" && -O "$root" ]]
mkdir -- "$root/mx" "$root/my" "$root/runtime"
cat > "$root/verify_stage.py" <<'VERIFY'
import hashlib
import json
import math
from pathlib import Path
import sys


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def load(path):
    return json.loads(path.read_bytes())


def model_ok(model, wanted):
    return (model["checkpoint_sha256"] == wanted and model["device"] == "cuda:0"
            and model["epoch_completed"] == 100 and model["matmul_precision"] == "highest"
            and model["deterministic"] is True)


def ledger_binding(header, prior, wanted):
    require(all(header[key] == prior[key] for key in ("version", "tools_sha256", "cache_header_sha256", "split", "store")),
            "A2 ledger binding mismatch")
    require(header["batch_size"] == prior["batch_size"] == 128 and model_ok(header["model"], wanted),
            "A2 batch or model mismatch")


def ledger(path, formal, wanted):
    here = path / "ledger"
    header = load(here / "HEADER.json")
    prior = load(formal / "ledger/HEADER.json")
    ledger_binding(header, prior, wanted)
    rows = [json.loads(line) for line in (here / "LEDGER.jsonl").read_bytes().splitlines()]
    by_window = {row["window_id"]: row for row in rows}
    cache = [json.loads(line) for line in (formal / "cache_v2/WINDOWS.jsonl").read_bytes().splitlines()]
    cached = {row["window_id"]: row for row in cache if row["status"] == "cached"}
    require(len(rows) == len(by_window) == 2915 and by_window.keys() == cached.keys(), "ledger coverage")
    require(sum(row["n_actions"] for row in rows) == 1688922, "ledger action count")
    for window, row in by_window.items():
        rel = Path(row["file"])
        require(rel.parent == Path("w") and rel.suffix == ".npz", "ledger shard path")
        shard = here / rel
        require(shard.resolve(strict=True) == shard and
                row["cache_npz_sha256"] == cached[window]["npz_sha256"] and
                hashlib.sha256(shard.read_bytes()).hexdigest() == row["sha256"], "ledger shard mismatch")
    print("A2_PASS windows=2915 actions=1688922", flush=True)


def comparison(row, limit, check_prob=False):
    xy = row["max_xy_m"]
    return (math.isfinite(xy) and 0 <= xy <= limit and row["top1_same"] is True and
            (not check_prob or math.isfinite(row["max_prob"]) and 0 <= row["max_prob"] <= 1e-6))


def checks(path, formal, wanted):
    check = load(path / "T124.json")
    require(check["windows"] == 100 and check["T1_t1_fields_all_true"] is True and check["actions"] > 0,
            "T1/T2/T4 structural control")
    rep = load(path / "invariants.json")
    windows = set((formal / "code/THROUGHPUT_7bT_WINDOWS.txt").read_text().splitlines())
    require(len(windows) == len(rep["windows"]) == 100 and set(rep["windows"]) == windows and model_ok(rep["model"], wanted),
            "A3 window or model binding")
    require(all(set(rep[key]) == windows for key in ("T5", "T3", "permutation", "batch_flip")), "A3 report coverage")
    require(all(comparison(row, 1e-5, check_prob=True) for row in rep["T5"].values()), "T5 tolerance")
    for row in rep["permutation"].values():
        if row["applicable"]:
            require(len(row["results"]) == 4 and all(comparison(pair, 1e-3) for pair in row["results"]),
                    "permutation tolerance")
    for row in rep["batch_flip"].values():
        require(all(comparison(row[name], 1e-3) for name in ("first", "last", "middle_reversed")), "batch flip tolerance")
    supplement = load(path / "T3_supp_summary.json")
    require(model_ok(supplement["model"], wanted) and set(supplement["groups"]) == {"A", "B"}, "T3 supplemental binding")
    require(all(group["control_R0_vs_R0prime_bitwise"] is True for group in supplement["groups"].values()),
            "T3 supplemental repeat differs: unattributable")
    print("A3_PASS windows=100; T3 perturbation measures retained in bound report", flush=True)


stage, directory, formal_dir, digest = sys.argv[1:]
(ledger if stage == "ledger" else checks)(Path(directory), Path(formal_dir), digest)
VERIFY

cat > "$root/worker.sh" <<'WORKER'
set -euo pipefail
root=$1
shift
c=/home/thsxw/cl131/formal_s20261007
u=/mnt/evo/thsxw/unitraj_av2_v1
py=$u/env/miniforge3/envs/unitraj_cu128/bin/python
ur=$u/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
gpu_uuid=GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581
export CUDA_VISIBLE_DEVICES=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH="$c/code" PYTHONUNBUFFERED=1
export MPLCONFIGDIR="$root/runtime/mpl" TMPDIR="$root/runtime" XDG_CACHE_HOME="$root/runtime"
trap 'code=$?; printf "EXIT %s %s\n" "$code" "$(date -Iseconds)" >> "$root/events.log"' EXIT
flock -n 9
printf 'BEGIN %s PID %s CUDA_VISIBLE_DEVICES=%s CUBLAS_WORKSPACE_CONFIG=%s matmul=highest batch=128\n' \
  "$(date -Iseconds)" "$$" "$CUDA_VISIBLE_DEVICES" "$CUBLAS_WORKSPACE_CONFIG" >> "$root/events.log"
cd "$c/code"
for stage in ledger checks; do
  for arm in mx my; do
    if [[ $arm == mx ]]; then
      ck=/home/thsxw/cl417_exposure/mx_r3/runtime/cl417-mx-s20261007-v3/checkpoints/epoch=100-ba93dde243a8a4fdd.ckpt
      digest=f152b9e28de74018e1db3a1776eba1aa372a335eeaef5ef9d16b4cfe624ce24d
    else
      ck=/home/thsxw/cl417_exposure/my_r3/runtime/cl417-my-s20261007-v3/checkpoints/epoch=100-b7c6db4d36cb24ede.ckpt
      digest=c1a4580d1781a5002ea88ce34504c4a08a479b4c0ba6aecf78e0c61790bfd1e3
    fi
    d=$root/$arm
    [[ "$(realpath -e "$d")" == "$d" && -O "$d" ]]
    [[ ! -f "$d/$stage.pass" ]] || continue
    free=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i "$gpu_uuid")
    [[ "$free" =~ ^[0-9]+$ && "$free" -ge 8192 ]]
    printf '%s %s START %s free_MiB=%s\n' "$arm" "$stage" "$(date -Iseconds)" "$free" >> "$root/events.log"
    mod=(--unitraj-root "$ur" --bound-json "$c/code/bound_seed2.json" --checkpoint "$ck" --checkpoint-sha256 "$digest" --device cuda:0)
    if [[ $stage == ledger ]]; then
      /usr/bin/time -v "$py" -B -m cl131.ledger --cache "$c/cache_v2" --out "$d/ledger" "${mod[@]}" \
        --matmul-precision highest --batch-size 128 --store full >> "$d/ledger.log" 2>&1
    else
      "$py" -B cl135_steps.py check --cache "$c/cache_v2" --windows "$c/code/THROUGHPUT_7bT_WINDOWS.txt" \
        --out "$d/T124.json" >> "$d/checks.log" 2>&1
      "$py" -B -m cl131.invariants --cache "$c/cache_v2" --out "$d/invariants.json" "${mod[@]}" \
        --matmul-precision highest --windows "$c/code/THROUGHPUT_7bT_WINDOWS.txt" >> "$d/checks.log" 2>&1
      "$py" -B "$c/../cl143_t3/cl143_t3.py" --cache "$c/cache_v2" \
        --list-csv "$c/inplace_equiv/THROUGHPUT_7bT_WINDOWS.csv" --out-prefix "$d/T3_supp" "${mod[@]}" \
        >> "$d/checks.log" 2>&1
    fi
    python3 -I -B -S "$root/verify_stage.py" "$stage" "$d" "$c" "$digest" >> "$d/$stage.log" 2>&1
    printf '%s %s PASS %s\n' "$arm" "$stage" "$(date -Iseconds)" >> "$root/events.log"
    printf '%s\n' "$(date -Iseconds)" > "$d/$stage.pass"
  done
done
WORKER

/usr/bin/bash -n "$root/worker.sh"
sha256sum "$root/worker.sh" "$root/verify_stage.py"
nohup setsid /usr/bin/bash "$root/worker.sh" "$root" < /dev/null 9>"$root/.worker.lock" > "$root/supervisor.log" 2>&1 &
worker=$!
printf '%s\n' "$worker" > "$root/worker.pid"
sleep 2
printf 'CL770_ROOT %s PID %s AT %s\n' "$root" "$worker" "$(date -Iseconds)"
if [[ -f "$root/events.log" ]]; then tail -n 5 "$root/events.log"; fi
if [[ -s "$root/supervisor.log" ]]; then tail -n 6 "$root/supervisor.log"; fi
