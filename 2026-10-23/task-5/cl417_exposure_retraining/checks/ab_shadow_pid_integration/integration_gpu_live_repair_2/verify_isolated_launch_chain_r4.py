"""Isolated subprocess checks of the actual CL417 pre-consumption code paths."""
import argparse
import builtins
import importlib.util
import json
import os
from pathlib import Path
import posixpath
import runpy
import shutil
import socket
import subprocess
import sys
import tempfile
from types import ModuleType, SimpleNamespace

HERE = Path(__file__).resolve().parent
CHECKS = HERE.parent.parent
ATTEMPT = "cl417-ab-rehearsal-20261125-exit-r1"
REL = f"00000000_04_00.0/{ATTEMPT}/start_241.sh"
LOGICAL_ROOT = "/home/thsxw/cl417_exposure/ab_shadow/" + ATTEMPT
SUP = HERE.parent / "integration_site_r3/supervise_private_scope.py"
WATCH = HERE.parent / "integration_r2/watch_shared.py"
BOUND = CHECKS / "ab_shared_gpu_bindings/shadow"
COMMON = BOUND / "shared_common.py"


class PreConsumption(BaseException):
    pass


class WatchBootstrapped(BaseException):
    pass


def emit(case, observed, expected):
    print(json.dumps({"case": case, "observed": observed, "expected": expected}, sort_keys=True), flush=True)
    assert observed == expected, case


def materialize(root, kind):
    control = root / "control"
    (control / "watcher" / "scripts" / REL).parent.mkdir(parents=True)
    (root / "records").mkdir()
    (root / "mx_shadow").mkdir()
    for name in ("start_shared.py", "start_shadow_r3.py"):
        source = BOUND / name if kind == "old" and name == "start_shared.py" else HERE / name
        shutil.copyfile(source, control / name)
    shutil.copyfile(COMMON, control / "shared_common.py")
    shutil.copyfile(WATCH, control / "watcher/watch_shared.py")
    readonly = CHECKS / "ab_shared_gpu_bindings/staged"
    shutil.copyfile(readonly / "shadow_sequence.sh", control / "shadow_sequence.sh")
    shutil.copyfile(readonly / "verify_deploy.py", control / "verify_deploy.py")
    r2 = HERE.parent / "integration_r2"
    shutil.copyfile(r2 / "py39/code_pins.json", control / "code_pins.json")
    shutil.copyfile(r2 / "SCRIPT_SHA256_UNSIGNED_R2.json", control / "watcher/SCRIPT_SHA256.json")
    shutil.copyfile(r2 / "start_241.sh", control / "watcher/scripts" / REL)
    shutil.copyfile(HERE.parent / "integration_site_r3/shadow_proc.py", control / "shadow_proc.py")
    shutil.copyfile(HERE.parent / "integration_site_r3/shadow_proc_base.py", control / "shadow_proc_base.py")
    (control / "deploy_inputs.json").write_text("{}\n", encoding="utf-8")


def cases(root, kind):
    materialize(root, "old" if kind != "repaired" else "new")
    control = root / "control"
    assert not any(Path(item).resolve() == control for item in sys.path if item)
    assert sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode
    root_name = root.name
    control_path = {key: root / rel for key, rel in (
        ("sequence", "control/shadow_sequence.sh"), ("watcher", "control/watcher/watch_shared.py"))}
    if kind == "watcher":
        watcher_test(root, control_path["watcher"])
        return
    passwd = ModuleType("pwd")
    passwd.getpwuid = lambda _: SimpleNamespace(pw_name="thsxw")
    sys.modules["pwd"] = passwd
    if kind == "old_import":
        try:
            runpy.run_path(str(control / "start_shared.py"), run_name="__main__")
        except ModuleNotFoundError as error:
            emit(kind, error.name, "shared_common")
        else:
            raise RuntimeError("expected isolated sibling import failure")
        return

    common = runpy.run_path(str(COMMON))
    site = {"host": "newslab-server-241", "account": "thsxw", "uid": 1000090,
            "namespaces": {"pid": "pid:[51]", "mnt": "mnt:[52]", "net": "net:[53]"},
            "cgroup_record": "0::/test/fixture\n"}
    pinned_roles = ("control/verify_deploy.py", "control/code_pins.json", "control/deploy_inputs.json",
                    "control/watcher/watch_shared.py", "control/watcher/SCRIPT_SHA256.json",
                    "control/watcher/scripts/" + REL)
    lock = {"site": site, "run_limit_seconds": 2580, "attempt_id": root_name,
            "start_sequence": {"path": "control/shadow_sequence.sh",
                               "sha256": common["digest"](control_path["sequence"].read_bytes())},
            "bundle_file_sha256": {role: common["digest"]((root / role).read_bytes()) for role in pinned_roles},
            "execution_environment": {"PATH": "/usr/bin:/bin", "HOME": str(root)}}

    def approved(test_root, lock_sha, approval_sha):
        assert test_root == root and (lock_sha, approval_sha) == ("1" * 64, "2" * 64)
        return lock

    reached = []
    def stop_before_write(path, doc):
        reached.append((path, doc))
        raise PreConsumption

    def inherited_guard(*_args, **_kwargs):
        raise RuntimeError("no subprocess may be created by the offline target")

    socket.gethostname = lambda: site["host"]
    os.geteuid = lambda: site["uid"]
    real_readlink = os.readlink
    def fake_readlink(path, *args, **kwargs):
        key = str(path).rpartition("/")[2]
        if str(path).startswith("/proc/self/ns/"):
            return site["namespaces"][key]
        return real_readlink(path, *args, **kwargs)
    os.readlink = fake_readlink
    original_text = Path.read_text
    Path.read_text = lambda p, *args, **kwargs: (
        site["cgroup_record"] if p.as_posix() == "/proc/self/cgroup" else original_text(p, *args, **kwargs))
    shutil.disk_usage = lambda _: SimpleNamespace(free=170_000_000_000)
    subprocess.run = inherited_guard
    subprocess.Popen = inherited_guard
    sys.argv[:] = ["entry", str(root), "--lock-sha256", "1" * 64, "--approval-sha256", "2" * 64]
    if kind == "old_json":
        runtime = ModuleType("shared_common")
        runtime.__dict__.update(common, approved_lock=approved, write_new=stop_before_write)
        sys.modules["shared_common"] = runtime
        try:
            runpy.run_path(str(control / "start_shared.py"), run_name="__main__")
        except NameError as error:
            emit(kind, [str(error), len(reached)], ["name 'json' is not defined", 0])
        else:
            raise RuntimeError("expected actual old JSON branch to fail")
        return

    def trace(frame, event, value):
        if event == "call" and frame.f_code.co_name == "main" and Path(frame.f_code.co_filename) == control / "start_shadow_r3.py":
            # Linux lstat/namespace approval is the mocked seam; the real runpy handoff and inner code are left intact.
            frame.f_globals["preflight"] = lambda task, h1, h2: control / "start_shared.py" if (
                task == root and h1 == "1" * 64 and h2 == "2" * 64) else None
        if event == "return" and frame.f_code.co_name == "load_shared_common" and Path(frame.f_code.co_filename) == control / "start_shared.py":
            value["approved_lock"] = approved
            value["write_new"] = stop_before_write
        return trace

    if kind == "repaired":
        sys.settrace(trace)
    try:
        runpy.run_path(str(control / "start_shadow_r3.py"), run_name="__main__")
    except PreConsumption:
        pass
    finally:
        sys.settrace(None)
    path, data = reached[0]
    emit(kind, {"count": len(reached), "target": path.name, "identity": data["attempt_id"],
                "site": data["site"], "table_pinned": data["sequence_sha256"] == lock["start_sequence"]["sha256"],
                "actual_marker": path.exists(), "sibling_module_injected": "shared_common" in sys.modules,
                "strict_python": [sys.flags.isolated, sys.flags.no_site]},
         {"count": 1, "target": "attempt_started.json", "identity": root_name,
          "site": site["host"], "table_pinned": True, "actual_marker": False,
          "sibling_module_injected": False, "strict_python": [1, 1]})


