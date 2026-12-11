#!/usr/bin/env bash
# One bounded read-only project-environment probe; the namespace uses memory only.
nvidia-smi --query-gpu=index,uuid,pci.bus_id,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
gpu_rc=$?
set -euo pipefail
printf 'GPU_SAMPLE_RC=%s\n' "$gpu_rc"
[[ $gpu_rc == 0 ]]
host=$(hostname -s)
account=$(id -un)
uid=$(id -u)
printf 'SAMPLE_UTC=%s HOST=%s ACCOUNT=%s UID=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$host" "$account" "$uid"
[[ $host == newslab-server-241 && $account == thsxw && $uid == 1000090 ]]
project_env=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
python="$project_env/bin/python3.10"
printf 'PROJECT_ENV=%s PYTHON=%s\n' "$project_env" "$python"
[[ $(realpath -e -- "$project_env") == "$project_env" ]]
[[ $(realpath -e -- "$python") == "$python" && -x $python ]]
[[ $(command -v bwrap) == /usr/bin/bwrap ]]

# Inspect only the exact system links implicated by the previous BLAS failure.
for link in /usr/lib/x86_64-linux-gnu/libblas.so.3 /etc/alternatives/libblas.so.3-x86_64-linux-gnu; do
    if [[ -L $link ]]; then
        printf 'SYSTEM_BLAS_LINK %s -> %s\n' "$link" "$(readlink -- "$link")"
    elif [[ -e $link ]]; then
        printf 'SYSTEM_BLAS_ENTRY %s exists\n' "$link"
    else
        printf 'SYSTEM_BLAS_ENTRY %s absent\n' "$link"
    fi
done

read -r -d '' code <<'PY' || true
import hashlib
import importlib
import importlib.metadata
import importlib.util
import json
import os
from pathlib import Path
import sys

phase, env, expected_python = sys.argv[1:4]
env, expected_python = Path(env), Path(expected_python)
required = ("numpy", "h5py", "torch", "omegaconf")
system_libs = tuple(Path(p) for p in ("/usr/lib", "/usr/lib64", "/lib", "/lib64"))

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def readonly(path):
    return bool(os.statvfs(path).f_flag & os.ST_RDONLY)

actual_python = Path(sys.executable).resolve(strict=True)
info = {"phase": phase, "python": str(actual_python), "prefix": sys.prefix, "uid": os.getuid(),
        "pid": os.getpid(), "isolation_flag": sys.flags.isolated, "dont_write_bytecode": sys.dont_write_bytecode,
        "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"), "packages": {}}
ok = (actual_python == expected_python and Path(sys.prefix) == env and sys.flags.isolated == 1
      and sys.dont_write_bytecode and info["cuda_visible_devices"] == "")
if ok:
    info["python_sha256"] = digest(actual_python)
if phase == "inside":
    expected_outer = dict(zip(("pid", "mnt", "net", "ipc"), sys.argv[4:]))
    actual = {kind: os.readlink("/proc/self/ns/" + kind) for kind in expected_outer}
    read_mounts = [line.split()[4] for line in Path("/proc/self/mountinfo").read_text().splitlines()]
    scoped_mounts = sorted(p for p in read_mounts if p == "/mnt" or p.startswith("/mnt/"))
    device_nodes = sorted(p.name for p in Path("/dev").iterdir() if p.name.startswith(("nvidia", "dri", "kfd")))
    info["namespace"] = {"host_namespaces": expected_outer, "private_namespaces": actual,
                         "project_mounts": scoped_mounts, "gpu_device_nodes": device_nodes,
                         "private": len(expected_outer) == 4 and all(actual[k] != v for k, v in expected_outer.items()),
                         "pid_view": Path("/proc/1/status").is_file(),
                         "readonly_project_env": readonly(env), "readonly_interpreter": readonly(actual_python),
                         "readonly_test_projection": readonly("/tmp/cl770_environment_readonly_test"),
                         "account_home_absent": not Path("/home/thsxw").exists()}
    n = info["namespace"]
    ok &= (n["private"] and n["pid_view"] and n["readonly_project_env"] and n["readonly_interpreter"]
           and n["readonly_test_projection"] and n["account_home_absent"]
           and n["project_mounts"] == [str(env)] and not device_nodes)

