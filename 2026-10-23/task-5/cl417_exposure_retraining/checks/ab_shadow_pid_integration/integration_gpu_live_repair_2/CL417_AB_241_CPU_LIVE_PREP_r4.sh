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
                    BASE + "/isolation/task_E_read_acceptance_v0_10/runtime")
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
        mode = Path(path).lstat()
        if stat.S_ISLNK(mode.st_mode):
            dest = os.readlink(path)
            require(dest in {"/usr" + path, "usr" + path, "usr/lib", "/usr/lib", "usr/lib64", "/usr/lib64"},
                    "system path alias outside projected /usr")
            legacy[path] = dest
        else:
            require(stat.S_ISDIR(mode.st_mode) and mode.st_uid == 0, "unexpected system path " + path)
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
    for path in ("/", str(ROOT / "records"), str(ROOT / "mx_shadow")):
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
    proof = {path: mount_operand(path) for path in readonly + ("/", str(ROOT / "records"), str(ROOT / "mx_shadow"))}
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
    on_host_prepare({'static_receipt_sha256': 'a626f184cdd8b8987db5158b991986de87d6146ea1b246ed15bf91e6f0895ea9', 'deploy_sha': '14991d55333331a1be972e3d625a32e53708acab6361d43d5c1a06125d6556a8', 'predecessor_sha': '2862d92236a47a421e56f92c64d25d9174fee3bfc95330e42afaeebfc5f1a62c', 'original_roles': {'control/start_shadow_r3.py': {'bytes': 5697, 'sha256': '7156a53f660213495e6df93c22108cdc637ba7be7ca326266ab8cd2c8d34b034'}, 'control/start_shared.py': {'bytes': 5914, 'sha256': 'ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310'}, 'control/shared_common.py': {'bytes': 2595, 'sha256': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a'}, 'control/host_evidence.py': {'bytes': 8074, 'sha256': '1dd935cd3d9e3f6b39d5e5957551bf25f59c4bfe6849be1e7da28bf2ab4ff6da'}, 'control/shadow_links.py': {'bytes': 8741, 'sha256': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f'}, 'control/shadow_proc.py': {'bytes': 4471, 'sha256': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916'}, 'control/observe_shared_r2.py': {'bytes': 7305, 'sha256': 'e760d6ae246d0d1b1ea172320adbee26d0b916f282c9462ed70ea544fede9b34'}, 'control/check_shared_r2.py': {'bytes': 11017, 'sha256': '0b476876699e1de9424d1721873bac9b0e9f5298c1c0cb6c1ba809efcddf3a32'}, 'control/exit_identity_r2.py': {'bytes': 4009, 'sha256': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4'}, 'control/supervise_private_scope.py': {'bytes': 26672, 'sha256': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b'}, 'control/shadow_proc_base.py': {'bytes': 7047, 'sha256': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861'}, 'control/identity_broker.py': {'bytes': 7864, 'sha256': '4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1'}, 'control/verify_deploy.py': {'bytes': 7816, 'sha256': '901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c'}, 'control/code_pins.json': {'bytes': 1270, 'sha256': '1d3bb1c2312f9ca05c5a90ec0b4218810becba1f441a7ad7fb948ac6556cc4f0'}, 'control/watcher/watch_shared.py': {'bytes': 24514, 'sha256': 'cbe5d5f14d85cb89d14a29d9ce31ab2d2bab48dc9ed87fa3e993d8044f1fa8fe'}, 'control/watcher/SCRIPT_SHA256.json': {'bytes': 142, 'sha256': '0d6d16c66a89c6d769f431901adce800729977049bd8146f8ce244a2a73acedc'}, 'control/watcher/scripts/00000000_04_00.0/cl417-ab-rehearsal-20261125-exit-r1/start_241.sh': {'bytes': 3568, 'sha256': '05f6940312203f27f25ad1ea181d51cdc92c2513f98f05ac2c899a0d75d9e9b6'}, 'control/shadow_sequence.sh': {'bytes': 459, 'sha256': 'b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec'}, 'fixtures/cl417-ab-pure-synthetic/train/0.h5': {'bytes': 12311325, 'sha256': '3ce473de1040f8c02c4465d31cef63b960ea44e5d1b238eacce2b1aa3428d985'}, 'fixtures/cl417-ab-pure-synthetic/train/file_list.pkl': {'bytes': 17037, 'sha256': '56f1c11007bbce9ba4263281097aaa94bd8e42ab98c1640c2297fe6f5abae13f'}, 'inputs/cache/cl417-ab-pure-synthetic/train/file_list.pkl': {'bytes': 17041, 'sha256': '8203c10c54bd413836072b52d2a0df2c32dd282ea2a233eefe3632da357f401f'}}, 'launch_roles': {'control/start_shadow_r3.py': '15a3bc6b7b5be8492f3100ad7e55f1aa7398244785ff8a9cd8a905a2aebe7a9d', 'control/start_shared.py': '938728be8cfec381a0bb9955a80b35fbb064d1f9e050bce8cf2f2996ab4549a0', 'control/shared_common.py': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a', 'control/host_evidence.py': '1dd935cd3d9e3f6b39d5e5957551bf25f59c4bfe6849be1e7da28bf2ab4ff6da', 'control/shadow_links.py': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f', 'control/shadow_proc.py': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916', 'control/observe_shared_r2.py': 'e760d6ae246d0d1b1ea172320adbee26d0b916f282c9462ed70ea544fede9b34', 'control/check_shared_r2.py': '0b476876699e1de9424d1721873bac9b0e9f5298c1c0cb6c1ba809efcddf3a32', 'control/exit_identity_r2.py': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4', 'control/supervise_private_scope.py': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b', 'control/shadow_proc_base.py': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861', 'control/identity_broker.py': '4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1'}, 'sequence': {'path': 'control/shadow_sequence.sh', 'sha256': 'b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec'}, 'launch_bundle': {'control/verify_deploy.py': '901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c', 'control/code_pins.json': '1d3bb1c2312f9ca05c5a90ec0b4218810becba1f441a7ad7fb948ac6556cc4f0', 'control/deploy_inputs.json': '14991d55333331a1be972e3d625a32e53708acab6361d43d5c1a06125d6556a8', 'control/watcher/watch_shared.py': 'cbe5d5f14d85cb89d14a29d9ce31ab2d2bab48dc9ed87fa3e993d8044f1fa8fe', 'control/watcher/SCRIPT_SHA256.json': '0d6d16c66a89c6d769f431901adce800729977049bd8146f8ce244a2a73acedc', 'control/watcher/scripts/00000000_04_00.0/cl417-ab-rehearsal-20261125-exit-r1/start_241.sh': '05f6940312203f27f25ad1ea181d51cdc92c2513f98f05ac2c899a0d75d9e9b6'}, 'prepare_scope': {'action': 'PREPARE_CPU_SCOPE', 'attempt_id': 'cl417-ab-rehearsal-20261125-exit-r1', 'prepare_seconds': 810, 'role_sha256': {'control/exit_identity_r2.py': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4', 'control/identity_broker.py': '4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1', 'control/shadow_links.py': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f', 'control/shadow_proc.py': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916', 'control/shadow_proc_base.py': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861', 'control/shared_common.py': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a', 'control/supervise_private_scope.py': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b'}, 'root': '/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r1', 'schema': 'cl417-scope-prepare-v1'}, 'candidate_files': {'start_shared.py': '938728be8cfec381a0bb9955a80b35fbb064d1f9e050bce8cf2f2996ab4549a0', 'start_shadow_r3.py': '15a3bc6b7b5be8492f3100ad7e55f1aa7398244785ff8a9cd8a905a2aebe7a9d', 'live_cpu_scope_241.py': 'b2163e9da8f962e041168dac629c34a2302ff5cbb8983bffba29c24f79464c88'}}, {'start_shared.py': '1f8b08000000000002ff9d585b4fe348167ecfafa8ad7d18673738090468d0e4a1058c1a0d4dd8eef48c4608598e5d21b538b6c76503995efefb7ea72eb61342e85d24c0753bf7f39d53c5399fa4622f2c4bb1cc4b96645198b0249c319196c5aac716228959959632612153b2142c4c63fcb230cf8bec119bc3423025f2b0084b91acd82cabd2d8e79c77e432cf8a12ebf75854c28d63ec2be51284148b4b37bb08d522913337fcb7ca52f79d29f7953fc5ee532d2ac8548fb2e841d4b45435836c9150f541b5aa3f8975675e644b968725b16476e106c34ee76cf2f9f3e43af8fae9231bb39f66f378767c187d981f0e8f67f3a3f8e07828a2e368f4211e1e1f1e1c7f3816fbb3c3703e8cf06f348a0fa29359343b398cc28393d9e1c928fca9d3e9c4620eb38671a01630551c44d97299a55ef7b4c3f003435d619165296c572e0413cf610481e52c91e93d9bad4aa160ff58144caa2c81ed6276b32a1759aa6d4c24e0a21ccb63ad81170473998820e8fa85c08147e175fd27592e82345c0a8faf09e1e72bded534e4dc92a94fa9b29051399e1695e8b2bf8d1d97ac606956bacd52696e4e19fa2942a904fb2d4c2a71511459e1f1284cb354525c19e68e5421feac24c6560412d2d1cd72917abc98f12e45c902219788368b27686b66216f187bc323f60f361cec8fd83fd9b0d1c8c4940fb6fb87471e8e75fd85788ee5bd50a5a7b56adcbd4b8375b98d4f62399f8bc2ca4eb655791809c8f59d3b17f053062b7ae658b7c7b0401bf5020fa264343c0e74baac87067fd134c5b3883ccce46460c8dedb2046eb1c1f356f234a21caaa489b591b81cb50d63167d840d46d61a97798e4c62cf0e0a18703e95ca622ee3163bb9e89d2405ba2c79e0ae042900af28a579bd110bc7d10ab3b3647d8e083c994797c8d3887268e3c7d1b065ceb57b3a061cdc49adcfcd5c842b1ef50c6ff58dc574b80d78d5ef1dadbfc308e83d0ae7b1c2817145946ccca552ec6943e3bb6efed91bc7b269870c685af49915de71c54ee3c8b030a7a5812fa1f1151560312d4a8a97c27b85e20a168a16d548f567b7633c681616c679c3876d6d0d7d03ed6d46e390df89dc9ca45465e3500ebdf0b208f2a359420f480c734953f5532f63245df823ebb5d3f7fd2b15ee722d141be791c1e5450600f5a3e8a626f7f3424ef960bf50ccf12bcb89d24c42d2776fcaec7cc288c22e40b26f4ce36473a62f660c8ef7665b34e394684fb961e5b4ab50ccb6861638bc2b549691db4b9d4e1b94c756ca6a2e42dcc837e90859008a0fde0cd799fea4f5f8964de4f55ff7b4deb85b704ad6715bfbbad072dd1b78a3f6fceb1166154070dcc5ab906d47549688b13dd175995f3ae963628c573e98934ca62149b310f5524655b44b33b28449415ef58d56c6571268c20da9ebaa2cd644ae4ad500535134b8a3597f6365af9f2992232ce5c861bae6acb4ebbd2a8490ced24d5a45822f15da9b20cebf95d4a50e363e8f49d9c3823a2322b24f4a25607a1a21a6dc0db74227e2cd54350a9f01e606d8e76fd792104fb990d0f47fb27a393a3e3fd93a3770a652ca93d02d287d4b5682743f9589612806d5dbc14e889d2da90546bd0dfa07fdb2993b14e2dd3fed187d1c1e1e870a740e2596abb0a993b69ac0ce1632861ac44b8029811f8c7a5efba3b1f331ec6f4fd57960abf2aa33a0082442e6559c34d3d132841da2a8b3d508480d9abd7bb8ebd44ce5af70ea04c43f2e731db3ffc30d8a554d66a775161c8b0b32a0690a0a8454220e04607f0725a51959f0960013565da101ab3acc654dea815ae31935c0605feac904fa2d1c0eebbe5d46ef23bca2d2a786591257d13eef521342a7cb7e4b6473408a690fc7b69160b66e8304787ac046413795937572a2ac887af526943ba3a806c8fd4aac19e21d1634daf65fe75355ed4846c8dbb7ba79f5a9397baed0d0816e9636d5aea742a7254805959642915d6c6c23a209093f0008801ce1ea94f89ca1a01c224f15a1b1e7427d5d51799d6f4a39dd6bd4a8f3d12ee83960f205ca20a77df2f29b59cac25273943a6d4c725a8554d8a1269049dc73f4d3e5f58cc457f476ed182d7eb371fa79fcc3aef57aae8034e4fe90fdf9db96f889255a59208190a23423b858632613a20e1ea35e3930d8d35cfaea8558597ce27bf071fa7d38bcf37d3b1f18dcda4808aae6d8260d1da75b38a9a74d30fbbc8b0e06e3a20dd30bb7c404320e7ab20167992ade872d26b7205354a0444dba7bb617bc56c0f649a4337bbba5643f53dcbed7ea2201385f96f9bdf0d566ecbd7b32f973753d21b72ff30619327aa3fb03fc160140c06fea0cf7139796d344cf2be010ff44204012f358ac3fda4b176be33d86eafebbba3c92e6d0f1de4261808ad195c8faa51ba62b67105a3d02f042e99f251a0ad0f296452ed5097056b3dcf1690d8801747acfb166c108f771b1e134424478d12a7ecbba3fd52b70b661c98e28974f9bf3da0e919838df553844f3725b54bd31f091eb242db007591d39c608defeb3a9c6ad3dfbe1961a4cefa89bb975de161cf5b7ecb4a95ba376bde1edc25a22e2844f34730e1cb64321dd7f0f52a49d6f69e5fdc5c4dfeb08619af6bb82595ef76533b9b9c5f043797d75fb713dc400d0b515a2fdc953450e96e0537d5aca4570acc79ff7b4b635ba4373bd5be8b37cbd96118fa0a55aaf12f61a2ec55a9bee67a96680ff8d88ad6d32d010c3ead5b1eb6bcbaf8bd42ad1abd362e83eef0c63438b862dd6c7c55f277b0d137ca53b67ea7d357b5d3b56b1c4d961126616b74ec191009f9ee757791b6ce6cbb50bfbc381f931b5e7598a74dd3a8df1ab064fbbbd696e1fee0c5b8c5dd0256c19c4a1644d64f54d6bd3d9a98045fce27d7577fb0ff98d1f9e5978bb3e9e4cb1f864259ac9adcc486b95aa591d7a66b3158a6e857d6f74649a6c496bd7f67bfd04326729a0a3a351a06de5754e9a184aa964866f128528219fb26ca225cfd746ba0d1de442e851dbd37ced1d62bdf254969deb3de0f3f5c34f24ce95b0abd6d7dbbfef57af2fbb579b64128892230cf52948ed8708dec79796d1555c6684f766451d328eb9d5b13c8121245f18384b0f34d42fa4dd230b36f92cff64d12333dcb676305331b154da82a21b59a77691fc1e7dd726ae3fab3101507b2eda197c732b54a6e5844dcbcfa19c4efc2d4d1533c36ca0085c784c46f6646fb0792ca74dc12e0fce2b7eb6f57573dabddb8a5cf18bf3d0d8bb4b00c9f3dd4cec1b0d7ba66ed316f0b6c62bac9ba2eebb3a1384146a3e6440faf5d1412146c098f3b36b626f39bd9cd73ed80a3031cb97641f5963230c060727d767975f9717a39b9c6f05fdf908ce7dcbeabd2cd887993afba2cf6da6e991aa52f9e73ea8a8c3b9fa3d34dee820e067437d5ccf52515fbbabe7be0dd80f2f7c230b0fa6eab0a3dc374ed7177a0bbc35d161c638fc071b6dfe974b0d909462b3c08e835989ea1b7e4e04af984869e7930eeae99ec57b1b236ab8d3785eef6b36935b618ce919df3afd3c90dda372c53e7f65f6dda0dbb801a0000', 'start_shadow_r3.py': '1f8b08000000000002ffa5586d4fe33a16fede5fe1653f245d9594021d28122bcd32d5bde8ce00a2e8de5d55c87212a7f5903ab9b60b7447f3dff71cdb49da14b2ac1669a6897d6c9f97e79ce738070707778a1f2685d4eb556944210997466d48562862969c948a974cf1141ec433339c5c7d3d1d9d11bd6469f142245b715db28447070707bd9e5895853284a905acd1bc7a5f32bdcc455cbd16ba97a962454a667098f8e13b78ad44d45a969bea4517c91337f59b61cdf346f77ad73737d37b3afbf533b924c1e4e4fcecf83ce6e749c69393f3113b8ae3c9643c66e747f1c9388be3a34fa7e9289bf0a3f1519ca0d871763c997c62f1e9f874c28e82ded5edb76fb737d57e7196c667e3e43c1b8fcee2ec537a7236e2c959727a9e8ecec62767e767fc381eb36c94c0cfe9697a924ce2249e8c13763289c7935316f4a6ff7cb8ff4cef6fbf4e67b0e18f005c6d54910fc10e65a8f323552751b90906647f165cdf9eb283342956ab42dab91ed9fdab45978536943f8b944b08d1de3678722ee4937e7baa5445d2bd7f116bae9eb9d793aae3d646c992274fefcef2576128ea6684d954d3ef9ea5d7259c2534a71e89542745c9df579dc64cb7a7ebd362553c7185b33f7bbd5eca33627545358b9c87aa28cc8038170fc813df0c10f1fd0bab1de21642e966e7b87726244f8347bf0cc4fb565064b5502a165c1b10a906f82b4b0c8d37866b18c52d07643c3a267f23a3a3e3d37e9ffce5128fbca8fda118d84e7e67f99a4f952a5498053e095163928a2ce34a5f901f70fccfc029a0b8592b6915f656423a67b9582c8dd7352f5c80068495e0b46796d3c650d01fa5222c00d2a04698a36100b85af1a159ead79761924339a0fcb52cf45af1218b3da4833e810a62e529cd44ce29ed478aeb227fe6a1b50eb72643d295101dd6070993851409cb9b12e5fde10a98e27fae058c7a572c790ef8216f1cdb4ea7ca74b7a2d6591b251273f9a0d6dcaaef370423256ce88585b6b686d6783f86052becc30fd5e2df9cfc7d2bcc1fb3af8a8c87a86a9b86baba0a1b8131c7e34f61ad3a4b1dc4c27e3f5af2578742e7fea6ce7569b177b6c719b1151c09a250622124cbbd32ce8fe8672ce111fc4f117ee83eaf56df0922f2b6b2c81d0481c0f13a95de81a7dd400b60a34b2b320ff02578acdc113aca8816dc600944960afb03201e1ce16b91862ec1425c360f5026781c10f706d3c163bfcb292faa908b0a6db818a3cd92a4584be3dd50d5a852a4f459f01750144ec78060c18514c20a35d43ccf86520f41aa89e5de52ac0456b39a6da164cc035cf48827ef9f552df0f559514b04382f61699769904b875097b51160219329a9e252f3ffddf517624fd942a1dd301632c55575487c29865385347ca118b61790d93e4ea5901a84fdb27980658c3a006f47929b10256dbcb6b9140d87f1f9bb94f9882beae6608757f6d7b68bc0e36e8a74c201569539e08ad89a4eb68cb5a559b7f3d50d5eda4a7df121deb1dd58f5060758ed2308f10a32fba72ff50917a5d9e625bff1775dc82de2d9a3ab0096162ad543ef8c1cf08240dd447625e44d1da2b6441dae1abca1d70312da807a25123ca6563ddc06ebce640dd3bd998afd0bd59c69337827ae0e78bb27b70f1c74e6c6a00d8cf7bb8eee1ad1285c8746684b15aeb3869786b770cbe00d1f825623481ec9d51b6e52c5779e20ca76e672b696c9d2669c72a5746bd228263576cef4859964f9a60f478088afd7dfae1fa65fe8dd747a7f750f0ff77757d846dd4f3f7ff957f3f02107601a201962994c9961a4511c3d2264953ede01310707f1ff07c7e0d7142cd60816ec31f771dc967803c74e8d3698aa51e474be3dd042ee07b119fc727b330dba11d9e9e4182807f0b391c0c4462464cb3092e4b6256b579fcc223287faf4ccb1948475a16ed6422948f9f07b11e3bf08890674ed1203b0adb009f0ae6e54eea86e95128d13b175d2752ce695c0a327989dd4c861826e13227afc070e5cbcc596f8f2686dc72767b7b76b05a40d3f920377ff6cd3049036b62f516e495187edeeb14ac524e877066a2d5da81aa57077b885b0d4a6c621a60670dd5676f87871f95c532a7fe5c9dab2288c0ae84256d0eb7ab2ac29e2198fb5168681bdacd35f6f670f14789bfe7e3dfde3bfc16def0656fdedecf6c7f5c3cd7436c35d714368ee76abd38b301230426d93d2ff1f377db8befa6dd6b92d60fd0995dd763ac003bc32071f582c3837b8107a6f61f717e2edac9ebfd8d1ebfd2b963fb7ee71debc6d2d98e15df7c21a34be46a37c646b743fcadd2da1c239f2048e44337a3dbb9ffe125a5970c00a32ce5e2eaa0189fd24da33da1e851e16c75cc36bfbdd2e703a7d48cd191553152fa0beed02f96b92af35a45cc3524c6ec277b223cbd9c2f52cf8e492ad65fbb2c853572cb60a77434f50baaab2fd11cd7137549ae5b62d2139b25b5df1fe4aeeb085b5b7152c1b8e8bd0acaaa7b5dd38f95e80a69e7e80906c0b8c6b2c01fb5ba5fb50c6d17ae070b9881c6729912ef8db971edbedcddffbb602109e07ffb0cb3d4e7630e0368e2cf6e16e99ac15dec4bba3892abb6263ed8c85324bbc20422d6672d174a1eedb405bbd7613edbf1bac989061fdfd43697b95aebef3459fd5628da5e8cece78183bb188a529657e3e0cd04208b9d994fc123f0e74881e1e22160f3d1d0c6a1e7357f0ae75d55db1732d2cc026dc6f617f7013edb58760374e76b1bfdcfa7a8292914b6bfb585d54e1383fb27d6185515fcc5f130e9d60f81bdfd8680dc8edcc3f3c804bfc6313cd3e81b8c1a24615bd8172062d0bd4a6d9c3ed5d8557df5790ad0fb9509c6065fd29681f99d62a688b701079e932a014e34c295ee97a00416ac729c51b6533e9947188e8fd071943f71841160000', 'live_cpu_scope_241.py': '1f8b08000000000002ffad3c6973dbc692dff52bb0d8ad2df085a72cc78936dc2a59a22d6d14512b4ace4be971512030242706012c06a4a478f5dfb7bbe7c0e0a02ce7c5559680397a7a7afa9e865cd73dbdbeeba549fce46cd26d52382cd9b138cd981324919326cc89f98e398217ccc959102d82f073d759a4c5da112c0bf2a0603035c8b23cddb1a8efbaee01df64695e3841be827ec1f4fbea0f9ee9e77520d6315fe8d7df459ae8e7541c2cf374e3644181431cd57c0daf5de77a9bb3eb54f0477cd53372b344be4db227fd22d2f0332bcc5b1194cfdb05a01b32214ccb93792cf8861d1cdc4ca7b7ce9856f5dcc13addb041b1168f0f83303e1abdf3d963960ac065102c7cb10ea25475f482452f676b06fb0ee2dee1f0f0fbd1e8f06d8f3df2a2978fdccec1a7c9cdec627a05a0698581e3866952e4693c4032fbf9917b7075f2cb44f5f7930090b9bb3883f7d110fefd383c389fce103337610f2286e504cb772cef1d1e8ddc838fd777d805bf7a6fd8e24d78f47dd07b170cc3def7a3f0a83764ef82de72f9c39be8e8cd8fc1db1f60c2fbbb194e18aa7fc7c3a3e3e1b03f848e931922e10e36493160bb54ed7e9bf0220f7ef783dda1bf83f993ab4fbe2215cdf80e6600030d363ce1cb345fb137f82accbc703b3afcc13db8fe0d2698b93869c19341f654acd3c43d984def6e4e2736482ed23828789a0c8a407cf6273e72a21f8421cb8a200999bf1bfaa3e140a4db3c6483bb84dfe262110bde85ef8e8efc8734ffcc721f382a5cbb07e76f2dea2ff96301e728cae3cbe0b5279e9262cd0a1e0e006d406dd85fbfc599fee5c5d5cfd6749e64db022607e19abd0ac4fb5f6f4eae89b05b91d3ae170f7990c1a6efae5b98426c33385e2e989fe57c07b2e68b1064b39f3d01116f26d72737939659598e92a9c7a270b907379393b3dfacb1390bd33c02d4e59c18e883447d52c3afa6fee5c9ddd5e9394cf10c6029e6412c07752d3c413df831089ce9d1f0e3609b846b7f0dda245d2e55f78163ff336383a2609bacf04156f30294497d95073c40960f7216b340b0c1e611246a0a227579f21be14913512073980d3482b9a60964d4cfdf606b07a4dbbfbd994c90f73dc96d5dc38edd92ed808ca918fcc28ae00ca8cfdc46d72c644990f3f48a15b54d8922f7ea3ce676ba9576c93cf5564078c522ddaaf445a703c73dbd9d9cde4ece7c787a2f71af68a6be106bdc71a52d4c23f6d8d29a2cf9aa7e0eea5fb9473007a00ced6d4769282aef41117c0dcc2b855751e3af01a651ef1c5c7dba38bb38f1cf269f2e4e35d122b61b243b1ef1202c62224ed9d2dbee36b526d4dbb3df66fef5c9edb98200c24b8358110ee2a82fd23ea900d39605423c44e67595a7dbccbc25d0c78193e9181ac230005b848b73b04f3405df175b31c8420e881c1c446c0926ef7fb73c675e0ab618280072d23926387ce9242918d1cfc7062c681fc19c4f41bc65933c4f734f4d50a04034bc3c7850f37306ac9a68fbdc87cec3b7df537f7fcd1e23be62a2f0f45496207b79e9e2f7ea6c0f05b71f6d3799c0ce2e0c4463e90722e47c7c9b6f193037d85aff337b12fa5d3a13692ec69edbc58d1fbb9d0e9ef93f12b7d3574b999537bcf0d88e2545d7d9e1ce1402a02593c25efe8b4ba3dc63478d766938bcd3efe73a222076cb782bd6f2c5501b788c3d02b77819b9219be0916fb69bf1c8f9e927e770a816170530070ee8c7e86d00b29226f2a8a803b4401aef9807a2cdc3422ee28ce52c72b870627fe65fcc6e261f61545f14fe0636dea930891c887d5b1ee174f410cac624e6c9676c1e598d82ffc19c9fc61af52ad7b9db6401ce5f043e5bc197b0cf63c705d2a30242cc3a727960dab5dc1f9895c473f385db7102e1a06e8f99c5709a87b0b98fc4f3d4aa0073a4890ae202fe59a4280a0e150b41e7efa32d70201077df415429ad391a4950c27567e727ce868b0d1a91d6fd29bc61aa42f12147b3068e965acd1613eb50d1d626c58b67abc6001641ccc1748167bd2d40df39b2dd95082ce130c1ff95e4954bc2dbd4fff5667a75f99bf37ff2ed144cf9ad7e99fcfdf4523f5f4d3f4c2f2fa7bf769d617a341c5a8706ddcb88a02e91120feae00053166cca8393ef7dda3651b0de43a2e195cd0817fc9cd0d3fd3c6649ea297a4640a11024faa9b62b430cc2faece206ccdaf4c6ecefe6ccdeadde940459e44fc7cdd5cd428a8c3c09e2b83a308c53c1ea03ab2ca8d946336892faca7951fe89a70e1f1c5b071d7387278ef1936cf697bc417a58f4a54280084014421b799c0d9ac6a5569eac1cb9504dfc6894d6d24f027c231f092c59d6523914a45063abe2d9a7529a6a64484d887739ccf977e0a6e1e1614d6128e0119cc816308b1c70fe82d829d23476b649b00b38c426a0146823849b2d62a250dbca90b449c4d1a20b2f4b631e3ed5444c8671fd1583e0401448138fc48ae2208a510576c21664bb7c65e61d74630d7784e3c01982d740116fc4974b960bb74a368abff6c9349d232e4ea324d1abfab8b6a674409d3c05e27241340e83244d38528d76f190a0d7574101b602d113cfc19ac1963cf7f4eeecc4ff7431bb787f39d11e8d4bf8b8ae26456582727edaa7ec521ed5bc0fcc053874ea0a47b20a0aab1679503c080e59087c4866374e03e8d192d58836b2ad2fc7fbe4e76a175f9efcbdabfa6038e319b9ede07eb8f34e93a37978ef2235dd396e463bd01d6344b11f7f33390077e6cf6e4f6e2f4ef1d7c7c999db6252e5b40580f5813634516500305f409e180492098b0739c6339b811eda2133e717ec513242ce33af5367014927b53764409c5de33ed42d10dec0c81d384510f49096d1e44973be42e5e6638770e77d50d41ba3976c95a6085f0575ef6a82eaf7c5538170dad6861da74b5cdc2be3bf886571fae44b57dd8467aa1560bb9d76f75dfff30c2380e0470c333069ee6376c400b33b08e26b36a7e84328cf6b9a0689aeb40d85da7e90af765ecc5641f8e4a3a72470af2cc3d5d45affea9cb165b08d0b23af41e26064aa736460edd87f38514a3202abfe0e56c58168df21d542a1169e2f264ffad2d26cd0b4df53f40f9becf5b60945a9bdad601449f47a21c4b4601677ea6d0db6ca2d23c3cedc1c91c8433c16139158f4d9447de04096447066bd5e9ef6163cc12804a6d08f4ea762c0ba0e04c7a028109c4d90265b4158a1870ae72a4d2c6fefc585e52a64c84aaf81c5e2e5f9e2698378b81abf0a84bd6b4921ad3cf47a1048e9684e36149b6c294c8027d69b9688b3320c9ee44c4d4b7d22d6a34557753a3ac3f0e70e47cbbdca6dbc0648992b40c980f9b5b482126157f7daac400a1f7c994aa8bc7751a09b395e98297f6a974fca8d0066ffe2227742a065525dc7f803697979ea9f5c5e62d729be9e4f7f99c04b49d8e681b45a3e988fd3f718b9e3560b47d066b373ff747a75057e27d00b46d6ed666d002ce2769e0dbd2058545127524d6fb94517d7b81abc1212ef727e3b4bc390ebdf90e52e88f1ded3cf59e3905dca189345c53c9f7f7834a2ec16fa9549416ac5e8b58a4e84e5aa5e651c3c4138a251b75d4d52589d467399bd4c845c4b8e914a040fbfa41685b668465c7dfc03a11f62bed0bfbf3f722dd2910fb2d7b3551ac938b697573f7b38c3b8b655ed12317293e190d148a366f14a8fb4eeb5d36040f78b4cf228ef15906cbc19ecad67f5089bb13ae0edb9dd2eba92a82afcc7c810e342c161f3caaa80674d7854919574bec769e0a4d0065fd0ae8d400042ae2abdc8fdd12d3a18c0ed243a7e766c4cab3efd1ea4d04a3498609f8a69a0787a7ee3354fdf20dcb52210992b935a0ce27b01f1d49eb04362a8783f4d7cb4d6be4a96abe003642678221fd664945a22942ab3d7a4e8e06b41a0cee99a68ab3e4065f69b499fd6901213fb4810d20298b9034ea254beb3602c71d4feb4178ff24bea19b4d031ddc9f5c1df4a37304c088ffcc13edebfadd9a3a774548bd2d344d24aefb9b269091be36909a10500a16166539a44f9b81016453cc2ab0e1a03be6a3344917ba23cb043282b2f5aed5111b8bff90c4e1471fa7898bed31991d2fbc1a4521d979227cbec4fa973cdbc8e668ecc97a92995a0d4bba85cc16807bb84a84eb86b20c80194d6a450e5f2e2d3c4fff5e2f66a329bf93793ffbe9bcc6e41a77c29014b4f5e92d94079d9fd2e8968a010730b00b307f1fbc6d0f96bd790deb6c1b3965226e196e645c64e748e5ea792677eed5295b8a45c52efc90a50e6cf92d268f11f59b8f3944bde080dba55c29aac1005003ed00623403b1523136d941855d1228b97031ace9365ea76258b80761abbdb62d9fba13d0797a70f289e2aa146c953507b59cc0b305c4cc7dccb38580969d3ea09b3d3cbe9e4ef93d37d09459ad9924c2bd15fdaf82f23447ef065193dbf760764bf7924285fdb5f82a718c4b197bbff03d110c4cac7ff10df79ff88beebfc9bf468ca6de25546ff97afe5f0965145a7cbf300aa7948b92ead5c3dab5a5f35bb14c386a999f2e5a04565807771a64d09258a360bbedaa65b1da4530a99b4e83d1e0a69147a006542e707ce09becb73f35c07763aeadc0f29a180abc1e3bc8986846a3061a0d1428c6f55d009905f426ac9594c445770600db57ed522b94e0fac23605a8e23db822848181de73fb1dca08b3794a0b0795422e05668ffc505fffa58ef48132f4b395db84860f747737b2f701ae899c34fa97969c85b8da9dbad67105c103e5cc2e0faacce76c772be7cf26945b0cb18f95be959ed6f988bdeef9c629bc594c86b0b8928beac247655e8d5a94826deefe04ad2c969782f30e2beba55495a6ab76833d7d702e4c604915d7e63b26e751fa6e64bbbd5f04ee555ea97c99b4775f55dc9a3d8ce89b59f3aee55272be261808ea04453e507d1a2b5e779d5fd0841076c01389ea439686442128a91e152251fae0abd6b6c60254e31d122ef8131ff4ca33b269f9c16e4affac10222931014262225c6f5db73a30604a6795a03169a5812ada22d9546926e69d515668f7817ed7c00a7e22a2d3ee051d2b56bdd27c7858db3ec4eaea693ab5bf7252fbe7e8deb06e576f1694159db1d177c21b30748275536e248735ebde722144ac261b8010e950fee7484a4f30c8d80819041c77f813829b709538b4074dcfe719b49ad1c8441e0bb3fc7f8f268db140675684e91c25d671fe52ea8c42b8c397fdbb7425119b4612b9506f55bee5f741707cf4426b63ce9faeb8e7d970ce76f1b0180a711c14808029fae6337f024a5891e6165869837ecafc9d5f95bebe81b37214acb4b9aa1438554a324ada213b4694ae9bb4d68baff1a96468bf304835d9f72085e2d0babb3bd555f19fb157654ae376e675dcb9d9ededd4e6e50ecffcba473e4dc9a27883997fbfd8997d9dd354659e027811b26aa8940b7d7b342929e72404b8ce79dea7ee11786d5dfbc630cea2af72cd685b88c035f4d9b4406811c0d8d9d19b19dbf440c50ade32015c3c193b43f19a7942bb874f82b61854e90f184172f421eed079b88e7fafd977db3a7ab1ce41263da82ac09001f9f9261a86d441660e5ccbc193c8b7b427beefc8b992533003cf2779c3d286bbd871af2d60c0f5da295215a9d461d854998e0c4ae83c91454654a0d1b04ddafa709ea557d2a5b9186eeeb12030a775de860ef5831b14fe4e82003d3c5852a8a7590180e95b89ab441b8726a7761c820a12c6caadc7e55f685d30cb1e568757b48ee85268beca9a91f2b29bbcd3021e09d5e62ed2d5efcfad71767fea78bc9afe3f683dc17385a1074700d90c62fd3e71b80dd5e9cfe3cdb0baee0e167616e3317398f5698e5a4aae53efcc40ad5759b4d1da8fa45a43ce5783bf7ee7b9aeecea50eaa505d42eed3da6075c26d8ef5169ecc9a492b030cbac8d3cf0cb3ff4e9c262b782a3818c1620d4e44187386d75ca9539687ba563dc99fc358dd1eafe85256a25dba38d88ab5758db2e872521f0b4cdd8e6d6333cc553684d2d2819a75400ec7782b5f4aa0182760b324e78dc31556a0c54b3cf131fcef123ee37b5a561b31fd8206ec15773512817bec47178fca4b2c75bdef5ea6eaa22188d2454389f44dadad495912afa95f682ebad2a5b2832290a4bfee4ec66d114418fc0a5174db0550adf44a1174f709de0b60b4e83d573d1b01267713e0ae65f13615d4037d7b48dfde6ea42a880b2c18744faec189f80421c4ec1cacf3195eb8f89727ef7dccbed4e3155dca4c013256f46319b32ef830e5c858bf705c712450a6620e7e8b959a3b7cfbc3b0061e3d96ad34eb52456e549163b22b6b9e411ba0c1b71261a6a99e545d6cb1568f32aecdf499124139a63115c90583bf10bde1018f057dc128c28c32d26d34ec1ff58f0efbf88902f6c8b21beca17264ba37213a35ca66ca552ccb7ebcd7e4238d2b36e6789fe9d9b34aba905f53f8868713b19fb11d5329628698d291bdfba08a625f6cb82d85baf6189b01ec2adbfa5b49928fd777aa61112de1fdfdddecb9b5b48810e3e047afa413eae76fe854eaf5fde5f196eae27559569339ae146e34d9a55ec131ff26f80413f610dac9e9d1e8c76f02829a742f1fabda993a19f12295384a3bcad514bbcaef5b8ab5eefb591140ebd47d5703753878b7ce93157ebe824e28839015dc3bd41c156ed460da879908abbce64a17ac5a61670ab7f6df71617d3f0c680426afd956fdb6e521480abb98a971d1b3bf9aa97e0183a0ac98c86f5407cb60e8a5a8e9a9bc7531e93b49584b7553428abec7a2345e4dc6653c50ab196bb8e6fab8783402f94cc0919a97b5d915cd62623555b27679f1cb0565ac26939b53343837d7a7ee3ef8451e405089b5ecf4958c04a115a5647cd40e39f950123e11692f40fde9919462aa1ab3afe91af744b6ccc1eb2bbe609a376a4af1a450f80a5e3cb595206a5e77c6af9482caf9e217217dbbdfc3ef0b0e87fe7068fe3b3f9945e8fe3b02bff870e82855e4c46c59a874ffaefc1ed2d50e3d39d4af72e8f52e7d3949bac826d5b43fc8afd5536af746e65764111dbada0b9e176bb5fdd2020058b91c9c6e1264628de593fbbdae6ed3aa918996b5aaea0b09e5858fac23414eb711205ab52e8d435550feeac5148aed00910e7415f14a60264e2d6944772188313ee8c57423c89974244914087bd5d01023391c6452ab8aea6e473207582e5c01fd820bdb5848f557e6131d46f36a7f997c28c7bc69c2a3f6431b8d52e3357456993ab194214528b5fec6327429881723a6281f2b4f2420ccf4c8d88a2ee8ade3e9125dbb7a530de3a9dabb36d75bf917883540f3127382710992954970e0d52f5ee8354b9b64d9201522aaac9f759032f9575671927f201f13a61e54ae0ccbf552d5f4d0a8bca60c22799fbd101d28d00e412cfef95230956a74a5cd467bae4a49a394f468f92d342a2c0fc980d0c103195b5d67934f5777979740d620c36f197df9f98afa760b133ffa11742cf48d476fed14ecf5cdc5a793db893f3b9d5e4ffcd3f3c9e9cffecdc9af54d09087e0d320327d199585545308314c047074977c93cd2ccfad66787baeca720d96ae65d22c60a5bbb1045bea6c72349c65008e485984af72a89626b670e9b45c2aa8885fe7cbe775f742f6da11cb4b094c256c7292cab4cdf7a7d39ae5ecac306b9609fbb94c63425fe34aecb510fa54c583b51a08ea8bbebb7aae202cef0210df0ad87bad23c8e703099983babeffcc9ee6ba4848e6976551974b0c0c87e876e60d6fdb1c67a18e533beeb53ce2376496ec22c38c91c1dc6bb9fba239471ff5febc913c3f49229908ab7ef6379b9efeece1d22f7df9677dcfa36197657cbaa5f615a06e56d57d7a89bd1fac68fa22652c41915fe3b4f9665fc985556440e5c45e28fa9243e0f85310b138002cd52752b444f580170cd666affb0065df77077b83d7daa72772ad5a10d06a26f548fb23948fd3ab49d3e1d6238b8794f2a57e6911f5e59a9c7f2f752cfe6c17770d8988587e3d23c5d46464cd0e07a81f07bfa70bfcdfcf5a8ba5bf1a6bbf0416cce786aefd88ca8dc485fe0b098e35b9e57b1819f3e9dc14f257fb3ebffa354c15d0d76f606a3728e6eca56fab3d804ef5ab15f231483e745e9d0eb1f8ca5754095597b48428352c1fac08657f4d68bbaa5ba7b1faa30aaf2c2dad094f1963c6e0dc2948a6f2943d66542a022458b358ab05d21fe3af27af757a5cc6e5d52b5ae9445049e40c22629f0257ffc3f4c6ff885f755d7cbc9a7ef8209d896a8aab0e54f6eb1c8ac58edf5241d8fd67936096b633e468cd186107b157cb041889bf6cb039db043cc1d4519939f30caff490c53ace60e08c867ffbdb8feace4f47173054bbce36a2e5edcfb1633be1da3ca0833f4254c8299716edb866e06c80d28af8d28a60a580b6436428f50b1a4a4c146f8b3504237f504a0dd3a5d793abb38bab8ffedd6c72e33e9b2a3fd8b416fa30dd6c909bc7e6af0ff54ff2d516b3e3d7f8962b7952e3fa411461d1270df05c34a2c046e13ac53fbe30f6cc7714c68beebc34bd569a6be20a8c55f50cc209e768c9e64b1ad2df285755ad697d7a659748d0d0ea3a4a442af5428d3f8350ab3b6803d3f84b08485fc0ce27a7d4f70939df476afbbec24f92fee0ff019663d4d0454a0000'})

CL417_CPU_LIVE_PY
