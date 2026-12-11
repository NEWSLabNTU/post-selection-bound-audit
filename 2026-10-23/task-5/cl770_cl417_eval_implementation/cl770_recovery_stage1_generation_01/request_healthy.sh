#!/usr/bin/env bash
nvidia-smi --query-gpu=index,uuid,pci.bus_id,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits || exit 20
set -euo pipefail
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -I -B -X utf8 - healthy <<'CL770_STAGE1_PYTHON'
EXPECTED_ENV = {'interpreter': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10', 'sha256': '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'}, 'packages': {'h5py': {'source': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/__init__.py', 'sha256': 'd4a46803087247cef67ee34a4d98d797be2f55b1f9230bc5f8a1fa358f8d1b87'}, 'version': '3.16.0'}, 'numpy': {'source': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/numpy/__init__.py', 'sha256': '6ae17b070c0f70a8e3cad89a510a256942e5a1f37ea5feb120cec167ed2a6236'}, 'version': '2.2.6'}, 'omegaconf': {'source': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/omegaconf/__init__.py', 'sha256': '9729f08831c414120732aac13771d18742897afcc86a9e8cc942c53643269417'}, 'version': '2.3.1'}, 'torch': {'source': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/torch/__init__.py', 'sha256': '0387d8b811b289287479c8bfdf4e1dac3a71b246f938d82da1331cf2dc8bf001'}, 'version': '2.11.0+cu128'}}}
EXPECTED_MANIFEST = 'b24948eafcf92ed1d4d99aa899e83b5b878f9b6a6cdc2bbb634d65a7fe73da41'
EXPECTED_LAUNCHER = 'c56e2e052d62bc1761638b22631d48b2491b97dc2d814889d747ae8e8ed0c3bb'
"""Short foreground helpers for landing, witnessing and reading the Stage 1 payload."""
import base64
import datetime
import hashlib
import importlib.metadata
import importlib.util
import io
import json
import os
from pathlib import Path, PurePosixPath
import socket
import stat
import subprocess
import sys
import time
import zipfile

BASE = Path("/tmp/cl770_production_recovery_acceptance_01")
ROOTS = {role: BASE / ("cl765gen01-" + role) for role in ("healthy", "fault")}
ENV_ROOT = Path("/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128")
PYTHON = ENV_ROOT / "bin/python3.10"
MANIFEST = "TARGET_PACKAGE_ENV_FIX_01.sha256"
LAUNCHER = "run_generated_target.sh"
AUDITS = ("staging/GENERATION.json", "staging/ENVIRONMENT.json", "staging/comparison_recipe.json",
          "staging/audits/generated_b3_raw.json", "staging/audits/generated_b3_inputs.json",
          "staging/audits/M_X_label_free.json", "staging/audits/M_Y_label_free.json",
          "stage1_generation_started.json", "stage1_launcher_identity.json", "stage1_generation_closed.json")


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sha(path):
    with path.open("rb") as stream:
        return digest(stream.read())


def load(path):
    return json.loads(path.read_bytes())


def write_once(path, result):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, sort_keys=True)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())


def event(kind, data):
    print(kind + " " + json.dumps(data, sort_keys=True), flush=True)


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def absent(path):
    return not os.path.lexists(path)


def exact_directory(path, private=True):
    check(path.is_absolute() and not path.is_symlink() and path.resolve(strict=True) == path and path.is_dir(),
          "directory identity differs: " + str(path))
    if private:
        info = path.stat()
        check(info.st_uid == os.getuid() and stat.S_IMODE(info.st_mode) == 0o700,
              "directory ownership or permissions differ: " + str(path))


def existing_file(path, under):
    check(path.is_relative_to(under) and path.resolve(strict=True) == path and path.is_file()
          and not path.is_symlink(), "file identity differs: " + str(path))
    return path