if ok:
    for name in required:
        package = {"status": "failed"}
        path_violation = False
        try:
            spec = importlib.util.find_spec(name)
            if spec is None or not spec.origin:
                raise ModuleNotFoundError(name)
            nominal = Path(spec.origin)
            if not nominal.is_relative_to(env):
                path_violation = True
                raise ValueError("package outside the admitted environment: " + str(nominal))
            origin = nominal.resolve(strict=True)
            if not origin.is_relative_to(env):
                path_violation = True
                raise ValueError("resolved package outside the admitted environment: " + str(origin))
            dist = importlib.metadata.distribution(name)
            dist_root = Path(dist.locate_file("")).resolve(strict=True)
            if not dist_root.is_relative_to(env):
                path_violation = True
                raise ValueError("distribution metadata outside the admitted environment: " + str(dist_root))
            package.update(origin=str(origin), sha256=digest(origin), distribution_version=dist.version,
                           distribution_root=str(dist_root))
            imported = importlib.import_module(name)
            loaded = Path(imported.__file__).resolve(strict=True)
            package.update(loaded=str(loaded), version=str(getattr(imported, "__version__", dist.version)))
            if loaded != origin:
                path_violation = True
                raise ValueError("loaded package differs from inspected origin: " + str(loaded))
            if phase == "inside":
                package["readonly"] = readonly(loaded)
                if not package["readonly"]:
                    raise ValueError("loaded package is not on a read-only projection")
            package["status"] = "pass"
        except Exception as exc:
            package["error"] = type(exc).__name__ + ": " + str(exc)
        info["packages"][name] = package
        if path_violation:
            break

maps = set()
for line in Path("/proc/self/maps").read_text().splitlines():
    fields = line.split(maxsplit=5)
    if len(fields) == 6 and fields[5].startswith("/") and ".so" in Path(fields[5]).name:
        maps.add(fields[5])
project, system, escaped, nonreadonly = [], [], [], []
for raw in sorted(maps):
    path = Path(raw)
    if path.is_relative_to(env):
        group = project
    elif any(path.is_relative_to(prefix) for prefix in system_libs):
        group = system
    else:
        escaped.append(raw)
        continue
    resolved = path.resolve()
    canonical_ok = resolved.is_relative_to(env) if group is project else any(
        resolved.is_relative_to(prefix) for prefix in system_libs)
    group.append(raw)
    if not canonical_ok:
        escaped.append(raw + " -> " + str(resolved))
    elif phase == "inside" and (not resolved.exists() or not readonly(resolved)):
        nonreadonly.append(raw)
info["mapped_libraries"] = {"project_so_count": len(project), "system_loaded": system,
                            "outside_admitted_paths": escaped, "not_readonly_inside": nonreadonly}
info["passes"] = bool(ok and tuple(info["packages"]) == required
                      and all(v["status"] == "pass" for v in info["packages"].values())
                      and not escaped and not nonreadonly)
print("ENVIRONMENT " + json.dumps(info, sort_keys=True), flush=True)
sys.exit(0 if info["passes"] else 22)
PY

outside=0
timeout 25s env -i PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
    "$python" -I -B -X utf8 -c "$code" outside "$project_env" "$python" || outside=$?
printf 'OUTSIDE_ENVIRONMENT_RC=%s\n' "$outside"
[[ $outside == 0 ]] || exit 24

scope=(--clearenv --setenv PATH /usr/bin:/bin --setenv CUDA_VISIBLE_DEVICES ''
       --setenv OPENBLAS_NUM_THREADS 1 --setenv OMP_NUM_THREADS 1 --setenv MKL_NUM_THREADS 1
       --unshare-pid --unshare-net --unshare-ipc --die-with-parent --new-session
       --ro-bind /usr /usr --proc /proc --dev /dev --tmpfs /tmp
       --ro-bind "$project_env" "$project_env"
       --ro-bind /usr/bin /tmp/cl770_environment_readonly_test --chdir /tmp)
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
timeout 35s /usr/bin/bwrap "${scope[@]}" "$python" -I -B -X utf8 -c "$code" \
    inside "$project_env" "$python" "${outer_namespaces[@]}" || inside=$?
printf 'INSIDE_ENVIRONMENT_RC=%s\n' "$inside"
[[ $inside == 0 ]] || exit 25
printf 'CL770_PROJECT_ENVIRONMENT_PROBE_COMPLETE\n'
