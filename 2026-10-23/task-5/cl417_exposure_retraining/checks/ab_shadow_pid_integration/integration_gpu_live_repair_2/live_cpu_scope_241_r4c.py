"""CPU-only mount envelope and one live site readback, both separately approved."""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import runpy
import socket
import stat
import subprocess
import sys
import time

ROOT = Path("/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r1")
VERSION = ROOT / "control/live_r4"
NAME = ROOT.name
UID = 1000090
HOST = "newslab-server-241"
GPU = "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"
BUS = "00000000:04:00.0"
BASE = "/mnt/evo/thsxw/unitraj_av2_v1"
ENV_ROOT = BASE + "/env/miniforge3/envs/unitraj_cu128"
PY = ENV_ROOT + "/bin/python"
SOURCE = BASE + "/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"
H5 = ROOT / "fixtures/cl417-ab-pure-synthetic/train/0.h5"
H5_LINK = ROOT / "inputs/cache/cl417-ab-pure-synthetic/train/0.h5"
BWRAP = "/usr/bin/bwrap"
SUP = ROOT / "control/supervise_private_scope.py"
PREPARE = ROOT / "control/prepare_scope.json"
READY = ROOT / "records/controller_ready.json"
NO_LAUNCH = ("control/approval.json", "control/site_lock.json", "records/launch_handoff.json",
             "records/attempt_started.json", "control/watcher/release/mx")
OVERLAY = ("start_shared.py", "start_shadow_r3.py")
RO_TREES = (SOURCE, ENV_ROOT, BASE + "/repos/MetaDrive", BASE + "/repos/ScenarioNet",
            str(ROOT / "fixtures"), str(ROOT / "inputs"), str(ROOT / "staged"), str(VERSION))
PROTECTED_PROBES = ("/home/thsxw/.ssh", "/home/thsxw/.codex", "/home/thsxw/.config",
                    BASE + "/runtime", BASE + "/docs", BASE + "/data",
                    BASE + "/isolation/task_E_read_acceptance_v0_10/inputs",
                    BASE + "/isolation/task_E_read_acceptance_v0_10/runtime",
                    "/home/thsxw/cl417_exposure/ctl/watch5", "/home/thsxw/cl417_exposure/mx_r3",
                    "/home/thsxw/cl417_exposure/my_r3", "/home/thsxw/cl417_exposure/smoke/my_r3_b2",
                    "/home/thsxw/cl417_exposure/smoke/my_r3_b3")
NVIDIA_DEVICES = ("/dev/nvidiactl", "/dev/nvidia-uvm", "/dev/nvidia1")
SYS_PATHS = ("/usr", "/etc/ld.so.cache", "/etc/passwd", "/etc/group", "/etc/nsswitch.conf",
             "/sys/devices", "/sys/bus/pci")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(obj):
    return (json.dumps(obj, ensure_ascii=True, sort_keys=True, separators=(",", ":")) + "\n").encode()


def emit(event, value):
    print(json.dumps({"event": event, "value": value}, sort_keys=True), flush=True)


def read_exact(path, maximum=1 << 20):
    st = path.lstat()
    require(path.resolve(strict=True) == path and stat.S_ISREG(st.st_mode)
            and st.st_uid == UID and st.st_nlink == 1 and st.st_size <= maximum,
            "unbound artifact: " + str(path))
    with path.open("rb") as handle:
        return handle.read(maximum + 1)


def checked(path, expected, maximum=1 << 20):
    raw = read_exact(path, maximum)
    require(sha(raw) == expected, "SHA mismatch: " + str(path))
    return raw