def verify_identity(check_import_origins=False):
    check(socket.gethostname().split(".")[0] == "newslab-server-241" and os.getuid() == 1000090,
          "site identity differs")
    if not check_import_origins:
        return
    check(os.environ.get("CUDA_VISIBLE_DEVICES") == "" and sys.flags.isolated and sys.dont_write_bytecode
          and Path(sys.executable) == PYTHON and Path(sys.prefix) == ENV_ROOT, "executing binding differs")
    exact_directory(ENV_ROOT, private=False)
    seen = {"interpreter": {"path": str(PYTHON), "sha256": sha(existing_file(PYTHON, ENV_ROOT))}, "packages": {}}
    for name in ("numpy", "h5py", "torch", "omegaconf"):
        where = Path(importlib.util.find_spec(name).origin)
        existing_file(where, ENV_ROOT)
        seen["packages"][name] = {"version": importlib.metadata.version(name),
                                    "source": {"path": str(where), "sha256": sha(where)}}
    event("IDENTITY", {"observed": seen, "expected": EXPECTED_ENV})
    check(seen == EXPECTED_ENV, "preflight interpreter or package identity drift")


def package_manifest(raw):
    check(digest(raw) == EXPECTED_MANIFEST, "new package manifest digest differs")
    files = {}
    for line in raw.decode("ascii").splitlines():
        wanted, name = line.split("  ")
        rel = PurePosixPath(name)
        check(not rel.is_absolute() and rel.as_posix() == name and ".." not in rel.parts and "\\" not in name
              and name not in files and len(wanted) == 64, "unsafe or duplicate manifest name")
        files[name] = wanted
    check(len(files) == 72 and files[LAUNCHER] == EXPECTED_LAUNCHER, "new payload identity differs")
    return files


def verify_package(root):
    package = root / "package"
    exact_directory(package)
    raw = existing_file(package / MANIFEST, package).read_bytes()
    manifest = package_manifest(raw)
    observed = {name: sha(existing_file(package / name, package)) for name in manifest}
    check(observed == manifest, "landed package bytes differ")
    return {"root": str(package), "manifest_sha256": digest(raw), "files": observed}


def process_identity(pid):
    proc = Path("/proc") / str(pid)
    try:
        row = (proc / "stat").read_text()
        fields = row.rsplit(")", 1)[1].split()
        return {"pid": pid, "start_ticks": int(fields[19]), "state": fields[0]}
    except (FileNotFoundError, ProcessLookupError, IndexError):
        return None


def live_identity(identity):
    actual = process_identity(identity["pid"]) if identity else None
    return bool(actual and actual["start_ticks"] == identity["start_ticks"] and actual["state"] != "Z")


def land():
    verify_identity(check_import_origins=True)
    free = os.statvfs("/tmp")
    free_bytes = free.f_bavail * free.f_frsize
    roots_absent = {str(p): absent(p) for p in ROOTS.values()}
    event("SITE_BEFORE", {"utc": utc(), "hostname": socket.gethostname(), "uid": os.getuid(), "scratch_free": free_bytes,
                          "scratch_minimum": 536870912, "roots_absent": roots_absent})
    check(free_bytes >= 536870912 and all(roots_absent.values()), "scratch admission differs")
    raw = base64.b64decode(ZIP_PAYLOAD, validate=True)
    check(digest(raw) == EXPECTED_ZIP, "received transport bytes differ")
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        raw_manifest = archive.read(MANIFEST)
        manifest = package_manifest(raw_manifest)
        names = archive.namelist()
        check(len(names) == 73 and set(names) == set(manifest) | {MANIFEST}, "received archive members differ")
        contents = {name: archive.read(name) for name in manifest}
        check(all(digest(contents[name]) == wanted for name, wanted in manifest.items()), "archive member differs")
    exact_directory(BASE.parent, private=False)
    if absent(BASE):
        BASE.mkdir(mode=0o700)
    exact_directory(BASE)
    check(all(absent(root) for root in ROOTS.values()), "case root occupied")
    for role, root in ROOTS.items():
        root.mkdir(mode=0o700)
        exact_directory(root)
        write_once(root / "stage1_landing_started.json", {"role": role, "utc": utc(), "writer": process_identity(os.getpid())})
        package = root / "package"
        package.mkdir(mode=0o700)
        for name, raw_file in {**contents, MANIFEST: raw_manifest}.items():
            path = package / name
            path.parent.mkdir(exist_ok=True, parents=True)
            with path.open("xb") as stream:
                stream.write(raw_file)
        proof = verify_package(root)
        write_once(root / "stage1_landing_closed.json", {"role": role, "utc": utc(), "package": proof})
        event("LANDED", {"role": role, "package": proof})


