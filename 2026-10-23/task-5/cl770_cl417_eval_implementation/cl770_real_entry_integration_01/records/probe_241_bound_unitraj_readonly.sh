#!/bin/bash
set -euo pipefail
export LC_ALL=C
printf 'sample_utc=%s\n' "$(date -u +%FT%TZ)"
printf 'host=%s\n' "$(hostname -s)"
printf 'account=%s\n' "$(id -un)"
printf 'uid=%s\n' "$(id -u)"
test "$(id -un)" = thsxw
printf 'kernel=%s\n' "$(uname -srmo)"
printf 'tmp_realpath=%s\n' "$(realpath -e /tmp)"
stat -Lc 'tmp_type=%F tmp_mode=%a tmp_owner=%u' /tmp
test "$(realpath -e /tmp)" = /tmp
root=/tmp/cl770_cl417_real_entry_integration_01
if test -e "$root" || test -L "$root"; then
    test ! -L "$root" && test -d "$root"
    test "$(realpath -e "$root")" = "$root"
    stat -Lc 'root_type=%F root_mode=%a root_owner=%u' "$root"
else
    printf 'job_root=absent\n'
fi
df -Pk /tmp
awk '/^(MemTotal|MemAvailable):/ {print}' /proc/meminfo
printf 'logical_cpus=%s\n' "$(getconf _NPROCESSORS_ONLN)"
printf 'python3_command=%s\n' "$(command -v python3)"
printf 'python_command=%s\n' "$(command -v python || true)"
printf 'conda_prefix=%s\n' "${CONDA_PREFIX:-}"
printf 'virtual_env=%s\n' "${VIRTUAL_ENV:-}"
test -x '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python' -I -B -X utf8 - <<'PY'
import hashlib
import importlib
import importlib.metadata
import importlib.util
import json
from pathlib import Path
import sys

def info(name):
    spec = importlib.util.find_spec(name)
    if spec is None or spec.origin is None:
        return {"available": False}
    source = Path(spec.origin).resolve()
    value = {"available": True, "origin": str(source), "sha256": hashlib.sha256(source.read_bytes()).hexdigest()}
    try:
        value["distribution_version"] = importlib.metadata.version(name)
    except importlib.metadata.PackageNotFoundError:
        value["distribution_version"] = None
    if name in ("numpy", "h5py"):
        try:
            module = importlib.import_module(name)
        except Exception as exc:
            value["cpu_import_error"] = type(exc).__name__ + ": " + str(exc)
        else:
            value.update(imported=str(Path(module.__file__).resolve()), version=module.__version__)
            if name == "h5py":
                value.update(hdf5=module.version.hdf5_version, external_count_api=hasattr(
                    module.h5p.PropDCID, "get_external_count"))
    return value

exe = Path(sys.executable).resolve()
print("INTERPRETER " + json.dumps(
    {"invoked": sys.executable, "resolved": str(exe), "sha256": hashlib.sha256(exe.read_bytes()).hexdigest(),
     "version": sys.version, "prefix": sys.prefix, "base_prefix": sys.base_prefix,
     "isolated": sys.flags.isolated, "packages": {name: info(name) for name in ("numpy", "h5py", "torch")}},
    sort_keys=True))
PY
if command -v nvidia-smi >/dev/null; then
    timeout 15s nvidia-smi --query-gpu=index,pci.bus_id,uuid,name,memory.total,memory.free,utilization.gpu --format=csv,noheader,nounits
else
    printf 'nvidia_query=unavailable\n'
fi
printf 'CL770_ENV_PROBE_DONE\n'