def write_new(path, raw):
    require(path.parent.resolve(strict=True) == path.parent, "aliased output parent")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o400)
    with os.fdopen(fd, "wb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    directory = os.open(path.parent, os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)
    checked(path, sha(raw))


def no_launch_records():
    for name in NO_LAUNCH:
        require(not os.path.lexists(ROOT / name), "existing launch artifact: " + name)


def system_file(path):
    st = Path(path).lstat()
    require(stat.S_ISREG(st.st_mode) and st.st_uid == 0 and not st.st_mode & 0o022,
            "required trusted local tool unavailable: " + path)
    return st


def preconditions(policy):
    require(socket.gethostname() == HOST and os.getuid() == os.geteuid() == UID,
            "host or account differs")
    require(ROOT.resolve(strict=True) == ROOT and ROOT.stat().st_uid == UID,
            "shadow root is not canonical and owned")
    require(os.environ.get("CUDA_VISIBLE_DEVICES") == "" and os.environ.get("NVIDIA_VISIBLE_DEVICES") == "void",
            "CPU mode is not bound")
    no_launch_records()
    static = json.loads(checked(ROOT / "records/cpu_static_stage.json", policy["static_receipt_sha256"]))
    require(static["root"] == str(ROOT) and static["state"] == "CPU_STATIC_STAGED"
            and static["boot_id"] == Path("/proc/sys/kernel/random/boot_id").read_text().strip(),
            "static receipt or boot differs")
    for relative, role in policy["original_roles"].items():
        checked(ROOT / relative, role["sha256"], role["bytes"])
    for relative, proof in (("control/deploy_inputs.json", "deploy_sha"),
                            ("records/predecessor_exit.json", "predecessor_sha")):
        checked(ROOT / relative, policy[proof])
    return static


def bwrap_argv(legacy_links, prep_sha):
    # Default root is an empty mount tree; do not project the host /home or /mnt.
    cmd = [BWRAP, "--unshare-user", "--clearenv", "--chdir", str(ROOT)]
    for src in SYS_PATHS:
        cmd.extend(("--ro-bind", src, src))
    for name, target in legacy_links.items():
        if target is None:
            cmd.extend(("--ro-bind", name, name))
        else:
            cmd.extend(("--symlink", target, name))
    cmd.extend(("--ro-bind", "/proc", "/proc", "--dev", "/dev", "--tmpfs", "/dev/shm",
                "--tmpfs", "/tmp", "--bind", str(ROOT), str(ROOT)))
    for src in RO_TREES:
        cmd.extend(("--ro-bind", src, src))
    for role in OVERLAY:
        cmd.extend(("--ro-bind", str(VERSION / role), str(ROOT / "control" / role)))
    for node in NVIDIA_DEVICES:
        cmd.extend(("--dev-bind", node, node))
    defaults = {"PATH": "/usr/bin:/bin", "LC_ALL": "C", "HOME": str(ROOT),
                "CUDA_VISIBLE_DEVICES": "", "NVIDIA_VISIBLE_DEVICES": "void",
                "SSH_CONNECTION": os.environ.get("SSH_CONNECTION", "")}
    for key, value in defaults.items():
        cmd.extend(("--setenv", key, value))
    cmd.extend(("--", PY, "-I", "-B", "-S", str(VERSION / "live_cpu_scope_241.py"), "enter", prep_sha))
    return cmd


def system_layout():
    system_file(BWRAP)
    system_file("/usr/bin/nsenter")
    legacy = {}
    for path in ("/bin", "/sbin", "/lib", "/lib64"):
        entry = Path(path).lstat()
        if stat.S_ISLNK(entry.st_mode):
            dest = os.readlink(path)
            require(dest in {"/usr" + path, "usr" + path, "usr/lib", "/usr/lib", "usr/lib64", "/usr/lib64"},
                    "system path alias outside projected /usr")
            legacy[path] = dest
        else:
            require(stat.S_ISDIR(entry.st_mode) and entry.st_uid == 0, "unexpected system path " + path)
            legacy[path] = None
    for path in NVIDIA_DEVICES:
        require(stat.S_ISCHR(Path(path).lstat().st_mode), "required device node missing: " + path)
    return legacy


def on_host_prepare(policy, payloads):
    preconditions(policy)
    legacy = system_layout()
    require(not os.path.lexists(VERSION) and not os.path.lexists(PREPARE)
            and not os.path.lexists(READY), "scope has already been prepared")
    files = {key: gzip.decompress(bytes.fromhex(value)) for key, value in payloads.items()}
    require({key: sha(value) for key, value in files.items()} == policy["candidate_files"],
            "CPU preparation bytes differ")
    VERSION.mkdir(mode=0o700)
    for name, raw in files.items():
        write_new(VERSION / name, raw)
    prep_raw = encode(policy["prepare_scope"])
    write_new(PREPARE, prep_raw)
    emit("CPU_LIVE_WITNESS_REQUEST", {"prepare_sha256": sha(prep_raw),
                                     "prepare_seconds": policy["prepare_scope"]["prepare_seconds"],
                                     "bwrap_sha256": hashlib.sha256(Path(BWRAP).read_bytes()).hexdigest(),
                                     "deploy_inputs_sha256": policy["deploy_sha"]})
    os.execv(BWRAP, bwrap_argv(legacy, sha(prep_raw)))


def mount_operand(path):
    with open("/proc/self/mountinfo", encoding="utf-8") as stream:
        rows = stream.read().splitlines()
    flags = os.O_RDONLY | os.O_CLOEXEC
    fd = os.open(path, flags)
    try:
        with open(f"/proc/self/fdinfo/{fd}", encoding="utf-8") as stream:
            mids = re.findall(r"^mnt_id:\s+(\d+)$", stream.read(), re.M)
    finally:
        os.close(fd)
    return mount_row(rows, mids)


def mount_row(rows, mids):
    require(len(mids) == 1, "mount ID missing or ambiguous")
    matches = [line for line in rows if line.split(" ", 1)[0] == mids[0]]
    require(len(matches) == 1, "effective mount row missing or ambiguous")
    fields = matches[0].split()
    require(" - " in matches[0] and len(fields) >= 10, "invalid mount row")
    return {"id": mids[0], "mountpoint": fields[4], "effective_ro": "ro" in fields[5].split(","),
            "raw": matches[0]}


def verify_mounts(proof):
    for path in RO_TREES + tuple(str(ROOT / "control" / name) for name in OVERLAY):
        row = proof[path]
        require(row["effective_ro"] and row["mountpoint"] == path, "read-only mount not bound: " + path)
    for path in (str(ROOT / "control"), str(ROOT / "records"), str(ROOT / "mx_shadow")):
        require(not proof[path]["effective_ro"], "required dedicated mount is not writable: " + path)
    require(proof["/"]["raw"].split(" - ", 1)[1].split()[0] == "tmpfs",
            "root is not the isolated tmpfs")


def protected_absences(paths=PROTECTED_PROBES):
    result = {}
    for path in paths:
        try:
            os.lstat(path)
        except FileNotFoundError:
            result[path] = "ENOENT"
        else:
            raise ValueError("a protected probe is visible in the private scope")
    return result


def projection_evidence():
    readonly = RO_TREES + tuple(str(ROOT / "control" / name) for name in OVERLAY)
    proof = {path: mount_operand(path) for path in readonly + ("/", str(ROOT / "control"), str(ROOT / "records"), str(ROOT / "mx_shadow"))}
    verify_mounts(proof)
    absences = protected_absences()
    original = H5.stat()
    alias = H5_LINK.stat()
    require(H5_LINK.is_symlink() and H5_LINK.resolve(strict=True) == H5
            and (original.st_dev, original.st_ino) == (alias.st_dev, alias.st_ino),
            "H5 projection differs")
    return {"mounts": proof, "protected": absences, "alias": [original.st_dev, original.st_ino]}


def inside_enter(prep_sha):
    checked(PREPARE, prep_sha)
    report = projection_evidence()
    emit("OUTER_PROJECTION", report)
    os.execv(PY, [PY, "-I", "-B", "-S", str(SUP), "witness", str(ROOT), "--preparation-sha256", prep_sha])


def inside_inspect(prep_sha):
    checked(PREPARE, prep_sha)
    ready = json.loads(read_exact(READY))
    report = projection_evidence()
    ns = {kind: os.readlink("/proc/self/ns/" + kind) for kind in ("pid", "mnt", "net")}
    init = {kind: os.readlink("/proc/1/ns/" + kind) for kind in ns}
    require(os.getuid() == UID and init == ns == ready["live_namespaces"]
            and ns["pid"] != ready["host_pid_view"] and os.readlink("/proc/self") == str(os.getpid()),
            "unexpected proc, uid or private namespace")
    require(not os.path.lexists(ROOT / "control/host_proc")
            and not os.path.lexists("/proc/" + str(ready["host_witness_pid"])), "host process view exposed")
    cg = Path("/proc/self/cgroup").read_text()
    require(cg == ready["cgroup_record"], "private cgroup differs")
    os.environ.update(CL417_HOST_PID_VIEW=ready["host_pid_view"],
                      CL417_HOST_WITNESS_PID=str(ready["host_witness_pid"]),
                      CL417_HOST_WITNESS_TICKS=str(ready["host_witness_ticks"]))
    bridge = runpy.run_path(str(ROOT / "control/shadow_proc.py"))["Bridge"](ROOT)
    require(bridge.host_is_current(), "restricted broker no longer ties this client to controller")
    with runpy.run_path(str(ROOT / "control/shadow_proc.py"))["launch_gate"](ROOT):
        gate = (ROOT / "control/launch_gate.lock").stat()
    pid = str(os.getpid())
    report.update(uid=UID, namespaces=ns, cgroup=cg, self_pid=pid, gate=[gate.st_dev, gate.st_ino])
    for role in OVERLAY:
        report[role] = sha(read_exact(ROOT / "control" / role))
    return report


def propose_site_lock(policy, ready, ready_sha, mountproof):
    env = {"PATH": "/usr/bin:/bin", "LC_ALL": "C", "HOME": str(ROOT),
           "CL417_HOST_PID_VIEW": ready["host_pid_view"],
           "CL417_HOST_WITNESS_PID": str(ready["host_witness_pid"]),
           "CL417_HOST_WITNESS_TICKS": str(ready["host_witness_ticks"])}
    return {"schema": "cl417-lab-site-lock-v1", "state": "APPROVED_SHARED_241_LAB_ONLY",
            "attempt_id": NAME, "canonical_shadow_root": str(ROOT), "run_limit_seconds": 2580,
            "execution_environment": env, "start_sequence": policy["sequence"],
            "bundle_file_sha256": policy["launch_bundle"],
            "site": {"host": HOST, "address": "10.4.42.241", "account": "thsxw", "uid": UID,
                     "namespaces": ready["live_namespaces"], "cgroup_record": ready["cgroup_record"],
                     "observer_host_pid_ns": ready["host_pid_view"], "boot_id": ready["boot_id"],
                     "nvidia_smi": "/usr/bin/nvidia-smi", "gpu_uuid": GPU, "gpu_bdf": BUS},
            "shadow_pid_integration_r3": {"controller_ready_sha256": ready_sha,
                                          "predecessor_exit_sha256": policy["predecessor_sha"],
                                          "exit_grace_seconds": 119,
                                          "role_sha256": policy["launch_roles"]},
            "cpu_live_evidence_sha256": sha(encode(mountproof)),
            "preparation_sha256": sha(encode(policy["prepare_scope"])),
            "binding_deadline_monotonic_ns": ready["prepare_deadline_monotonic_ns"]}


def on_host_probe(policy):
    static = preconditions(policy)
    data = checked(PREPARE, sha(encode(policy["prepare_scope"])))
    for name, want in policy["candidate_files"].items():
        checked(VERSION / name, want)
    until = time.monotonic() + 20
    while not os.path.lexists(READY) and time.monotonic() < until:
        time.sleep(0.2)
    ready_raw = read_exact(READY)
    ready = json.loads(ready_raw)
    require(ready["attempt_id"] == NAME and ready["boot_id"] == static["boot_id"]
            and ready["pid1_inner"] == 1 and ready["host_projection"] == "LIMITED_PEERCRED_RPC"
            and ready["transport_watch"] == ready["launch_interlock"] == "READY"
            and ready["supervisor_sha256"] == policy["prepare_scope"]["role_sha256"]["control/supervise_private_scope.py"],
            "ready identity is not bound")
    deadline = ready["prepare_deadline_monotonic_ns"]
    require(time.monotonic_ns() + 20_000_000_000 < deadline, "under 20 seconds left for live readback")
    broker = runpy.run_path(str(ROOT / "control/identity_broker.py"))
    orig = json.loads(read_exact(ROOT / "records/witness_origin.json"))["birth"]
    controller = broker["snapshot"](ready["host_witness_pid"], ready["boot_id"], UID, owned=True)
    pid1 = ready["pid1_birth"]
    live = broker["snapshot"](pid1["pid"], ready["boot_id"], UID, owned=True)
    witness = broker["snapshot"](orig[0], ready["boot_id"], UID, owned=True)
    require(controller and live and witness and live["ticks"] == pid1["ticks"]
            and live["nspid"] == (pid1["pid"], 1) and controller["ticks"] == ready["host_witness_ticks"]
            and witness["ticks"] == orig[1] and witness["namespace"] == orig[3]
            and orig[2] == ready["boot_id"] and ready["host_pid_view"] == static["site_host_pid_view"]
            and all(row["directory_uid"] == UID for row in (controller, live, witness)),
            "witness, controller or private PID 1 birth changed")
    argv = ["/usr/bin/nsenter", "--target", str(pid1["pid"]), "--user", "--mount", "--net", "--pid", "--root", "--wd",
            "--preserve-credentials", PY, "-I", "-B", "-S", str(VERSION / "live_cpu_scope_241.py"), "inspect", sha(data)]
    done = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=15)
    emit("PRIVATE_SCOPE_CHECK_RAW", {"rc": done.returncode, "stdout": done.stdout, "stderr": done.stderr})
    require(done.returncode == 0, "private projection or broker check failed")
    report = json.loads(done.stdout)
    verify_mounts(report["mounts"])
    require(report["namespaces"] == ready["live_namespaces"] and report["cgroup"] == ready["cgroup_record"]
            and set(report["protected"]) == set(PROTECTED_PROBES)
            and set(report["protected"].values()) == {"ENOENT"} and report["alias"] ==
            [static["fileset"][0][key] for key in ("device", "inode")],
            "private protection evidence differs")
    gate = (ROOT / "control/launch_gate.lock").lstat()
    peer = (ROOT / "control/identity.sock").lstat()
    require([gate.st_dev, gate.st_ino] == report["gate"] and stat.S_ISSOCK(peer.st_mode)
            and stat.S_ISREG(gate.st_mode) and gate.st_nlink == 1 and gate.st_uid == peer.st_uid == UID,
            "private lock or broker socket is not bound")
    for role in OVERLAY:
        require(report[role] == policy["candidate_files"][role], "overlaid launch role differs")
    before = json.loads(checked(ROOT / "records/predecessor_exit.json", policy["predecessor_sha"]))
    require(before["boot_id"] == ready["boot_id"] and before["state"] == "GONE"
            and before["two_proc_directory_absences"] == [True, True]
            and set(before["files_sha256"]) == {"shadow_predecessor/code/job/job.pid",
                                                "shadow_predecessor/code/job/terminal.json"},
            "synthetic predecessor differs")
    for name, file_sha in before["files_sha256"].items():
        checked(ROOT / name, file_sha)
    require(not os.path.lexists("/proc/" + str(before["birth"]["pid"])), "predecessor PID is no longer absent")
    no_launch_records()
    now = time.monotonic_ns()
    require(now < deadline and not os.path.lexists(ROOT / "control/launch_hold.json")
            and not os.path.lexists(ROOT / "records/transport_lost.json"), "scope expired or held")
    lock = propose_site_lock(policy, ready, sha(ready_raw), report)
    emit("LIVE_SITE_READY_FOR_GPU_SIGNOFF", {"ready_sha256": sha(ready_raw), "ready": ready,
         "deploy_inputs_sha256": policy["deploy_sha"], "predecessor_exit_sha256": policy["predecessor_sha"],
         "candidate_site_lock_sha256": sha(encode(lock)), "candidate_site_lock": lock,
         "remaining_seconds": (deadline - now) // 10**9, "host_witness": witness,
         "controller": controller, "private_pid1": live, "gate": report["gate"],
         "broker_socket": [peer.st_dev, peer.st_ino], "authorization": "PENDING_USER"})


def main():
    command = argparse.ArgumentParser()
    command.add_argument("mode", choices=("enter", "inspect"))
    command.add_argument("prepare_sha256")
    args = command.parse_args()
    if args.mode == "enter":
        inside_enter(args.prepare_sha256)
    else:
        print(json.dumps(inside_inspect(args.prepare_sha256), sort_keys=True))


if __name__ == "__main__":
    main()
