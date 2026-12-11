#!/bin/bash
set -eu
set -o pipefail
export LC_ALL=C
gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1)
printf '%s\n' "$gpu"
test "$gpu" = '1, 00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void
exec python3 -I -B -S - <<'CL417_CPU_LIVE_PY'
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
    on_host_probe({'static_receipt_sha256': 'a626f184cdd8b8987db5158b991986de87d6146ea1b246ed15bf91e6f0895ea9', 'deploy_sha': '14991d55333331a1be972e3d625a32e53708acab6361d43d5c1a06125d6556a8', 'predecessor_sha': '2862d92236a47a421e56f92c64d25d9174fee3bfc95330e42afaeebfc5f1a62c', 'original_roles': {'control/start_shadow_r3.py': {'bytes': 5697, 'sha256': '7156a53f660213495e6df93c22108cdc637ba7be7ca326266ab8cd2c8d34b034'}, 'control/start_shared.py': {'bytes': 5914, 'sha256': 'ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310'}, 'control/shared_common.py': {'bytes': 2595, 'sha256': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a'}, 'control/host_evidence.py': {'bytes': 8074, 'sha256': '1dd935cd3d9e3f6b39d5e5957551bf25f59c4bfe6849be1e7da28bf2ab4ff6da'}, 'control/shadow_links.py': {'bytes': 8741, 'sha256': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f'}, 'control/shadow_proc.py': {'bytes': 4471, 'sha256': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916'}, 'control/observe_shared_r2.py': {'bytes': 7305, 'sha256': 'e760d6ae246d0d1b1ea172320adbee26d0b916f282c9462ed70ea544fede9b34'}, 'control/check_shared_r2.py': {'bytes': 11017, 'sha256': '0b476876699e1de9424d1721873bac9b0e9f5298c1c0cb6c1ba809efcddf3a32'}, 'control/exit_identity_r2.py': {'bytes': 4009, 'sha256': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4'}, 'control/supervise_private_scope.py': {'bytes': 26672, 'sha256': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b'}, 'control/shadow_proc_base.py': {'bytes': 7047, 'sha256': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861'}, 'control/identity_broker.py': {'bytes': 7864, 'sha256': '4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1'}, 'control/verify_deploy.py': {'bytes': 7816, 'sha256': '901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c'}, 'control/code_pins.json': {'bytes': 1270, 'sha256': '1d3bb1c2312f9ca05c5a90ec0b4218810becba1f441a7ad7fb948ac6556cc4f0'}, 'control/watcher/watch_shared.py': {'bytes': 24514, 'sha256': 'cbe5d5f14d85cb89d14a29d9ce31ab2d2bab48dc9ed87fa3e993d8044f1fa8fe'}, 'control/watcher/SCRIPT_SHA256.json': {'bytes': 142, 'sha256': '0d6d16c66a89c6d769f431901adce800729977049bd8146f8ce244a2a73acedc'}, 'control/watcher/scripts/00000000_04_00.0/cl417-ab-rehearsal-20261125-exit-r1/start_241.sh': {'bytes': 3568, 'sha256': '05f6940312203f27f25ad1ea181d51cdc92c2513f98f05ac2c899a0d75d9e9b6'}, 'control/shadow_sequence.sh': {'bytes': 459, 'sha256': 'b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec'}, 'fixtures/cl417-ab-pure-synthetic/train/0.h5': {'bytes': 12311325, 'sha256': '3ce473de1040f8c02c4465d31cef63b960ea44e5d1b238eacce2b1aa3428d985'}, 'fixtures/cl417-ab-pure-synthetic/train/file_list.pkl': {'bytes': 17037, 'sha256': '56f1c11007bbce9ba4263281097aaa94bd8e42ab98c1640c2297fe6f5abae13f'}, 'inputs/cache/cl417-ab-pure-synthetic/train/file_list.pkl': {'bytes': 17041, 'sha256': '8203c10c54bd413836072b52d2a0df2c32dd282ea2a233eefe3632da357f401f'}}, 'launch_roles': {'control/start_shadow_r3.py': '15a3bc6b7b5be8492f3100ad7e55f1aa7398244785ff8a9cd8a905a2aebe7a9d', 'control/start_shared.py': '938728be8cfec381a0bb9955a80b35fbb064d1f9e050bce8cf2f2996ab4549a0', 'control/shared_common.py': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a', 'control/host_evidence.py': '1dd935cd3d9e3f6b39d5e5957551bf25f59c4bfe6849be1e7da28bf2ab4ff6da', 'control/shadow_links.py': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f', 'control/shadow_proc.py': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916', 'control/observe_shared_r2.py': 'e760d6ae246d0d1b1ea172320adbee26d0b916f282c9462ed70ea544fede9b34', 'control/check_shared_r2.py': '0b476876699e1de9424d1721873bac9b0e9f5298c1c0cb6c1ba809efcddf3a32', 'control/exit_identity_r2.py': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4', 'control/supervise_private_scope.py': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b', 'control/shadow_proc_base.py': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861', 'control/identity_broker.py': '4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1'}, 'sequence': {'path': 'control/shadow_sequence.sh', 'sha256': 'b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec'}, 'launch_bundle': {'control/verify_deploy.py': '901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c', 'control/code_pins.json': '1d3bb1c2312f9ca05c5a90ec0b4218810becba1f441a7ad7fb948ac6556cc4f0', 'control/deploy_inputs.json': '14991d55333331a1be972e3d625a32e53708acab6361d43d5c1a06125d6556a8', 'control/watcher/watch_shared.py': 'cbe5d5f14d85cb89d14a29d9ce31ab2d2bab48dc9ed87fa3e993d8044f1fa8fe', 'control/watcher/SCRIPT_SHA256.json': '0d6d16c66a89c6d769f431901adce800729977049bd8146f8ce244a2a73acedc', 'control/watcher/scripts/00000000_04_00.0/cl417-ab-rehearsal-20261125-exit-r1/start_241.sh': '05f6940312203f27f25ad1ea181d51cdc92c2513f98f05ac2c899a0d75d9e9b6'}, 'prepare_scope': {'action': 'PREPARE_CPU_SCOPE', 'attempt_id': 'cl417-ab-rehearsal-20261125-exit-r1', 'prepare_seconds': 810, 'role_sha256': {'control/exit_identity_r2.py': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4', 'control/identity_broker.py': '4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1', 'control/shadow_links.py': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f', 'control/shadow_proc.py': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916', 'control/shadow_proc_base.py': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861', 'control/shared_common.py': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a', 'control/supervise_private_scope.py': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b'}, 'root': '/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r1', 'schema': 'cl417-scope-prepare-v1'}, 'candidate_files': {'start_shared.py': '938728be8cfec381a0bb9955a80b35fbb064d1f9e050bce8cf2f2996ab4549a0', 'start_shadow_r3.py': '15a3bc6b7b5be8492f3100ad7e55f1aa7398244785ff8a9cd8a905a2aebe7a9d', 'live_cpu_scope_241.py': '322b57db99c2b2b13ecb07b4fe4d051725fc04c5d1b7953c832b12aa28083517'}})

CL417_CPU_LIVE_PY
