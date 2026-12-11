#!/usr/bin/env bash
# Stage 1 read-only observations. The namespace probe uses in-memory mounts only.
nvidia-smi --query-gpu=index,uuid,pci.bus_id,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
gpu_rc=$?
set -euo pipefail
printf 'GPU_SAMPLE_RC=%s\n' "$gpu_rc"
if [[ $gpu_rc != 0 ]]; then
    exit 20
fi
sample=$(date -u +%Y-%m-%dT%H:%M:%SZ)
host=$(hostname -s)
account=$(id -un)
uid=$(id -u)
printf 'SAMPLE_UTC=%s HOST=%s ACCOUNT=%s UID=%s\n' "$sample" "$host" "$account" "$uid"
[[ $host == newslab-server-241 && $account == thsxw && $uid == 1000090 ]]
[[ $(realpath -e -- /tmp) == /tmp ]]
df -B1 --output=target,avail /tmp
read -r free < <(df -B1 --output=avail /tmp | tail -n 1)
printf 'SCRATCH_BYTES observed=%s minimum=%s\n' "$free" 536870912
[[ $free -ge 536870912 ]]
base=/tmp/cl770_production_recovery_acceptance_01
for root in "$base/cl765gen01-healthy" "$base/cl765gen01-fault"; do
    if [[ -e $root || -L $root ]]; then
        printf 'ROOT observed=occupied wanted=absent %s\n' "$root"
        exit 21
    fi
    printf 'ROOT observed=absent wanted=absent %s\n' "$root"
done
if [[ -e $base || -L $base ]]; then
    printf 'PARENT_REALPATH=%s PARENT_STAT=%s\n' "$(realpath -e -- "$base")" "$(stat -c '%F:%u:%a' -- "$base")"
    [[ $(realpath -e -- "$base") == "$base" && $(stat -c '%F:%u:%a' -- "$base") == "directory:$uid:700" ]]
else
    printf 'PARENT=absent\n'
fi
candidate=/usr/bin/python3.10
env_root=/usr/bin
printf 'INTERPRETER_CANDIDATE=%s ENV_ROOT=%s\n' "$candidate" "$env_root"
[[ -x $candidate && $(realpath -e -- "$candidate") == "$candidate" ]]
printf 'BWRAP_PATH=%s\n' "$(command -v bwrap || true)"
for alias in bin lib lib64; do
    if [[ -L /$alias ]]; then
        printf 'SYSTEM_ALIAS /%s=%s\n' "$alias" "$(readlink -- "/$alias")"
    fi
done

read -r -d '' environment_code <<'PY' || true
import hashlib
import importlib
import importlib.metadata
import importlib.util
import json
import os
from pathlib import Path
import sys

phase = sys.argv[1]
required = ("numpy", "h5py", "torch", "omegaconf")
info = {"phase": phase, "python": str(Path(sys.executable).resolve()),
        "python_sha256": hashlib.sha256(Path(sys.executable).read_bytes()).hexdigest(),
        "python_version": sys.version, "uid": os.getuid(), "pid": os.getpid(), "isolated": sys.flags.isolated,
        "dont_write_bytecode": sys.dont_write_bytecode, "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
        "packages": {}}
def readonly(path):
    return bool(os.statvfs(path).f_flag & os.ST_RDONLY)
good = info["isolated"] == 1 and info["dont_write_bytecode"] and info["cuda_visible_devices"] == ""
if phase == "inside":
    expected_outer = dict(zip(("pid", "mnt", "net", "ipc"), sys.argv[2:]))
    actual = {kind: os.readlink("/proc/self/ns/" + kind) for kind in expected_outer}
    view = {"outer": expected_outer, "inside": actual,
            "pid_private_view": Path("/proc/1/status").is_file(),
            "private_mount_network_ipc_and_pid": all(actual[k] != expected_outer[k] for k in actual),
            "readonly_interpreter": readonly(sys.executable),
            "readonly_named_projection": readonly("/tmp/cl770_stage1_projection"),
            "no_cuda_nodes": not any(p.name.startswith("nvidia") for p in Path("/dev").iterdir()),
            "no_account_home_mount": not Path("/home/thsxw").exists()}
    info["namespace"] = view
    good &= all(v for k, v in view.items() if k not in {"outer", "inside"})
for name in required:
    row = {"available": False}
    try:
        spec = importlib.util.find_spec(name)
        if spec is not None and spec.origin:
            origin = Path(spec.origin).resolve(strict=True)
            if not origin.is_relative_to("/usr"):
                raise ValueError("package origin outside the candidate system projection")
            row.update(available=True, origin=str(origin), sha256=hashlib.sha256(origin.read_bytes()).hexdigest(),
                       distribution_version=importlib.metadata.version(name))
            mod = importlib.import_module(name)
            row["loaded"] = str(Path(mod.__file__).resolve(strict=True))
            row["version"] = str(getattr(mod, "__version__", row["distribution_version"]))
            row["load_matches"] = row["loaded"] == row["origin"]
            if phase == "inside":
                row["readonly"] = readonly(origin)
    except Exception as e:
        row["error"] = type(e).__name__ + ": " + str(e)
    info["packages"][name] = row
    good &= bool(row["available"] and row.get("load_matches") and "error" not in row
                 and (phase != "inside" or row.get("readonly")))
info["passes"] = bool(good)
print("ENVIRONMENT " + json.dumps(info, sort_keys=True), flush=True)
sys.exit(0 if good else 22)
PY

export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
outside=0
timeout 25s "$candidate" -I -B -X utf8 -c "$environment_code" outside || outside=$?
printf 'OUTSIDE_ENVIRONMENT_RC=%s\n' "$outside"

bwrap_path=$(command -v bwrap || true)
if [[ $bwrap_path != /usr/bin/bwrap ]]; then
    printf 'ISOLATION observed=missing_approved_bwrap wanted=/usr/bin/bwrap\n'
    exit 23
fi
scope=(--clearenv --setenv PATH /usr/bin:/bin --setenv CUDA_VISIBLE_DEVICES ''
       --setenv OPENBLAS_NUM_THREADS 1 --setenv OMP_NUM_THREADS 1 --setenv MKL_NUM_THREADS 1
       --unshare-pid --unshare-net --unshare-ipc --die-with-parent --new-session
       --ro-bind /usr /usr --proc /proc --dev /dev --tmpfs /tmp
       --ro-bind /usr/bin /tmp/cl770_stage1_projection --chdir /tmp)
for alias in bin lib lib64; do
    if [[ -L /$alias && $(readlink -- "/$alias") == "usr/$alias" ]]; then
        scope+=(--symlink "usr/$alias" "/$alias")
    fi
done
outer_namespaces=()
for ns in pid mnt net ipc; do
    outer_namespaces+=("$(readlink "/proc/$$/ns/$ns")")
done
inside=0
timeout 30s "$bwrap_path" "${scope[@]}" \
    "$candidate" -I -B -X utf8 -c "$environment_code" inside "${outer_namespaces[@]}" || inside=$?
printf 'INSIDE_ENVIRONMENT_RC=%s\n' "$inside"
if [[ $outside != 0 || $inside != 0 ]]; then
    exit 24
fi
printf 'CL770_STAGE1_READONLY_PREFLIGHT_PASS ENV_ROOT=%s PYTHON=%s\n' "$env_root" "$candidate"