def observe_child(parent, generator, seen):
    pending = [parent]
    visited = set()
    while pending and len(visited) < 20:
        pid = pending.pop()
        if pid in visited:
            continue
        visited.add(pid)
        proc = Path("/proc") / str(pid)
        try:
            descendants = (proc / "task" / str(pid) / "children").read_text()
            pending += [int(child) for child in descendants.split()]
            args = (proc / "cmdline").read_bytes().split(b"\0")
            if args[:6] != [os.fsencode(PYTHON), b"-I", b"-B", b"-X", b"utf8", os.fsencode(generator)]:
                continue
            identity = process_identity(pid)
            if not identity:
                continue
            seen[pid] = identity
            if os.readlink(proc / "exe") != str(PYTHON):
                continue
            rows = (proc / "mountinfo").read_text().splitlines()
            mounts = {}
            wanted = {str(generator.parent), str(generator.parent.parent), str(ENV_ROOT), "/dev"}
            for row in rows:
                parts, source = row.split(" - ", 1)
                fields = parts.split()
                if fields[4] in wanted:
                    mounts[fields[4]] = {"mount_id": fields[0], "options": fields[5], "filesystem": source.split()[0]}
            ns = {kind: os.readlink(proc / "ns" / kind) for kind in ("pid", "mnt", "net", "ipc")}
            ours = {kind: os.readlink("/proc/self/ns/" + kind) for kind in ns}
            ok = (set(mounts) == wanted and all(ns[k] != ours[k] for k in ns)
                  and "ro" in mounts[str(generator.parent)]["options"].split(",")
                  and "rw" in mounts[str(generator.parent.parent)]["options"].split(",")
                  and "ro" in mounts[str(ENV_ROOT)]["options"].split(",")
                  and mounts["/dev"]["filesystem"] == "tmpfs")
            if not live_identity(identity):
                continue
            return {"observed_utc": utc(), "process": identity, "argv": [os.fsdecode(arg) for arg in args if arg],
                    "namespaces": ns, "observer_namespaces": ours, "mounts": mounts, "passes": ok}
        except (FileNotFoundError, ProcessLookupError, PermissionError):
            continue
    return None


def generate(role):
    verify_identity(check_import_origins=True)
    root = ROOTS[role]
    exact_directory(root)
    before = verify_package(root)
    check(load(root / "stage1_landing_closed.json")["package"] == before, "landing witness differs")
    started = root / "stage1_generation_started.json"
    closed = root / "stage1_generation_closed.json"
    check(all(absent(root / name) for name in
              ("inputs", "staging", "control", "registry", "work", started.name, closed.name)), "case already used")
    if role == "fault":
        prior = load(ROOTS["healthy"] / closed.name)
        check(prior["launcher_rc"] == 0 and prior["passed"] is True, "healthy case has no accepted close")
    command = ["bash", str(root / "package" / LAUNCHER), str(root), str(ENV_ROOT), str(PYTHON), "generate", "generated-only"]
    write_once(started, {"role": role, "utc": utc(), "observer": process_identity(os.getpid()),
                         "argv": command, "package": before})
    event("GENERATION_START", {"role": role, "utc": utc(), "argv": command})
    child = subprocess.Popen(command, stdin=subprocess.DEVNULL)
    child_identity = process_identity(child.pid)
    write_once(root / "stage1_launcher_identity.json", {"role": role, "utc": utc(), "launcher": child_identity})
    proof, seen = None, {}
    deadline = time.monotonic() + 15
    while child.poll() is None and time.monotonic() < deadline:
        proof = observe_child(child.pid, root / "package/generate_recovery_fixture.py", seen)
        if proof:
            event("GENERATING_PROCESS", {"role": role, **proof})
            break
        time.sleep(0.05)
    rc = child.wait()
    still_live = [item for item in seen.values() if live_identity(item)]
    passed = bool(rc == 0 and proof and proof["passes"] and not still_live)
    result = {"role": role, "utc": utc(), "observer": process_identity(os.getpid()), "launcher": child_identity,
              "native_observation": proof, "observed_generators_still_live": still_live, "launcher_rc": rc, "passed": passed}
    write_once(closed, result)
    event("GENERATION_CLOSED", result)
    check(passed, "generation or its live process/mount proof did not pass")