def watcher_test(root, watcher):
    if os.name == 'nt':
        sys.modules['fcntl'] = ModuleType('fcntl')  # Linux-only flock is reached after the test boundary.
    logical = LOGICAL_ROOT + "/control/watcher"
    environ = dict(os.environ, CL417_SHADOW_ATTEMPT=ATTEMPT)
    watcher_os = SimpleNamespace(path=posixpath, environ=environ, getuid=lambda: 1000090, getpid=os.getpid)
    real_import = builtins.__import__
    real_open = builtins.open
    prior = runpy.run_path
    bridge_loaded = []

    def runner(path, *args, **kwargs):
        if path == LOGICAL_ROOT + "/control/shadow_proc.py":
            actual = prior(str(root / "control/shadow_proc.py"))
            assert issubclass(actual["Bridge"], actual["BASE"]["Bridge"])
            def bridge(h):
                assert h == LOGICAL_ROOT
                bridge_loaded.append(True)
                return object()
            return {**actual, "Bridge": bridge}
        return prior(path, *args, **kwargs)

    def import_bound(name, g=None, *args, **kwargs):
        if name == "os" and g and g.get("__file__") == str(watcher):
            return watcher_os
        return real_import(name, g, *args, **kwargs)

    def file_bound(path, *args, **kwargs):
        if path == logical + "/SCRIPT_SHA256.json":
            return real_open(watcher.parent / "SCRIPT_SHA256.json", *args, **kwargs)
        if path == logical + "/watch.log":
            raise WatchBootstrapped
        return real_open(path, *args, **kwargs)

    sys.argv[:] = [str(watcher), logical]
    builtins.__import__ = import_bound
    builtins.open = file_bound
    runpy.run_path = runner
    reached = False
    try:
        prior(str(watcher), run_name="__main__")
    except WatchBootstrapped:
        reached = True
    finally:
        builtins.__import__ = real_import
        builtins.open = real_open
        runpy.run_path = prior
    emit("watcher", [reached, bridge_loaded, "shared_common" in sys.modules, (root / "records/attempt_started.json").exists()],
         [True, [True], False, False])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--child", choices=("old_import", "old_json", "repaired", "watcher"))
    parser.add_argument("--root", type=Path)
    args = parser.parse_args()
    if args.child:
        cases(args.root, args.child)
        return
    source = SUP.read_text(encoding="utf-8")
    emit("bound supervisor flags and dispatch mode",
         ["[PYTHON, '-I', '-B', '-S'" in source, "[PYTHON, '-B', str(args.root / bridge_path)" in source,
          "runpy.run_path(str(entry), run_name='__main__')" in (HERE / "start_shadow_r3.py").read_text("utf-8")],
         [True, True, True])
    for scenario in ("old_import", "old_json", "repaired", "watcher"):
        with tempfile.TemporaryDirectory(prefix="cl417-r4-local-") as workspace:
            root = Path(workspace) / ATTEMPT
            result = subprocess.run([sys.executable, "-I", "-B", "-S", __file__,
                                     "--child", scenario, "--root", str(root)],
                                    capture_output=True, text=True, timeout=25)
            print(result.stdout, end="", flush=True)
            if result.returncode:
                print(result.stderr, end="", file=sys.stderr, flush=True)
                raise SystemExit(result.returncode)


if __name__ == "__main__":
    main()
