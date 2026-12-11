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
    on_host_prepare({'static_receipt_sha256': 'a626f184cdd8b8987db5158b991986de87d6146ea1b246ed15bf91e6f0895ea9', 'deploy_sha': '14991d55333331a1be972e3d625a32e53708acab6361d43d5c1a06125d6556a8', 'predecessor_sha': '2862d92236a47a421e56f92c64d25d9174fee3bfc95330e42afaeebfc5f1a62c', 'original_roles': {'control/start_shadow_r3.py': {'bytes': 5697, 'sha256': '7156a53f660213495e6df93c22108cdc637ba7be7ca326266ab8cd2c8d34b034'}, 'control/start_shared.py': {'bytes': 5914, 'sha256': 'ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310'}, 'control/shared_common.py': {'bytes': 2595, 'sha256': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a'}, 'control/host_evidence.py': {'bytes': 8074, 'sha256': '1dd935cd3d9e3f6b39d5e5957551bf25f59c4bfe6849be1e7da28bf2ab4ff6da'}, 'control/shadow_links.py': {'bytes': 8741, 'sha256': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f'}, 'control/shadow_proc.py': {'bytes': 4471, 'sha256': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916'}, 'control/observe_shared_r2.py': {'bytes': 7305, 'sha256': 'e760d6ae246d0d1b1ea172320adbee26d0b916f282c9462ed70ea544fede9b34'}, 'control/check_shared_r2.py': {'bytes': 11017, 'sha256': '0b476876699e1de9424d1721873bac9b0e9f5298c1c0cb6c1ba809efcddf3a32'}, 'control/exit_identity_r2.py': {'bytes': 4009, 'sha256': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4'}, 'control/supervise_private_scope.py': {'bytes': 26672, 'sha256': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b'}, 'control/shadow_proc_base.py': {'bytes': 7047, 'sha256': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861'}, 'control/identity_broker.py': {'bytes': 7864, 'sha256': '4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1'}, 'control/verify_deploy.py': {'bytes': 7816, 'sha256': '901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c'}, 'control/code_pins.json': {'bytes': 1270, 'sha256': '1d3bb1c2312f9ca05c5a90ec0b4218810becba1f441a7ad7fb948ac6556cc4f0'}, 'control/watcher/watch_shared.py': {'bytes': 24514, 'sha256': 'cbe5d5f14d85cb89d14a29d9ce31ab2d2bab48dc9ed87fa3e993d8044f1fa8fe'}, 'control/watcher/SCRIPT_SHA256.json': {'bytes': 142, 'sha256': '0d6d16c66a89c6d769f431901adce800729977049bd8146f8ce244a2a73acedc'}, 'control/watcher/scripts/00000000_04_00.0/cl417-ab-rehearsal-20261125-exit-r1/start_241.sh': {'bytes': 3568, 'sha256': '05f6940312203f27f25ad1ea181d51cdc92c2513f98f05ac2c899a0d75d9e9b6'}, 'control/shadow_sequence.sh': {'bytes': 459, 'sha256': 'b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec'}, 'fixtures/cl417-ab-pure-synthetic/train/0.h5': {'bytes': 12311325, 'sha256': '3ce473de1040f8c02c4465d31cef63b960ea44e5d1b238eacce2b1aa3428d985'}, 'fixtures/cl417-ab-pure-synthetic/train/file_list.pkl': {'bytes': 17037, 'sha256': '56f1c11007bbce9ba4263281097aaa94bd8e42ab98c1640c2297fe6f5abae13f'}, 'inputs/cache/cl417-ab-pure-synthetic/train/file_list.pkl': {'bytes': 17041, 'sha256': '8203c10c54bd413836072b52d2a0df2c32dd282ea2a233eefe3632da357f401f'}}, 'launch_roles': {'control/start_shadow_r3.py': '15a3bc6b7b5be8492f3100ad7e55f1aa7398244785ff8a9cd8a905a2aebe7a9d', 'control/start_shared.py': '938728be8cfec381a0bb9955a80b35fbb064d1f9e050bce8cf2f2996ab4549a0', 'control/shared_common.py': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a', 'control/host_evidence.py': '1dd935cd3d9e3f6b39d5e5957551bf25f59c4bfe6849be1e7da28bf2ab4ff6da', 'control/shadow_links.py': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f', 'control/shadow_proc.py': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916', 'control/observe_shared_r2.py': 'e760d6ae246d0d1b1ea172320adbee26d0b916f282c9462ed70ea544fede9b34', 'control/check_shared_r2.py': '0b476876699e1de9424d1721873bac9b0e9f5298c1c0cb6c1ba809efcddf3a32', 'control/exit_identity_r2.py': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4', 'control/supervise_private_scope.py': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b', 'control/shadow_proc_base.py': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861', 'control/identity_broker.py': '4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1'}, 'sequence': {'path': 'control/shadow_sequence.sh', 'sha256': 'b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec'}, 'launch_bundle': {'control/verify_deploy.py': '901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c', 'control/code_pins.json': '1d3bb1c2312f9ca05c5a90ec0b4218810becba1f441a7ad7fb948ac6556cc4f0', 'control/deploy_inputs.json': '14991d55333331a1be972e3d625a32e53708acab6361d43d5c1a06125d6556a8', 'control/watcher/watch_shared.py': 'cbe5d5f14d85cb89d14a29d9ce31ab2d2bab48dc9ed87fa3e993d8044f1fa8fe', 'control/watcher/SCRIPT_SHA256.json': '0d6d16c66a89c6d769f431901adce800729977049bd8146f8ce244a2a73acedc', 'control/watcher/scripts/00000000_04_00.0/cl417-ab-rehearsal-20261125-exit-r1/start_241.sh': '05f6940312203f27f25ad1ea181d51cdc92c2513f98f05ac2c899a0d75d9e9b6'}, 'prepare_scope': {'action': 'PREPARE_CPU_SCOPE', 'attempt_id': 'cl417-ab-rehearsal-20261125-exit-r1', 'prepare_seconds': 810, 'role_sha256': {'control/exit_identity_r2.py': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4', 'control/identity_broker.py': '4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1', 'control/shadow_links.py': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f', 'control/shadow_proc.py': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916', 'control/shadow_proc_base.py': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861', 'control/shared_common.py': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a', 'control/supervise_private_scope.py': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b'}, 'root': '/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r1', 'schema': 'cl417-scope-prepare-v1'}, 'candidate_files': {'start_shared.py': '938728be8cfec381a0bb9955a80b35fbb064d1f9e050bce8cf2f2996ab4549a0', 'start_shadow_r3.py': '15a3bc6b7b5be8492f3100ad7e55f1aa7398244785ff8a9cd8a905a2aebe7a9d', 'live_cpu_scope_241.py': '322b57db99c2b2b13ecb07b4fe4d051725fc04c5d1b7953c832b12aa28083517'}}, {'start_shared.py': '1f8b08000000000002ff9d585b4fe348167ecfafa8ad7d18673738090468d0e4a1058c1a0d4dd8eef48c4608598e5d21b538b6c76503995efefb7ea72eb61342e85d24c0753bf7f39d53c5399fa4622f2c4bb1cc4b96645198b0249c319196c5aac716228959959632612153b2142c4c63fcb230cf8bec119bc3423025f2b0084b91acd82cabd2d8e79c77e432cf8a12ebf75854c28d63ec2be51284148b4b37bb08d522913337fcb7ca52f79d29f7953fc5ee532d2ac8548fb2e841d4b45435836c9150f541b5aa3f8975675e644b968725b16476e106c34ee76cf2f9f3e43af8fae9231bb39f66f378767c187d981f0e8f67f3a3f8e07828a2e368f4211e1e1f1e1c7f3816fbb3c3703e8cf06f348a0fa29359343b398cc28393d9e1c928fca9d3e9c4620eb38671a01630551c44d97299a55ef7b4c3f003435d619165296c572e0413cf610481e52c91e93d9bad4aa160ff58144caa2c81ed6276b32a1759aa6d4c24e0a21ccb63ad81170473998820e8fa85c08147e175fd27592e82345c0a8faf09e1e72bded534e4dc92a94fa9b29051399e1695e8b2bf8d1d97ac606956bacd52696e4e19fa2942a904fb2d4c2a71511459e1f1284cb354525c19e68e5421feac24c6560412d2d1cd72917abc98f12e45c902219788368b27686b66216f187bc323f60f361cec8fd83fd9b0d1c8c4940fb6fb87471e8e75fd85788ee5bd50a5a7b56adcbd4b8375b98d4f62399f8bc2ca4eb655791809c8f59d3b17f053062b7ae658b7c7b0401bf5020fa264343c0e74baac87067fd134c5b3883ccce46460c8dedb2046eb1c1f356f234a21caaa489b591b81cb50d63167d840d46d61a97798e4c62cf0e0a18703e95ca622ee3163bb9e89d2405ba2c79e0ae042900af28a579bd110bc7d10ab3b3647d8e083c994797c8d3887268e3c7d1b065ceb57b3a061cdc49adcfcd5c842b1ef50c6ff58dc574b80d78d5ef1dadbfc308e83d0ae7b1c2817145946ccca552ec6943e3bb6efed91bc7b269870c685af49915de71c54ee3c8b030a7a5812fa1f1151560312d4a8a97c27b85e20a168a16d548f567b7633c681616c679c3876d6d0d7d03ed6d46e390df89dc9ca45465e3500ebdf0b208f2a359420f480c734953f5532f63245df823ebb5d3f7fd2b15ee722d141be791c1e5450600f5a3e8a626f7f3424ef960bf50ccf12bcb89d24c42d2776fcaec7cc288c22e40b26f4ce36473a62f660c8ef7665b34e394684fb961e5b4ab50ccb6861638bc2b549691db4b9d4e1b94c756ca6a2e42dcc837e90859008a0fde0cd799fea4f5f8964de4f55ff7b4deb85b704ad6715bfbbad072dd1b78a3f6fceb1166154070dcc5ab906d47549688b13dd175995f3ae963628c573e98934ca62149b310f5524655b44b33b28449415ef58d56c6571268c20da9ebaa2cd644ae4ad500535134b8a3597f6365af9f2992232ce5c861bae6acb4ebbd2a8490ced24d5a45822f15da9b20cebf95d4a50e363e8f49d9c3823a2322b24f4a25607a1a21a6dc0db74227e2cd54350a9f01e606d8e76fd792104fb990d0f47fb27a393a3e3fd93a3770a652ca93d02d287d4b5682743f9589612806d5dbc14e889d2da90546bd0dfa07fdb2993b14e2dd3fed187d1c1e1e870a740e2596abb0a993b69ac0ce1632861ac44b8029811f8c7a5efba3b1f331ec6f4fd57960abf2aa33a0082442e6559c34d3d132841da2a8b3d508480d9abd7bb8ebd44ce5af70ea04c43f2e731db3ffc30d8a554d66a775161c8b0b32a0690a0a8454220e04607f0725a51959f0960013565da101ab3acc654dea815ae31935c0605feac904fa2d1c0eebbe5d46ef23bca2d2a786591257d13eef521342a7cb7e4b6473408a690fc7b69160b66e8304787ac046413795937572a2ac887af526943ba3a806c8fd4aac19e21d1634daf65fe75355ed4846c8dbb7ba79f5a9397baed0d0816e9636d5aea742a7254805959642915d6c6c23a209093f0008801ce1ea94f89ca1a01c224f15a1b1e7427d5d51799d6f4a39dd6bd4a8f3d12ee83960f205ca20a77df2f29b59cac25273943a6d4c725a8554d8a1269049dc73f4d3e5f58cc457f476ed182d7eb371fa79fcc3aef57aae8034e4fe90fdf9db96f889255a59208190a23423b858632613a20e1ea35e3930d8d35cfaea8558597ce27bf071fa7d38bcf37d3b1f18dcda4808aae6d8260d1da75b38a9a74d30fbbc8b0e06e3a20dd30bb7c404320e7ab20167992ade872d26b7205354a0444dba7bb617bc56c0f649a4337bbba5643f53dcbed7ea2201385f96f9bdf0d566ecbd7b32f973753d21b72ff30619327aa3fb03fc160140c06fea0cf7139796d344cf2be010ff44204012f358ac3fda4b176be33d86eafebbba3c92e6d0f1de4261808ad195c8faa51ba62b67105a3d02f042e99f251a0ad0f296452ed5097056b3dcf1690d8801747acfb166c108f771b1e134424478d12a7ecbba3fd52b70b661c98e28974f9bf3da0e919838df553844f3725b54bd31f091eb242db007591d39c608defeb3a9c6ad3dfbe1961a4cefa89bb975de161cf5b7ecb4a95ba376bde1edc25a22e2844f34730e1cb64321dd7f0f52a49d6f69e5fdc5c4dfeb08619af6bb82595ef76533b9b9c5f043797d75fb713dc400d0b515a2fdc953450e96e0537d5aca4570acc79ff7b4b635ba4373bd5be8b37cbd96118fa0a55aaf12f61a2ec55a9bee67a96680ff8d88ad6d32d010c3ead5b1eb6bcbaf8bd42ad1abd362e83eef0c63438b862dd6c7c55f277b0d137ca53b67ea7d357b5d3b56b1c4d961126616b74ec191009f9ee757791b6ce6cbb50bfbc381f931b5e7598a74dd3a8df1ab064fbbbd696e1fee0c5b8c5dd0256c19c4a1644d64f54d6bd3d9a98045fce27d7577fb0ff98d1f9e5978bb3e9e4cb1f864259ac9adcc486b95aa591d7a66b3158a6e857d6f74649a6c496bd7f67bfd04326729a0a3a351a06de5754e9a184aa964866f128528219fb26ca225cfd746ba0d1de442e851dbd37ced1d62bdf254969deb3de0f3f5c34f24ce95b0abd6d7dbbfef57af2fbb579b64128892230cf52948ed8708dec79796d1555c6684f766451d328eb9d5b13c8121245f18384b0f34d42fa4dd230b36f92cff64d12333dcb676305331b154da82a21b59a77691fc1e7dd726ae3fab3101507b2eda197c732b54a6e5844dcbcfa19c4efc2d4d1533c36ca0085c784c46f6646fb0792ca74dc12e0fce2b7eb6f57573dabddb8a5cf18bf3d0d8bb4b00c9f3dd4cec1b0d7ba66ed316f0b6c62bac9ba2eebb3a1384146a3e6440faf5d1412146c098f3b36b626f39bd9cd73ed80a3031cb97641f5963230c060727d767975f9717a39b9c6f05fdf908ce7dcbeabd2cd887993afba2cf6da6e991aa52f9e73ea8a8c3b9fa3d34dee820e067437d5ccf52515fbbabe7be0dd80f2f7c230b0fa6eab0a3dc374ed7177a0bbc35d161c638fc071b6dfe974b0d909462b3c08e835989ea1b7e4e04af984869e7930eeae99ec57b1b236ab8d3785eef6b36935b618ce919df3afd3c90dda372c53e7f65f6dda0dbb801a0000', 'start_shadow_r3.py': '1f8b08000000000002ffa5586d4fe33a16fede5fe1653f245d9594021d28122bcd32d5bde8ce00a2e8de5d55c87212a7f5903ab9b60b7447f3dff71cdb49da14b2ac1669a6897d6c9f97e79ce738070707778a1f2685d4eb556944210997466d48562862969c948a974cf1141ec433339c5c7d3d1d9d11bd6469f142245b715db28447070707bd9e5895853284a905acd1bc7a5f32bdcc455cbd16ba97a962454a667098f8e13b78ad44d45a969bea4517c91337f59b61cdf346f77ad73737d37b3afbf533b924c1e4e4fcecf83ce6e749c69393f3113b8ae3c9643c66e747f1c9388be3a34fa7e9289bf0a3f1519ca0d871763c997c62f1e9f874c28e82ded5edb76fb737d57e7196c667e3e43c1b8fcee2ec537a7236e2c959727a9e8ecec62767e767fc381eb36c94c0cfe9697a924ce2249e8c13763289c7935316f4a6ff7cb8ff4cef6fbf4e67b0e18f005c6d54910fc10e65a8f323552751b90906647f165cdf9eb283342956ab42dab91ed9fdab45978536943f8b944b08d1de3678722ee4937e7baa5445d2bd7f116bae9eb9d793aae3d646c992274fefcef2576128ea6684d954d3ef9ea5d7259c2534a71e89542745c9df579dc64cb7a7ebd362553c7185b33f7bbd5eca33627545358b9c87aa28cc8038170fc813df0c10f1fd0bab1de21642e966e7b87726244f8347bf0cc4fb565064b5502a165c1b10a906f82b4b0c8d37866b18c52d07643c3a267f23a3a3e3d37e9ffce5128fbca8fda118d84e7e67f99a4f952a5498053e095163928a2ce34a5f901f70fccfc029a0b8592b6915f656423a67b9582c8dd7352f5c80068495e0b46796d3c650d01fa5222c00d2a04698a36100b85af1a159ead79761924339a0fcb52cf45af1218b3da4833e810a62e529cd44ce29ed478aeb227fe6a1b50eb72643d295101dd6070993851409cb9b12e5fde10a98e27fae058c7a572c790ef8216f1cdb4ea7ca74b7a2d6591b251273f9a0d6dcaaef370423256ce88585b6b686d6783f86052becc30fd5e2df9cfc7d2bcc1fb3af8a8c87a86a9b86baba0a1b8131c7e34f61ad3a4b1dc4c27e3f5af2578742e7fea6ce7569b177b6c719b1151c09a250622124cbbd32ce8fe8672ce111fc4f117ee83eaf56df0922f2b6b2c81d0481c0f13a95de81a7dd400b60a34b2b320ff02578acdc113aca8816dc600944960afb03201e1ce16b91862ec1425c360f5026781c10f706d3c163bfcb292faa908b0a6db818a3cd92a4584be3dd50d5a852a4f459f01750144ec78060c18514c20a35d43ccf86520f41aa89e5de52ac0456b39a6da164cc035cf48827ef9f552df0f559514b04382f61699769904b875097b51160219329a9e252f3ffddf517624fd942a1dd301632c55575487c29865385347ca118b61790d93e4ea5901a84fdb27980658c3a006f47929b10256dbcb6b9140d87f1f9bb94f9882beae6608757f6d7b68bc0e36e8a74c201569539e08ad89a4eb68cb5a559b7f3d50d5eda4a7df121deb1dd58f5060758ed2308f10a32fba72ff50917a5d9e625bff1775dc82de2d9a3ab0096162ad543ef8c1cf08240dd447625e44d1da2b6441dae1abca1d70312da807a25123ca6563ddc06ebce640dd3bd998afd0bd59c69337827ae0e78bb27b70f1c74e6c6a00d8cf7bb8eee1ad1285c8746684b15aeb3869786b770cbe00d1f825623481ec9d51b6e52c5779e20ca76e672b696c9d2669c72a5746bd228263576cef4859964f9a60f478088afd7dfae1fa65fe8dd747a7f750f0ff77757d846dd4f3f7ff957f3f02107601a201962994c9961a4511c3d2264953ede01310707f1ff07c7e0d7142cd60816ec31f771dc967803c74e8d3698aa51e474be3dd042ee07b119fc727b330dba11d9e9e4182807f0b391c0c4462464cb3092e4b6256b579fcc223287faf4ccb1948475a16ed6422948f9f07b11e3bf08890674ed1203b0adb009f0ae6e54eea86e95128d13b175d2752ce695c0a327989dd4c861826e13227afc070e5cbcc596f8f2686dc72767b7b76b05a40d3f920377ff6cd3049036b62f516e495187edeeb14ac524e877066a2d5da81aa57077b885b0d4a6c621a60670dd5676f87871f95c532a7fe5c9dab2288c0ae84256d0eb7ab2ac29e2198fb5168681bdacd35f6f670f14789bfe7e3dfde3bfc16def0656fdedecf6c7f5c3cd7436c35d714368ee76abd38b301230426d93d2ff1f377db8befa6dd6b92d60fd0995dd763ac003bc32071f582c3837b8107a6f61f717e2edac9ebfd8d1ebfd2b963fb7ee71debc6d2d98e15df7c21a34be46a37c646b743fcadd2da1c239f2048e44337a3dbb9ffe125a5970c00a32ce5e2eaa0189fd24da33da1e851e16c75cc36bfbdd2e703a7d48cd191553152fa0beed02f96b92af35a45cc3524c6ec277b223cbd9c2f52cf8e492ad65fbb2c853572cb60a77434f50baaab2fd11cd7137549ae5b62d2139b25b5df1fe4aeeb085b5b7152c1b8e8bd0acaaa7b5dd38f95e80a69e7e80906c0b8c6b2c01fb5ba5fb50c6d17ae070b9881c6729912ef8db971edbedcddffbb602109e07ffb0cb3d4e7630e0368e2cf6e16e99ac15dec4bba3892abb6263ed8c85324bbc20422d6672d174a1eedb405bbd7613edbf1bac989061fdfd43697b95aebef3459fd5628da5e8cece78183bb188a529657e3e0cd04208b9d994fc123f0e74881e1e22160f3d1d0c6a1e7357f0ae75d55db1732d2cc026dc6f617f7013edb58760374e76b1bfdcfa7a8292914b6bfb585d54e1383fb27d6185515fcc5f130e9d60f81bdfd8680dc8edcc3f3c804bfc6313cd3e81b8c1a24615bd8172062d0bd4a6d9c3ed5d8557df5790ad0fb9509c6065fd29681f99d62a688b701079e932a014e34c295ee97a00416ac729c51b6533e9947188e8fd071943f71841160000', 'live_cpu_scope_241.py': '1f8b08000000000002ffad3c6953e3c892dff9155aedc686fcc6270dd333ec7823687037ec30368b817e1d3caf4296cab60659d2aa6483a797ffbe9959874a87697ade10d120d59195959577a5dab6edb3ebbb4e12473b6b9d6ce2dc62f1964549ca2c2f0eac246656146e99c5c39c5919f382b9e73fb6ad7992af2cce522ff3720653bd34cd922d0bbab66d1f84eb34c972cbcb96d0cf997a5ffe11a6ea79e5f15514ced5ebef3c89d573c20f1659b2b6522fc721966cbe86d7b675bdc9d875c2c3677c553332bd44b689d39d7ae189ffc872fd967bc5f3660ee8fa8c73ddb2d38f79b86607073793c9ad35a4551dbbb74ad6ac97aff8f353cf8f8e06ef5df69c261c70e9797397afbc20911d1d6fdec9d88ac1bebda873d83ffc7130383ceeb0e730ef6403bb75703fba995e4ec6009a56e859b69fc47996443d24b39b1dd907e3d3df46b2bf1b7b80ccdde539bc0ffaf0f373ffe0623245ccec983df10896e32cdbb2ac737834b00f3e5ddf6117fce9bc63f377fed18f5ee7bdd7f73b3f0efca34e9fbdf73a8bc54fef82a3773f7bc73fc1840f77539cd0973f27fda3937ebfdb878ed3292261f7d671de63db44ee7e138779e6fdee7adb43770bf347e37b57928a66fc003380817aeb300e1749b664eff095eb79fe6670f8937d70fd0526e8b938691ec6bd7497af92d83e984eee6ece4626c8902791978749dccb3dfee88e5ce444d7f37d96e65eec3377db7707fd1e4f3699cf7a7771788b8b05cc7befbf3f3a729f92ec91652e7094bfb20f2e8e0dea2fc2e71cce9117c797c26b87efe27cc5f2d0ef01da805abfbb3ac699eed5e5f857637a18a79b1c267bfe8abd09c487cf37a7d744d80dcf68d7f3a7cc4b61d377d70d4cc137291c6fc8999b66e11664cde53ec86637dd01116f46d7a737a38659698692a9c6a270d90737a3d3f32fc6d88cf9491600ea624e04f441a2eee4f0f1c4bd3abd1b9f5dc01447031662ee456250dbc013d4831b81c0e91e053ff236b1bf7257a04d92c542761f58e68f1eebe5395ba7b90bb29ae5a04caaab3ce101b2ac97b188799cf5d6cf20511310a9abd32f84274d4481cc6036d008e6ea269051377b87ad2d906ef7f6663442de7704b7b5353bb60bb6033226bcf71bcbbd73a03eb36b5d539fc55e162663965736c5f3cca9f298dd6a97da05f3545b01e1250b54abd417ad161cf7e47674763b3a77e1e983c0bda499ba9caf70c7a5363f09d873436bbc0897d573903fc51ec11c803234b71d243e2fbd7bb9f72d306f145e498dbf069846bd11da6b0addcf259f1d57a95619b87e0676fa130bac7734efd5317c9d3cca91eefcf04f2c5202f00e387e7c7f797e79ea9e8fee2fcf14ef046cdb8bb761107ab069c2a868e96cb6eb4a139aafe997a97b7d7a7b2121800ea3412cf77b51d0e5499734a16e4b3dce9f02fdbacc924daadf62e80b81d0c48d359dd003938c8b8760a6690abecf37bc97fa2120727010b00558feffdd8419731270498011405db44e084eb8b0e2047c89c7130d16943067d6bd176dd828cb92cc91132428d0104ee63dc9f91903898d959bd285cec3e31fa9bfbb62cf41b8643c77d45416a39439c9fcf7f26c07f55737d8ac538e9d6d188887e37adc0fc3e16db66120e3e072b88f6cc7d5bbf0a9928c0f1dbb8d1b3fb15b2d64fd7fc476ab2b97d22bafc3dc615b16e76d6b8b3b930880b1887373f9af368db24f2c39daa6e1f04e7f5faa8880f659441bbe122f9ada206aec19b8c549c91b5b7bcfe17ab31e0eac5f7eb10efb72719e0373e0806e844e17202b68228e8a3a401926d19639a0e1423f178b5843318bfc4e9cd89dba97d39bd12718d5e5b9bb868db74a4c220662df260c703a3a4a45631c85f123360f8c461efec1ac5f860af532d7d99b780e3e7000ae6b1e2e609f27960da4473d8c98b5c4f2c0b42bb13fb0aeb1636773bb6579dc4213173183e1140f61731789e7c85501e6401115c405dcd44052140498f960faf6d116381088bbef20ca94561c8d2428e0dad38b536b1df235eab8c6fd49bc61aa44f12943eb0efea65ccd1413e350d1e588f357cf568e012cbc28040b0e01c62607b56f89765b20b080c384304090572c096f13f7f3cd647cf5c5fa3ff176061ecdad7a19fdfdec4a3d8f271f27575793cf6dab9f1cf5fbc6a141f72220a80ba4c4933c38c09479ebe2e0c47b97b64d14acf69068384533c20577cf77547f18b13871243d03a0900f12bdabec4a1383b03ebfbc01eb3eb9d1fbbb393777ab362540e6d9eea4beba5e4892318cbd282a0ff4a384b3eac0320b2ab6510c1a27aef4e1a49be6c8c307ffdec2f8c40a634bbb8b26fb0bde203dccbb42214020c473ae7c1d9c0d9ac6a6d6305e5a62a18af8d128a5a5771c5c4417092c58d6503914ab5163a3e2d9a752ea6aa44f4d887731ccfa77e0a6fee161456148e0019cc806300b2cf081bdc8ca9324b236b1b7f54208d14029d046083753c4782eb7952269e32044c7863b691285feae2262229aed2e19c4483c479a382456140e52a8ceb113b620dac52bd3efa01b2bb8231c0bce109c270afc8370b16019b7cb64a330749f4cd339e2e2344a10bdac8f2b6b0a3fdcca12206ec889c6be1727718854a35d3cc5e8fc965080ad4010196660cd604b8e7d76777eeade5f4e2f3f5c8d944763133eb6ad48519a209d9fe629db240c2ade07a6442c3a75892359058955833c481e04bfd4073e24b31b251ef428c9aa055de9c615e35d72f755a4234efec1967d309c8529452fe07ed8b3569da343ffc1466ada33dc8c8a235ada88623ffe656200eecc9dde9ede5e9ee19f4fa373bbc1a48a697300eb026d68a24c8460da843c3188a76316f5320cebd63d35b44566cecdd9b360842c4c9d569505049de4de9001717685fb50b740940723b7e01441ec475a469127c9c2252a37173bb83deb82a25e6bbd64aa3449f832a8075b1154bdcf7739c2695a1b769c2c7071a70883039646c9ce15118b8e52652bc0b65bcd1ebbfa71342380e0070c135149e662924803333b08e25b3627e94328cf2a9a06892eb50d651c5c2f5b6e9d882d3d7fe7a2a7c471af2cc5d5e45aff6a9db385b789722daf5e6c6180ae528560edd87f5841423202abfe0e56c5ca57cc22d542e1099e2fe690bac2d2acd1b43f50120436d9e96c620ad63b1bce2892e8747c08edc12c6ee5db0a6c955d04c8ad993e229ef9782c3a2231e8b30ebac0812c0ee0cc3a9d2ce9ccc318a3109842bf5aad92016b5b391083e508ce24489dad20ac5043b9354e62c3db7b7561b10a19b2c26b60117f7d3edfad110f5be15782b0772d21a4a5874e07022915cd89867c9d2eb80ef0f86add10649686c19398a968a94ec47834e82a4f47255afedce128b997299eb700295226281930bf925d91226cab5e931548e1832f530a95f72e0a74d3c70b33c56fe5f209b9e1c0ec5f6de44e08b474c6ef047f212dafcedcd3ab2bec3ac3d78bc96f237829085b3f9046cb07f371fa1e2377d268e108da747ae19e4dc663f03b815e30b26a372b036011bbf5a2e905c1a28c3a916a6acb0dbab8c2d5e095907817f39b591a865c7f4196bb24c6fb40bfa7b543b629714e1615d39deee1d180927ce857c639a915add74a3a11962b7b9591b7837044a16eba9aa4b05ab5e622891b73b196182394081e7e412d0a6dd18cd8eaf87b5c3d44e15cfdfdf1c836480740296cd8e3da4a95a43ddbabf1af0e4dd1ce6d59bf048c1c65386634d3a85b9cc227adfaed341810fe2ad23cd27f05346b6f1a7fe3593ec2768c0e787bd993cb12649509008c0d3132e42148a4b42be05b131e656405a51f701ab829b4c157f46b2d1480a0ab4230f28074930a087043b18aa12d13d7b25fbf072db4143546d8a7666a489e5ddc387506d018b78d2844e4cb842683189f434cb527f410184afe4f62172db62bef0d64000272e3edc88fd559a58628a5ccf015493af85620a8d2db3ae2aa0e90971cf5c44f635889771c4810d20498bd035ea25b0d6bce586cc9fd294f1e6598543468a213ba9eec82cf95ac6118e70ef9845dbc8a5cb16747eaa906c5a788a414df4b69d30236c6d4024203004243cfa65489f47321340ac2006f7d680cf8abf53045ec8952e216a12c3d69b94749e0eefa111c29071966d84fdeabac48e1016162a98a4bc1934506a8d0bb7a5e4b3147ea8af4944c52aa5d946ea394935d409427dcd610c4004a6d52b87275793f723f5fde8e47d3a97b33faefbbd1f416b4cad702b0f0e605993594d75df082881a0a313707307b107fa80d9dbd750de1716b3c2b6965126e616244fc44e7e8b44ab9e6b72e558a4d8a25d59e8c2065f622288d56ff99f95b47bae5b5f0a05d26acce0c5110e0026d300a34d33122d946c9511931b268d1a3e161bc48ecb66011d04e437b932f3a3f35e7e1b2e409c55326d528810a6a2f8dc21c4c175371f722f2965c58b56ad2ecec6a32fafbe86c5f5291663624d40af41726fe8b0091ef7d5d042f6fdd01feacc38053ceb6bb006fd18b2227b3ff07222288974ffec17f70fe11fcd0fa37e1d514dbc4eb8cee6fdfcae32d82924e17e701547390726d5ab97c5695be728629820d5333e5cc418b8a20eff25c99124a16ade7e172936c54a04e6964d2a20f7828a451e80194099d1ff827f82ececdb12dd8e9a0f5d0a7a402ae068fb33a1a02aac6848146f331c6958127407e0da945c82222ba84036bc8f5cb16c9b63a601d01d3621cd9164441c06859ff8995176dbcac05850dee8046c02ed1feab0d3ef689da91225e9a8474e922803d1ccdccbdc069a0770ebf85e6a521c70a53bb5dcd22d8207cb884c6f5459eed9665e162e7d28a609731fa3752b4cadfd077de3f58f9268d2899d71416518c594aeecaf0ab55924cbce3c195849353f35e60c44379ab82b4d46ed066a6ae06c88df102b3124967deaa3e4cc99f6eda4625e893d9966af3fa59d60594b22ba6bb62ecb0ba9bb2db1584be87aea1405c660dd1c635677fe5ad0941b77b685af06cf5d1235b92980c34df4a89b165405e610c239d8ae91771498e59691addd259e624270fd6f5e610aff8a04211293eac961668c5c031f9d318c6d0c4826825fd2975947054cbce317bc68b7aeb23b819e324ff88874b97b1553f1d17d6eeb33d1a4f46e35bfb35cfbe7ab96b7bc576f1694eb9dc6dc8c3b9c829209d644d8d250c7cf9f68b502808872108b8582e38d80192ced134020642961dfe0502261d294c3802d171fb274d46b674101a811f30b4b49bb31ddf2f0fe2c49b340b752806125aa0ca55d2af90595a187371dc35c25611df612b9553751b2e6b5457082e8cc882392246501dfb6e242e8e6b9182a310c1900922a4b66536847142131dc24a0fd16fd85f11b78b6383236ad726d21c089aa1e78554a38caea413b4294aa98b50687af816965add8731c6c52e251c9c4aca56a586cb4e35f64beca8c471d8ccd186df3db9bb1ddda036f82f9dfb11732b2e2326681ef66769a677d7188e814305fe1a2f670ded4ec7885d3ad2532d309eb5cafb853f187f7ff78e31fa2b5dca18b7e722607c336d62112d866891cc248ae925c6bc87da1e07c9600f9e44e2270d293f0bbe1ffe8959aeb269611ce6af421eec071bf397ea6599790da84a22c41243da8228208060803267a88478ea6199cdac1e65f307427b66fd8b9e25520561e06e43f624cdfa1e6a882b363c7481568a68b56a45173ab38213db16665d50c349edac11b4bf9d4fa85642cab446e2db6fcb2048dc555584b963c9c42e91a3850c4cb71cb290d8426258547fa5f30bfed2aa5c9c2183f8a20aaa745556da174ed3c416a3e55523791d8a2ca2a7a27e8c0cee26c5cc817376858561784bec5e5f9ebbf797a3cfc3e683dc17611a1054140e9086afd3e73b80dd5e9efd3add0b2e0ffd47aeaf3ee759182c19865358e9dd85df58d5bb6a32b53d59f38994a78470ebc1fe40d3ed99d04125aa0bc85d5a1bac8ebfc9b038c311e93561658041e759f2c8f0aac08a9278094f790846305f816fe14721c33bb1c42a4a6a6da3f8e4cf612caf9a9774832bd02e3c1f6cc542bc5a297931a98b45b976cbb4b12926356b4269e840c53a208743bcc22f24900f63b05982f386fe12cbd5a2059ef810feb5099fe1032dab8c987a4103f6868b1d81c003f6a3e747b52886bade778953f6dc1044e1b9a144baba3e59e73689d7e41f34176de16999d11348d25f7781633708220c7e8328dacd0228577aa308dafb04ef15304af45eca9e0d0793bbf670d7a2e09d3e4200fa7690be9ded40565de7585d689f5e8313710f91c5f402acf339deceb857a71f5c4cd354c31855fe4d91347e0581a5dfaa3a44977063b1c349c99140998a42f05b8c1cdee1f14ffd0a78f45836c2ac0b15b9961591f1b6a813076d8006dfc898e9a66af675bec1c23e4acdd6f36c5204c598da5424170cfe4af486073c16f405830053cf48b741bf7bd43d3aece2671dd8236a74b087ea7de98a85e854abb12956312cfbc95e938f342ed998937da667cf2ac95c7c81e26a1e8ef97ec6b67459891ea2eb4cf6ee83ca8f5dbe0e4d295485cad80c6097e9c6dd08927cbabe930df36001ef1feea62f8d75488458087ef45238a158988da752fd26a238de425dbc2d1dab53cca52a8f3abb54cb3d66df059f60c21e7c338b3d18fcfc5d405093eee5635968532523deba12472947b99c8b9717018662adfa7e4604d03875df1d42150e5ec487f1123ff941279441c80aee1d6a8e12372a30cdc3748455dc872573562ec7d3555efb2fc3f09b0818500b4cdeb2adeab5cc9317e766e553ed46687fe953f5a6064109f09886c7a81cbf90e86a0a3858657ed8170ecb0aa0bf72c546fe736dfa2f02b29115c2113c622c75fadd432320736b75cc02ee6b21dbaeb81bd2494671aa86dda024197d4047c9c68a8211c148a5baad1617285e098301288718bcb85951455e526b3a5094c5755797bf5d52166d34ba39436b77737d66ef839f671e44b458754f9f9b08104a4b0ba943d594910327e01391f60254df8a091542f56de66562ed36cb1478787dc32767b35af52b9e144a7e1ee6bba662492568d6f08d22583adf328741bfe451b7dfd7ff80eb1428baa50fc0293fec5b520f5a115be4f252625b7cc06aab6882bcf93745136a97ae9824fc739de7da9f61a8547e2adf4a247744b91ffaf9f330cb5772fb85f901b0623938ddd84bf90a0b3df7bb7cedba4925ff4054d5ca6f39640830308e0439dd448068d5b8340e951981372f26516c068874a00b933702d341724123bab1418cf1412da61a41ce84174ba240d8cb869a1889e120934a5594773b105aaf58b804fa15ffb9b690ec2fcd273a0c66e5fe22f3518c79578747ed87261a85c6abe9ac226f6328430a8f2afdb565e8ea12af6ff4e703581f2300619a4904765446601c4f9be8da569baa596ed9de36b9de48fe40a0039a9798132c9b172f7576052fa8f1dab15e84250a1ca96452a61c8d831499c7a2de949c13f11833f9201375585898c8a6a75a8d38a52fc9f5edf8e8bd8176f022fecf17adc93ca72d1c06742664d16b90901e2d3e5e4785e52019103ab83f43a3eb7c743fbebbba02b27a297e7cea8a0f6de457669875528fa063a16f383836f3bfd73797f7a7b723777a36b91eb96717a3b35fdd9bd3cf547691f9e05021325d1112fa54fd080154007054977813cd2ccb8c66787b29cb720596aab8522c60e4dab1585ce86cf272ac85077e4af1b9804ce01a9ad8c0a5d570a321d30d2a593fabba17a2d70c975ecb9e4a611393649a6fb63f97572fbc67b95eb3b82d98891c2af4d5aee9de0aa14bb546585182a0beaafbb49712c2e22202f12d817d503a821c4e909019a8eb8747b69ba9522691dc16a5673631301ca2dd9ad55c7d7d9cb93c4e1535549298df91d632ab2153460673afe5eef2fa1c75d4fb9356e2fc04894416aefc81e27472f6ab834bbff68da2f1e591825d541baa96caf78aaa59d620aa25f67e5aa3e88b943104457c37d4e49b7d231157920199907ba5344d0c81e34f40c4220fb0941f73d112e5039e33589bbded53997d5f48ec8d9c2b1fc988b52a4140a3995423cdcf653e4dc6a3bac3ad46e64f09256bddc222aa9b3d31ff41e858fcdd2cee0a1211b1f8ce4788a94e07eb1df6503ff67e4fe6f8af9b3696757f33d07f0d2c98cf35dd3912956b5913f55f5a58c6e4862f7744c0a91263c85fcdfbfce6773b6540dfbefea95cdfe8b317beadf2005ae5ef6bc8c720f950497d3ac4fc1bdf7bc55403d310a254b07c322294fd95abcdaa6e9544f27fc17863016c45788a183302e74e42d2f5b1ec39a5f21520c18a454a2d90fe187e3b73ae72f3222e2fdf0f0b27820a37a71011bb14b8ba1f2737ee27fcfeecf2d378f2f1a37026caf9b52a50d1af1238063b7e4f9d63fb9fcdc019da4e93a3315d851dc45e0d136024fe31c1666ced8531e6ad8ab49da379a5832cd6b27a3d6bd0ffdbdf7e96178e2aba80a1ca7536112dae9e4e2cd30957e6011dfc01a2424eb9b06827150367021456c4155604cb14941d2243a95ed05062967a93af2018f983f27998abbd1e8dcf2fc79fdcbbe9e8c67ed1b588b06925f47eb25e23370ff57f17d53dcd961b4ccd5fe35b26e5498eeb7a4180a5a934c0b1d188021bf9ab04ff9b88a1a3bff8d05e74ebb5e99502621d5760acaa66104e38474976b8a021ddb57455e59ac64762667d060d2daf2345a454c354fb0f1b2a450f4d606aff6703d217b073c929755d42ce7591daae2bf113a43ff87f6c39a90ff64b0000'})

CL417_CPU_LIVE_PY
