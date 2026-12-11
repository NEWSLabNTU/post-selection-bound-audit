"""Offline checks for the exact live preparation and readback candidates."""
import ast
import copy
import json
import os
from pathlib import Path, PurePosixPath
import runpy
import stat
import subprocess
import tempfile
from types import SimpleNamespace

import build_live_requests_r4b as build

HERE = Path(__file__).resolve().parent
BASH = "C:/Program Files/Git/bin/bash.exe"
live = build.live


def check(case, observed, expected):
    print(json.dumps({"case": case, "observed": observed, "expected": expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise ValueError(case)


def reject(func, part):
    try:
        func()
    except ValueError as error:
        return part in str(error)
    return False


def linux_paths():
    live.ROOT = PurePosixPath(live.ROOT.as_posix())
    live.VERSION = live.ROOT / "control/live_r4"
    live.SUP = live.ROOT / "control/supervise_private_scope.py"
    live.RO_TREES = tuple(path.replace("\\", "/") for path in live.RO_TREES)


def row(number, path, flags, kind):
    return f"{number} 1 0:5 / {path} {flags} - {kind} fixture rw"


def mounts():
    rw = (str(live.ROOT / "control"), str(live.ROOT / "records"), str(live.ROOT / "mx_shadow"))
    ro = live.RO_TREES + tuple(str(live.ROOT / "control" / role) for role in live.OVERLAY)
    ops = [row(i, p, "ro,nosuid", "ext4") for i, p in enumerate(ro, 10)]
    ops += [row(i, p, "rw,nosuid", "ext4") for i, p in enumerate(rw, 70)]
    ops += [row(99, "/", "ro,nosuid", "tmpfs"), row(113, ro[0], "rw,nosuid", "ext4")]
    paths = (*ro, *rw, "/")
    mids = [str(x) for x in (*range(10, 10 + len(ro)), *range(70, 70 + len(rw)), 99)]
    proof = {p: live.mount_row(ops, [m]) for p, m in zip(paths, mids)}
    live.verify_mounts(proof)
    check("read-only tmpfs root with dedicated writable control/records/output", proof["/"]["effective_ro"], True)
    tmpfs_rw = copy.deepcopy(proof)
    tmpfs_rw["/"] = live.mount_row([row(99, "/", "rw", "tmpfs")], ["99"])
    live.verify_mounts(tmpfs_rw)
    check("writable tmpfs root with same private mounts is accepted", tmpfs_rw["/"]["effective_ro"], False)
    changed = copy.deepcopy(proof)
    changed[ro[0]] = live.mount_row(ops, ["113"])
    check("effective source row RW even with a matching RO shadow row", reject(lambda: live.verify_mounts(changed),
                                                                               "read-only mount not bound"), True)
    changed = copy.deepcopy(proof)
    fixture = str(live.ROOT / "fixtures")
    changed[fixture]["effective_ro"] = False
    check("fixture must be read-only", reject(lambda: live.verify_mounts(changed), "read-only mount not bound"), True)
    changed = copy.deepcopy(proof)
    changed[rw[1]]["effective_ro"] = True
    check("receipt directory must remain writable", reject(lambda: live.verify_mounts(changed),
                                                           "dedicated mount is not writable"), True)
    check("missing actual FD mount ID", reject(lambda: live.mount_row(ops, []), "mount ID missing"), True)
    with tempfile.TemporaryDirectory(prefix="cl417-projection-local-") as work:
        p = Path(work) / "production-sentinel"
        check("production sentinel absent", live.protected_absences((str(p),)), {str(p): "ENOENT"})
        p.write_bytes(b"local-rehearsal-sentinel")
        check("visible sentinel is rejected", reject(lambda: live.protected_absences((str(p),)),
                                                     "protected probe is visible"), True)


def argv_and_layout():
    original = live.Path, live.system_file, live.os.readlink
    try:
        live.system_file = lambda path: None
        live.os.readlink = lambda path: "usr" + path
        def synthetic_path(path):
            mode = (stat.S_IFCHR if path in live.NVIDIA_DEVICES else
                    stat.S_IFDIR if path == "/lib" else stat.S_IFLNK)
            return SimpleNamespace(lstat=lambda: SimpleNamespace(st_mode=mode, st_uid=0))
        live.Path = synthetic_path
        legacy = live.system_layout()
    finally:
        live.Path, live.system_file, live.os.readlink = original
    check("non-symlink system directory branch reads st_uid", legacy["/lib"], None)
    argv = live.bwrap_argv(legacy, "a" * 64)
    readonly = [(argv[i+1], argv[i+2]) for i, arg in enumerate(argv) if arg == "--ro-bind"]
    writable = [(argv[i+1], argv[i+2]) for i, arg in enumerate(argv) if arg == "--bind"]
    check("production parents are not projected into the namespace",
          any(src in {"/", "/home", "/home/thsxw", "/mnt", "/mnt/evo", live.BASE}
              for src, _ in readonly + writable), False)
    check("only the already-bound GPU shadow root is a writable bind",
          writable, [(str(live.ROOT), str(live.ROOT))])
    check("exact launch overlays preserve staged host files outside the private mount view",
          [(src, dst) for src, dst in readonly if src.endswith(live.OVERLAY)],
          [(str(live.VERSION / name), str(live.ROOT / "control" / name)) for name in live.OVERLAY])
    check("private reader and watcher use isolated standard library flags",
          argv[-7:-2], [live.PY, "-I", "-B", "-S", str(live.VERSION / "live_cpu_scope_241.py")])


def scripts():
    verified, policy, scripts = build.candidate()
    frozen = json.loads((HERE / "FROZEN_LIVE_SCOPE_REPAIR_R4B.json").read_bytes())
    check("saved #2879 deployment digest reconstructed from frozen operand and observed H5 mtime",
          verified["reconstructed_deploy_inputs_sha256"], build.DEPLOY_SHA)
    check("cross-receipt static predecessor and role bindings",
          [policy["predecessor_sha"], policy["launch_bundle"]["control/deploy_inputs.json"]],
          [build.PREDECESSOR_SHA, build.DEPLOY_SHA])
    wrapper = runpy.run_path(str(build.T5 / "cl131_post_seed2_tools/phase_b/ssh_log.py"))
    for name, raw in scripts.items():
        target = HERE / name
        check(f"{name} exact bytes", [build.sha(raw), raw == target.read_bytes()],
              [frozen["candidates"][name], True])
        body = raw.split(build.HEAD.encode(), 1)[1].rsplit(b"CL417_CPU_LIVE_PY\n", 1)[0]
        compile(ast.parse(body), name, "exec")
        check(f"{name} admission by the original wrapper", bool(wrapper["DENY"].search(raw.decode())
                                                               or wrapper["RM"].search(raw.decode())), False)
        check(f"{name} no launch action in entry point",
              ast.unparse(ast.parse(body).body[-1].body[0].value.func),
              "on_host_prepare" if name == build.NAMES["prepare"] else "on_host_probe")
        proc = subprocess.run([BASH, "--noprofile", "--norc", "-n", str(target)],
                              stdin=subprocess.DEVNULL, capture_output=True, timeout=15)
        check(f"{name} bash syntax", [proc.returncode, proc.stderr.decode()], [0, ""])
    check("active witness window fits fixed CPU budget",
          policy["prepare_scope"]["prepare_seconds"] + 90, 900)
    check("handoff points to the preserved supervisor and requires distinct lock and approval digests",
          frozen["handoff_after_separate_gpu_approval"][5:], [
              "request-launch", str(live.ROOT), "--preparation-sha256", frozen["prepare_scope_sha256"],
              "--ready-sha256", "<exact-live-ready-sha256>", "--lock-sha256", "<approved-site-lock-sha256>",
              "--approval-sha256", "<separately-approved-LAB_AB_ONE_ATTEMPT-sha256>"])


def main():
    linux_paths()
    mounts()
    argv_and_layout()
    scripts()


if __name__ == "__main__":
    main()