def readback_case(root, role):
    exact_directory(root)
    package = verify_package(root)
    landing = load(root / "stage1_landing_closed.json")
    started = load(root / "stage1_generation_started.json")
    closed = load(root / "stage1_generation_closed.json")
    check(package == landing["package"] == started["package"], "package changed after landing")
    check(closed["passed"] and closed["launcher_rc"] == 0 and not live_identity(closed["launcher"])
          and not live_identity(closed["native_observation"]["process"]), "recorded generation writer still live")
    check(all(absent(root / name) for name in ("control", "work", "registry", "observations",
                                             "staging/APPROVED_GENERATED_CAMPAIGN.json", "staging/controls.json")),
          "a later phase path appeared")
    files = {name: existing_file(root / name, root).read_bytes()
             for name in (*AUDITS, "stage1_landing_started.json", "stage1_landing_closed.json")}
    generation = json.loads(files["staging/GENERATION.json"])
    check(generation["schema"] == "cl770-generated-assets-v2" and generation["generated_only"] is True,
          "not a generated-only manifest")
    proof = {}
    inputs = root / "inputs"
    for ref in generation["files"]:
        path = existing_file(Path(ref["path"]), inputs)
        check(path not in proof and sha(path) == ref["sha256"], "generated file digest or inventory differs")
        proof[path] = ref["sha256"]
    h5 = {}
    for arm in ("M_X", "M_Y"):
        path = inputs / "truth" / (arm + ".h5")
        check(str(path) == generation["arms"][arm]["paths"]["truth"] and path in proof, "synthetic H5 pin differs")
        info = path.stat()
        h5[arm] = {"path": str(path), "sha256": proof[path], "stat": {key: getattr(info, key) for key in
                   ("st_dev", "st_ino", "st_size", "st_mtime_ns", "st_ctime_ns")}}
    metadata = {"root": str(root), "role": role, "utc": utc(), "package": package, "verified_inputs": len(proof),
                "h5": h5, "copies": {name: digest(raw) for name, raw in files.items()}, "later_phase_paths_absent": True}
    return files, metadata


def readback():
    verify_identity()
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for role, root in ROOTS.items():
            files, meta = readback_case(root, role)
            for name, raw in files.items():
                archive.writestr(role + "/" + name, raw)
            event("READBACK_CASE", meta)
    raw = buffer.getvalue()
    event("READBACK_BYTES", {"sha256": digest(raw), "size": len(raw), "base64": base64.b64encode(raw).decode("ascii")})


def failure_readback():
    verify_identity()
    for role, root in ROOTS.items():
        out = {"role": role, "root": str(root), "absent": absent(root), "utc": utc(), "markers": {}}
        if not out["absent"]:
            exact_directory(root)
            for name in ("stage1_landing_started.json", "stage1_landing_closed.json",
                         "stage1_generation_started.json", "stage1_launcher_identity.json",
                         "stage1_generation_closed.json"):
                path = root / name
                if not absent(path):
                    raw = existing_file(path, root).read_bytes()
                    receipt = json.loads(raw)
                    live = {key: live_identity(receipt.get(key)) for key in ("writer", "observer", "launcher") if key in receipt}
                    child = (receipt.get("native_observation") or {}).get("process")
                    if child:
                        live["generator"] = live_identity(child)
                    out["markers"][name] = {"sha256": digest(raw), "raw_base64": base64.b64encode(raw).decode("ascii"),
                                             "recorded_identities_live": live}
            out["named_outputs"] = {name: not absent(root / name) for name in AUDITS}
            out["saved_outputs"] = {}
            for name in AUDITS[:3]:
                if out["named_outputs"][name]:
                    path = existing_file(root / name, root)
                    if path.stat().st_size <= 2 * 1024 * 1024:
                        raw = path.read_bytes()
                        out["saved_outputs"][name] = {"sha256": digest(raw), "raw_base64": base64.b64encode(raw).decode("ascii")}
        event("FAILURE_READBACK", out)


if __name__ == "__main__":
    os.umask(0o077)
    mode = sys.argv[1]
    if mode == "land":
        land()
    elif mode in ROOTS:
        generate(mode)
    elif mode == "readback":
        readback()
    elif mode == "failure":
        failure_readback()
    else:
        raise SystemExit(64)

CL770_STAGE1_PYTHON
