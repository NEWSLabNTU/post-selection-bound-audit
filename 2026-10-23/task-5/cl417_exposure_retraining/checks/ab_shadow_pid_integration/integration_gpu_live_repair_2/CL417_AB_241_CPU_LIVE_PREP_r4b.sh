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
    on_host_prepare({'static_receipt_sha256': 'a626f184cdd8b8987db5158b991986de87d6146ea1b246ed15bf91e6f0895ea9', 'deploy_sha': '14991d55333331a1be972e3d625a32e53708acab6361d43d5c1a06125d6556a8', 'predecessor_sha': '2862d92236a47a421e56f92c64d25d9174fee3bfc95330e42afaeebfc5f1a62c', 'original_roles': {'control/start_shadow_r3.py': {'bytes': 5697, 'sha256': '7156a53f660213495e6df93c22108cdc637ba7be7ca326266ab8cd2c8d34b034'}, 'control/start_shared.py': {'bytes': 5914, 'sha256': 'ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310'}, 'control/shared_common.py': {'bytes': 2595, 'sha256': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a'}, 'control/host_evidence.py': {'bytes': 8074, 'sha256': '1dd935cd3d9e3f6b39d5e5957551bf25f59c4bfe6849be1e7da28bf2ab4ff6da'}, 'control/shadow_links.py': {'bytes': 8741, 'sha256': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f'}, 'control/shadow_proc.py': {'bytes': 4471, 'sha256': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916'}, 'control/observe_shared_r2.py': {'bytes': 7305, 'sha256': 'e760d6ae246d0d1b1ea172320adbee26d0b916f282c9462ed70ea544fede9b34'}, 'control/check_shared_r2.py': {'bytes': 11017, 'sha256': '0b476876699e1de9424d1721873bac9b0e9f5298c1c0cb6c1ba809efcddf3a32'}, 'control/exit_identity_r2.py': {'bytes': 4009, 'sha256': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4'}, 'control/supervise_private_scope.py': {'bytes': 26672, 'sha256': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b'}, 'control/shadow_proc_base.py': {'bytes': 7047, 'sha256': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861'}, 'control/identity_broker.py': {'bytes': 7864, 'sha256': '4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1'}, 'control/verify_deploy.py': {'bytes': 7816, 'sha256': '901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c'}, 'control/code_pins.json': {'bytes': 1270, 'sha256': '1d3bb1c2312f9ca05c5a90ec0b4218810becba1f441a7ad7fb948ac6556cc4f0'}, 'control/watcher/watch_shared.py': {'bytes': 24514, 'sha256': 'cbe5d5f14d85cb89d14a29d9ce31ab2d2bab48dc9ed87fa3e993d8044f1fa8fe'}, 'control/watcher/SCRIPT_SHA256.json': {'bytes': 142, 'sha256': '0d6d16c66a89c6d769f431901adce800729977049bd8146f8ce244a2a73acedc'}, 'control/watcher/scripts/00000000_04_00.0/cl417-ab-rehearsal-20261125-exit-r1/start_241.sh': {'bytes': 3568, 'sha256': '05f6940312203f27f25ad1ea181d51cdc92c2513f98f05ac2c899a0d75d9e9b6'}, 'control/shadow_sequence.sh': {'bytes': 459, 'sha256': 'b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec'}, 'fixtures/cl417-ab-pure-synthetic/train/0.h5': {'bytes': 12311325, 'sha256': '3ce473de1040f8c02c4465d31cef63b960ea44e5d1b238eacce2b1aa3428d985'}, 'fixtures/cl417-ab-pure-synthetic/train/file_list.pkl': {'bytes': 17037, 'sha256': '56f1c11007bbce9ba4263281097aaa94bd8e42ab98c1640c2297fe6f5abae13f'}, 'inputs/cache/cl417-ab-pure-synthetic/train/file_list.pkl': {'bytes': 17041, 'sha256': '8203c10c54bd413836072b52d2a0df2c32dd282ea2a233eefe3632da357f401f'}}, 'launch_roles': {'control/start_shadow_r3.py': '15a3bc6b7b5be8492f3100ad7e55f1aa7398244785ff8a9cd8a905a2aebe7a9d', 'control/start_shared.py': '938728be8cfec381a0bb9955a80b35fbb064d1f9e050bce8cf2f2996ab4549a0', 'control/shared_common.py': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a', 'control/host_evidence.py': '1dd935cd3d9e3f6b39d5e5957551bf25f59c4bfe6849be1e7da28bf2ab4ff6da', 'control/shadow_links.py': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f', 'control/shadow_proc.py': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916', 'control/observe_shared_r2.py': 'e760d6ae246d0d1b1ea172320adbee26d0b916f282c9462ed70ea544fede9b34', 'control/check_shared_r2.py': '0b476876699e1de9424d1721873bac9b0e9f5298c1c0cb6c1ba809efcddf3a32', 'control/exit_identity_r2.py': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4', 'control/supervise_private_scope.py': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b', 'control/shadow_proc_base.py': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861', 'control/identity_broker.py': '4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1'}, 'sequence': {'path': 'control/shadow_sequence.sh', 'sha256': 'b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec'}, 'launch_bundle': {'control/verify_deploy.py': '901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c', 'control/code_pins.json': '1d3bb1c2312f9ca05c5a90ec0b4218810becba1f441a7ad7fb948ac6556cc4f0', 'control/deploy_inputs.json': '14991d55333331a1be972e3d625a32e53708acab6361d43d5c1a06125d6556a8', 'control/watcher/watch_shared.py': 'cbe5d5f14d85cb89d14a29d9ce31ab2d2bab48dc9ed87fa3e993d8044f1fa8fe', 'control/watcher/SCRIPT_SHA256.json': '0d6d16c66a89c6d769f431901adce800729977049bd8146f8ce244a2a73acedc', 'control/watcher/scripts/00000000_04_00.0/cl417-ab-rehearsal-20261125-exit-r1/start_241.sh': '05f6940312203f27f25ad1ea181d51cdc92c2513f98f05ac2c899a0d75d9e9b6'}, 'prepare_scope': {'action': 'PREPARE_CPU_SCOPE', 'attempt_id': 'cl417-ab-rehearsal-20261125-exit-r1', 'prepare_seconds': 810, 'role_sha256': {'control/exit_identity_r2.py': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4', 'control/identity_broker.py': '4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1', 'control/shadow_links.py': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f', 'control/shadow_proc.py': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916', 'control/shadow_proc_base.py': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861', 'control/shared_common.py': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a', 'control/supervise_private_scope.py': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b'}, 'root': '/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r1', 'schema': 'cl417-scope-prepare-v1'}, 'candidate_files': {'start_shared.py': '938728be8cfec381a0bb9955a80b35fbb064d1f9e050bce8cf2f2996ab4549a0', 'start_shadow_r3.py': '15a3bc6b7b5be8492f3100ad7e55f1aa7398244785ff8a9cd8a905a2aebe7a9d', 'live_cpu_scope_241.py': 'f32af5b98adb66bc7dedd70988da2e9aa4a361bf3bc9b8bc817f6cdb4775f725'}}, {'start_shared.py': '1f8b08000000000002ff9d585b4fe348167ecfafa8ad7d18673738090468d0e4a1058c1a0d4dd8eef48c4608598e5d21b538b6c76503995efefb7ea72eb61342e85d24c0753bf7f39d53c5399fa4622f2c4bb1cc4b96645198b0249c319196c5aac716228959959632612153b2142c4c63fcb230cf8bec119bc3423025f2b0084b91acd82cabd2d8e79c77e432cf8a12ebf75854c28d63ec2be51284148b4b37bb08d522913337fcb7ca52f79d29f7953fc5ee532d2ac8548fb2e841d4b45435836c9150f541b5aa3f8975675e644b968725b16476e106c34ee76cf2f9f3e43af8fae9231bb39f66f378767c187d981f0e8f67f3a3f8e07828a2e368f4211e1e1f1e1c7f3816fbb3c3703e8cf06f348a0fa29359343b398cc28393d9e1c928fca9d3e9c4620eb38671a01630551c44d97299a55ef7b4c3f003435d619165296c572e0413cf610481e52c91e93d9bad4aa160ff58144caa2c81ed6276b32a1759aa6d4c24e0a21ccb63ad81170473998820e8fa85c08147e175fd27592e82345c0a8faf09e1e72bded534e4dc92a94fa9b29051399e1695e8b2bf8d1d97ac606956bacd52696e4e19fa2942a904fb2d4c2a71511459e1f1284cb354525c19e68e5421feac24c6560412d2d1cd72917abc98f12e45c902219788368b27686b66216f187bc323f60f361cec8fd83fd9b0d1c8c4940fb6fb87471e8e75fd85788ee5bd50a5a7b56adcbd4b8375b98d4f62399f8bc2ca4eb655791809c8f59d3b17f053062b7ae658b7c7b0401bf5020fa264343c0e74baac87067fd134c5b3883ccce46460c8dedb2046eb1c1f356f234a21caaa489b591b81cb50d63167d840d46d61a97798e4c62cf0e0a18703e95ca622ee3163bb9e89d2405ba2c79e0ae042900af28a579bd110bc7d10ab3b3647d8e083c994797c8d3887268e3c7d1b065ceb57b3a061cdc49adcfcd5c842b1ef50c6ff58dc574b80d78d5ef1dadbfc308e83d0ae7b1c2817145946ccca552ec6943e3bb6efed91bc7b269870c685af49915de71c54ee3c8b030a7a5812fa1f1151560312d4a8a97c27b85e20a168a16d548f567b7633c681616c679c3876d6d0d7d03ed6d46e390df89dc9ca45465e3500ebdf0b208f2a359420f480c734953f5532f63245df823ebb5d3f7fd2b15ee722d141be791c1e5450600f5a3e8a626f7f3424ef960bf50ccf12bcb89d24c42d2776fcaec7cc288c22e40b26f4ce36473a62f660c8ef7665b34e394684fb961e5b4ab50ccb6861638bc2b549691db4b9d4e1b94c756ca6a2e42dcc837e90859008a0fde0cd799fea4f5f8964de4f55ff7b4deb85b704ad6715bfbbad072dd1b78a3f6fceb1166154070dcc5ab906d47549688b13dd175995f3ae963628c573e98934ca62149b310f5524655b44b33b28449415ef58d56c6571268c20da9ebaa2cd644ae4ad500535134b8a3597f6365af9f2992232ce5c861bae6acb4ebbd2a8490ced24d5a45822f15da9b20cebf95d4a50e363e8f49d9c3823a2322b24f4a25607a1a21a6dc0db74227e2cd54350a9f01e606d8e76fd792104fb990d0f47fb27a393a3e3fd93a3770a652ca93d02d287d4b5682743f9589612806d5dbc14e889d2da90546bd0dfa07fdb2993b14e2dd3fed187d1c1e1e870a740e2596abb0a993b69ac0ce1632861ac44b8029811f8c7a5efba3b1f331ec6f4fd57960abf2aa33a0082442e6559c34d3d132841da2a8b3d508480d9abd7bb8ebd44ce5af70ea04c43f2e731db3ffc30d8a554d66a775161c8b0b32a0690a0a8454220e04607f0725a51959f0960013565da101ab3acc654dea815ae31935c0605feac904fa2d1c0eebbe5d46ef23bca2d2a786591257d13eef521342a7cb7e4b6473408a690fc7b69160b66e8304787ac046413795937572a2ac887af526943ba3a806c8fd4aac19e21d1634daf65fe75355ed4846c8dbb7ba79f5a9397baed0d0816e9636d5aea742a7254805959642915d6c6c23a209093f0008801ce1ea94f89ca1a01c224f15a1b1e7427d5d51799d6f4a39dd6bd4a8f3d12ee83960f205ca20a77df2f29b59cac25273943a6d4c725a8554d8a1269049dc73f4d3e5f58cc457f476ed182d7eb371fa79fcc3aef57aae8034e4fe90fdf9db96f889255a59208190a23423b858632613a20e1ea35e3930d8d35cfaea8558597ce27bf071fa7d38bcf37d3b1f18dcda4808aae6d8260d1da75b38a9a74d30fbbc8b0e06e3a20dd30bb7c404320e7ab20167992ade872d26b7205354a0444dba7bb617bc56c0f649a4337bbba5643f53dcbed7ea2201385f96f9bdf0d566ecbd7b32f973753d21b72ff30619327aa3fb03fc160140c06fea0cf7139796d344cf2be010ff44204012f358ac3fda4b176be33d86eafebbba3c92e6d0f1de4261808ad195c8faa51ba62b67105a3d02f042e99f251a0ad0f296452ed5097056b3dcf1690d8801747acfb166c108f771b1e134424478d12a7ecbba3fd52b70b661c98e28974f9bf3da0e919838df553844f3725b54bd31f091eb242db007591d39c608defeb3a9c6ad3dfbe1961a4cefa89bb975de161cf5b7ecb4a95ba376bde1edc25a22e2844f34730e1cb64321dd7f0f52a49d6f69e5fdc5c4dfeb08619af6bb82595ef76533b9b9c5f043797d75fb713dc400d0b515a2fdc953450e96e0537d5aca4570acc79ff7b4b635ba4373bd5be8b37cbd96118fa0a55aaf12f61a2ec55a9bee67a96680ff8d88ad6d32d010c3ead5b1eb6bcbaf8bd42ad1abd362e83eef0c63438b862dd6c7c55f277b0d137ca53b67ea7d357b5d3b56b1c4d961126616b74ec191009f9ee757791b6ce6cbb50bfbc381f931b5e7598a74dd3a8df1ab064fbbbd696e1fee0c5b8c5dd0256c19c4a1644d64f54d6bd3d9a98045fce27d7577fb0ff98d1f9e5978bb3e9e4cb1f864259ac9adcc486b95aa591d7a66b3158a6e857d6f74649a6c496bd7f67bfd04326729a0a3a351a06de5754e9a184aa964866f128528219fb26ca225cfd746ba0d1de442e851dbd37ced1d62bdf254969deb3de0f3f5c34f24ce95b0abd6d7dbbfef57af2fbb579b64128892230cf52948ed8708dec79796d1555c6684f766451d328eb9d5b13c8121245f18384b0f34d42fa4dd230b36f92cff64d12333dcb676305331b154da82a21b59a77691fc1e7dd726ae3fab3101507b2eda197c732b54a6e5844dcbcfa19c4efc2d4d1533c36ca0085c784c46f6646fb0792ca74dc12e0fce2b7eb6f57573dabddb8a5cf18bf3d0d8bb4b00c9f3dd4cec1b0d7ba66ed316f0b6c62bac9ba2eebb3a1384146a3e6440faf5d1412146c098f3b36b626f39bd9cd73ed80a3031cb97641f5963230c060727d767975f9717a39b9c6f05fdf908ce7dcbeabd2cd887993afba2cf6da6e991aa52f9e73ea8a8c3b9fa3d34dee820e067437d5ccf52515fbbabe7be0dd80f2f7c230b0fa6eab0a3dc374ed7177a0bbc35d161c638fc071b6dfe974b0d909462b3c08e835989ea1b7e4e04af984869e7930eeae99ec57b1b236ab8d3785eef6b36935b618ce919df3afd3c90dda372c53e7f65f6dda0dbb801a0000', 'start_shadow_r3.py': '1f8b08000000000002ffa5586d4fe33a16fede5fe1653f245d9594021d28122bcd32d5bde8ce00a2e8de5d55c87212a7f5903ab9b60b7447f3dff71cdb49da14b2ac1669a6897d6c9f97e79ce738070707778a1f2685d4eb556944210997466d48562862969c948a974cf1141ec433339c5c7d3d1d9d11bd6469f142245b715db28447070707bd9e5895853284a905acd1bc7a5f32bdcc455cbd16ba97a962454a667098f8e13b78ad44d45a969bea4517c91337f59b61cdf346f77ad73737d37b3afbf533b924c1e4e4fcecf83ce6e749c69393f3113b8ae3c9643c66e747f1c9388be3a34fa7e9289bf0a3f1519ca0d871763c997c62f1e9f874c28e82ded5edb76fb737d57e7196c667e3e43c1b8fcee2ec537a7236e2c959727a9e8ecec62767e767fc381eb36c94c0cfe9697a924ce2249e8c13763289c7935316f4a6ff7cb8ff4cef6fbf4e67b0e18f005c6d54910fc10e65a8f323552751b90906647f165cdf9eb283342956ab42dab91ed9fdab45978536943f8b944b08d1de3678722ee4937e7baa5445d2bd7f116bae9eb9d793aae3d646c992274fefcef2576128ea6684d954d3ef9ea5d7259c2534a71e89542745c9df579dc64cb7a7ebd362553c7185b33f7bbd5eca33627545358b9c87aa28cc8038170fc813df0c10f1fd0bab1de21642e966e7b87726244f8347bf0cc4fb565064b5502a165c1b10a906f82b4b0c8d37866b18c52d07643c3a267f23a3a3e3d37e9ffce5128fbca8fda118d84e7e67f99a4f952a5498053e095163928a2ce34a5f901f70fccfc029a0b8592b6915f656423a67b9582c8dd7352f5c80068495e0b46796d3c650d01fa5222c00d2a04698a36100b85af1a159ead79761924339a0fcb52cf45af1218b3da4833e810a62e529cd44ce29ed478aeb227fe6a1b50eb72643d295101dd6070993851409cb9b12e5fde10a98e27fae058c7a572c790ef8216f1cdb4ea7ca74b7a2d6591b251273f9a0d6dcaaef370423256ce88585b6b686d6783f86052becc30fd5e2df9cfc7d2bcc1fb3af8a8c87a86a9b86baba0a1b8131c7e34f61ad3a4b1dc4c27e3f5af2578742e7fea6ce7569b177b6c719b1151c09a250622124cbbd32ce8fe8672ce111fc4f117ee83eaf56df0922f2b6b2c81d0481c0f13a95de81a7dd400b60a34b2b320ff02578acdc113aca8816dc600944960afb03201e1ce16b91862ec1425c360f5026781c10f706d3c163bfcb292faa908b0a6db818a3cd92a4584be3dd50d5a852a4f459f01750144ec78060c18514c20a35d43ccf86520f41aa89e5de52ac0456b39a6da164cc035cf48827ef9f552df0f559514b04382f61699769904b875097b51160219329a9e252f3ffddf517624fd942a1dd301632c55575487c29865385347ca118b61790d93e4ea5901a84fdb27980658c3a006f47929b10256dbcb6b9140d87f1f9bb94f9882beae6608757f6d7b68bc0e36e8a74c201569539e08ad89a4eb68cb5a559b7f3d50d5eda4a7df121deb1dd58f5060758ed2308f10a32fba72ff50917a5d9e625bff1775dc82de2d9a3ab0096162ad543ef8c1cf08240dd447625e44d1da2b6441dae1abca1d70312da807a25123ca6563ddc06ebce640dd3bd998afd0bd59c69337827ae0e78bb27b70f1c74e6c6a00d8cf7bb8eee1ad1285c8746684b15aeb3869786b770cbe00d1f825623481ec9d51b6e52c5779e20ca76e672b696c9d2669c72a5746bd228263576cef4859964f9a60f478088afd7dfae1fa65fe8dd747a7f750f0ff77757d846dd4f3f7ff957f3f02107601a201962994c9961a4511c3d2264953ede01310707f1ff07c7e0d7142cd60816ec31f771dc967803c74e8d3698aa51e474be3dd042ee07b119fc727b330dba11d9e9e4182807f0b391c0c4462464cb3092e4b6256b579fcc223287faf4ccb1948475a16ed6422948f9f07b11e3bf08890674ed1203b0adb009f0ae6e54eea86e95128d13b175d2752ce695c0a327989dd4c861826e13227afc070e5cbcc596f8f2686dc72767b7b76b05a40d3f920377ff6cd3049036b62f516e495187edeeb14ac524e877066a2d5da81aa57077b885b0d4a6c621a60670dd5676f87871f95c532a7fe5c9dab2288c0ae84256d0eb7ab2ac29e2198fb5168681bdacd35f6f670f14789bfe7e3dfde3bfc16def0656fdedecf6c7f5c3cd7436c35d714368ee76abd38b301230426d93d2ff1f377db8befa6dd6b92d60fd0995dd763ac003bc32071f582c3837b8107a6f61f717e2edac9ebfd8d1ebfd2b963fb7ee71debc6d2d98e15df7c21a34be46a37c646b743fcadd2da1c239f2048e44337a3dbb9ffe125a5970c00a32ce5e2eaa0189fd24da33da1e851e16c75cc36bfbdd2e703a7d48cd191553152fa0beed02f96b92af35a45cc3524c6ec277b223cbd9c2f52cf8e492ad65fbb2c853572cb60a77434f50baaab2fd11cd7137549ae5b62d2139b25b5df1fe4aeeb085b5b7152c1b8e8bd0acaaa7b5dd38f95e80a69e7e80906c0b8c6b2c01fb5ba5fb50c6d17ae070b9881c6729912ef8db971edbedcddffbb602109e07ffb0cb3d4e7630e0368e2cf6e16e99ac15dec4bba3892abb6263ed8c85324bbc20422d6672d174a1eedb405bbd7613edbf1bac989061fdfd43697b95aebef3459fd5628da5e8cece78183bb188a529657e3e0cd04208b9d994fc123f0e74881e1e22160f3d1d0c6a1e7357f0ae75d55db1732d2cc026dc6f617f7013edb58760374e76b1bfdcfa7a8292914b6bfb585d54e1383fb27d6185515fcc5f130e9d60f81bdfd8680dc8edcc3f3c804bfc6313cd3e81b8c1a24615bd8172062d0bd4a6d9c3ed5d8557df5790ad0fb9509c6065fd29681f99d62a688b701079e932a014e34c295ee97a00416ac729c51b6533e9947188e8fd071943f71841160000', 'live_cpu_scope_241.py': '1f8b08000000000002ffad3c6973dbc872dff52b10249502dff294e53d9465aa64896b29ab151551b29f4bcba0406048ce1a04100c4849ebe8bfa7bbe7c0e0a02cbfb7aab204ccd1d3d3d3f734ecbaeee9f55d2f4de22767936e93c261c98ec569c69c20899c34614ecc77cc11bc604ece826811849fbbce222dd68e605990070583a94196e5e98e457dd7750ff8264bf3c209f215f40ba6df577ff24c3faf03b18ef942bffe21d2443fa7e26099a71b270b0a1ce2a8e66b78ed3ad7db9c5da7823fe2ab9e919b25f26d923de91791869f5961de8aa07cde2e00dd9009615a9ecc63c137ece0e0663abd75c6b4aae70ed6e9860d8ab5787c1884f1d1e8079f3d66a9005c06c1c217eb204a55472f58f472b666b0ef20ee1d0e0fbf1f8d0edff6d8232f7af9c8ed1c7c98dccc2ea657009a5618386e9826459ec60324b39f1fb9075727bf4d547f3f090099bb8b33781f0de1e7a7e1c1f9748698b9097b10312c2758be6379eff068e41ebcbfbec32ef8d37bc3166fc2a3ef83de0fc130ec7d3f0a8f7a43f643d05b2e7f7c131dbdf92978fb234c787737c30943f5733c3c3a1e0efb43e838992112ee60931403b64bd5eeb7092ff2e00f3fd81dfa3b983fb9fae02b52d18cef600630d060c313be4cf3157b83afc2cc0bb7a3c31fdd83eb4f30c1ccc5490b9e0cb2a7629d26eec16c7a77733ab1417291c641c1d3645004e2b33ff19113fd200c59560449c8fcddd01f0d0722dde6211bdc25fc16178b58f043f8c3d191ff90e69f59ee0347856bf7e0fcad45fd257f2ce01c45797c19bcf6c45352ac59c1c301a00da80dfbebb738d3bfbcb8fad59ace936c5bc0e4205cb3578178f7f1e6e49a08bb1539ed7af19007196cfaeeba8529c43683e3e582f959ce77206bbe084136fbd91310f166727d7233699995e528997a2c0a977b70333939fb648dcd5998e611a02ee7c4401f24ea931a7e35f52f4feeae4ecf618a67004b310f6239a86be109eac18f41e04c8f861f07db245cfb6bd026e972a9ba0f1cfbc78c0d8a826db2c20759cd0b5026f5551ef000593ec859cc02c1069b4790a82988d4e5c927c29326a240e6301b6804734d13c8a89fbfc1d60e48b77f7b339920ef7b92dbba861dbb25db01195331f88d15c119509fb98dae59c89220e7e9152b6a9b1245eed579cced742bed9279eaad80f08a45ba55e98b4e078e7b7a3b39bd9d9cf9f0f44ee25ed14c7d21d6b8e34a5b9846ecb1a53559f255fd1cd44fb9473007a00ced6d4769282aef41117c0dcc2b855751e3af01a651ef1c5c7db838bb38f1cf261f2e4e35d122b61b243b1ef1202c62224ed9d2dbee36b526d4dbb34f33fffae4f65c4100e1a541ac080771d417699f548069cb02211e22f3bacad36d66de12e8e3c0c9740c0d6118802dc2c539d8279a82ef8bad18642107440e0e22b60493f7bf5b9e332f055b0c140039e91c131cbe7492148ce8e7630316b48f60ce8720deb2499ea7b9a7262850201a5e1e3ca8f93903564db47dee43e7e1dbefa9bfbf668f115f3151787a2a4b90bdbc74f14775b68782db8fb69b4c60671706a2b1f40311723ebecdb70c981b6cadff993d09fd2e9d89341763cfede2c68fdd4e07cffcf7c4edf4d55266e50d2f3cb66349d17576b833850068c9a4b097ffe2d228f7d851a35d1a0eeff4f7b98e0888dd32de8ab57c31d4061e638fc02d5e466ec82678e49bed663c727efed9391caac54501cc8103fa317a1b80aca4893c2aea002d90c63be68168f3b0908b3863398b1c2e9cd89ff917b39bc97b18d51785bf818d772a4c220762df9647381d3d84b2318979f2199b4756a3e07f32e7e7b146bdca75ee365980f31781cf56f025ecf3d87181f4a88010b38e5c1e98762df7076625f1dc7ce1769c4038a8db6366319ce6216cee23f13cb52ac01c69a282b8807f16298a8243c542d0f9fb680b1c08c4dd7710554a6b8e46129470ddd9f989b3e1628346a4757f0a6f98aa507cc8d1ac81a3a556b3c5c43a54b4b549f1e2d9aa3180451073305de0596f0bd0778e6c7725024b384cf07f2579e592f036f53fde4caf2e3f39ff27df4ec194dfea97c9df4f2ff5f3d5f497e9e5e5f463d719a647c3a17568d0bd8c08ea1229f1a00e0e3065c1a63c38f9dea76d1305eb3d241a5ed98c70c1cf093dddcf6396a49ea26704140a41a29f6abb32c420accf2e6ec0ac4d6fccfe6eceecddea4d499045fe74dc5cdd2ca4c8c893208eab03c33815ac3eb0ca829a6d348326a9af9c17e59f78eaf0c1b175d0317778e2183fc9667fc91ba487455f2a0488004421b491c7d9a0695c6ae5c9ca910bd5c48f46692dfd24c037f291c092652d9543410a35b62a9e7d2aa5a94686d4847897c39c7f076e1a1e1ed61486021ec1896c01b3c801e72f889d224d63679b04bb80436c024a813642b8d922260ab5ad0c499b441c2dbaf0b234e6e1534dc46418d75f31080e448134f148ac280ea2185560276c41b6cb5766de4137d67047380e9c21780d14f1467cb964b970ab64a3f86b9f4cd339e2e2344a12bdaa8f6b6b4a07d4c953202e1744e33048d28423d568170f097a7d1514602b103df11cac196cc9734fefce4efc0f17b38b779713edd1b8848feb6a52542628e7a77dca2ee551cdfbc05c8043a7ae7024aba0b06a9107c583e09085c0876476e334801e2d598d6823dbfa72bc4f7eae76f1e5c9dfbbaa0f86339e91db0eee873bef34399a87f72e52d39de366b403dd314614fbf12f93037067feecf6e4f6e214ffbc9f9cb92d26554e5b00581f684313550600f305e489412099b07890633cb319e8a11d32737ec11e2523e43cf33a75169074527b4306c4d935ee43dd02e10d8cdc815304410f69194d9e34e72b546e3e760877de0745bd317ac956698af05550f7ae26a87e5f3c1508a76d6dd871bac4c5bd32fe8b5816a74fbe74d54d78a65a01b6db6977dff58f671801043f62988149731fb3230698dd41105fb339451f42795ed3344874a56d28d4f6837cb5f362b60ac2271f3d25817b6519aea6d6fa57e78c2d836d5c18790d120723539d23036bc7fec38952921158f50fb02a0e44fb0ea9160ab5f07c3179d297966683a6fd9ea27fd864afb74d284aed6d05a348a2d70b21a605b3b8536f6bb0556e191976e6e688441ee2b19888c4a2cf26ea0307b2248233ebf5f2b4b7e009462130857e753a1503d6752038064581e06c8234d90ac20a3d5438576962797b2f2e2c572143567a0d2c162fcf174f1bc4c3d5f85520ec5d4b0a69e5a1d783404a4773b2a1d8644b61023cb1deb4449c9561f024676a5aea13b11e2dbaaad3d119867fec70b4dcabdcc66b8094b902940c985f4b2b28117675afcd0aa4f0c197a984ca7b1705ba99e38599f2b776f9a4dc0860f62f2e7227045a26d5758cbf909697a7fec9e525769de2ebf9f4b709bc94846d1e48abe583f9387d8f913b6eb570046d363bf74fa75757e07702bd6064dd6ed606c0226ee7d9d00b8245157522d5f4965b74718dabc12b21f12ee7b7b3340cb9fe842c77418cf78e7ecf1a87ec52c6982c2ae6f9fcc3a31165b7d0af4c0a522b46af5574222c57f52ae3e009c2118dbaed6a92c2ea349acbec6522e45a728c542278f825b528b44533e2eae31f08fd10f385fefbfd916b910e8052d8b0c7b5552ac978b69757bf7a34c538b755fd12317294e198d14ca36ef14a9fb4eeb7d36040f88b4cf328ff15d06cbc19fcad67f508dbb13ae0edb9dd32ba92ac2a0180b12146868283442abb02be35e151455652fa1ea7819b421b7c41bf36420108ba6a04230fc834e980003794e818dab171adfaf57bd0424bd160847d6aa681e4e9f98dd764008371d78a4264be4c6a3288f105c4547b420f89a1e2ff34f1d162fb2a61ae0210909be089fc5893556a8952aa0c5f93a483af05823aaf6b22aefa0095dd6f267e5ac34a4cee2341481360f60e7889d2f9ce82b1c451fbd39e3cca30a968d044c7742fd7079f2bddc030213cf209fb7807b7668f9ed2532d8a4f13492bbee7caa6256c8ca9258416008486994da912e5e7426814f108af3b680cf8abcd3045ee8972c10ea1ac3c69b54745e0fee63338521e32cc7898fea0b322a5078489a53a2e254f9619a052ef9a791dcd1c992fd3532a49a97751b986d14e7609519d70d740900328b549e1cae5c58789fff1e2f66a329bf93793ffbe9bcc6e41ab7c29014b6f5e92d94079d9052f8968a010730b00b307f1fbc6d0f96bd7901eb7c1b3965626e1962646c64f748e5ea7926b7eed5295d8a45c52efc90a52e6cf92d268f51f59b8f3945bde080fba55c29acc1005013ed006a3403b1d23936d941c5511238b97031ace9365ea76258b80761abbdb62d9fbb13d0f97a70f289e2aa9460954507b59cc0b305d4cc7ddcb38580969d5ea49b3d3cbe9e4ef93d37d49459ad992502bd15fdaf82f23447ef065193dbf7607f8b3e191a09c6d7f09de6210c75eeefe0f4444102f1fff2ebef37e8fbeebfc9bf46aca6de27546ffb7afe5f1965145a7cbf300aa7948b92ead5c3dab5a5f35c314c386a99972e6a04565907771a64d09258b360bbedaa65b1da8531a99b4e83d1e0a69147a006542e707fe09becb73f35c07763aeadc0f29a980abc1e3bc8986846a3061a0d1428c7155e009905f426ac9594c445770600db57ed522b94e0fac23605a8e23db822848181de73fb1e4a08bb794a0b0c11d3008b815da7f71c1c73ed63bd2c4cb524e972e12d8fdd1dcde0b9c067ae7f05b6a5e1af25663ea76eb590417840f9730b83eabb3ddb19c2f9f7c5a11ec3246ff568a56fb1be6b2f73ba7d8663125f3dac2228a312bc95d157e752a9289773cb89274721ade0b8cb8af6e559296da2ddaccf5d500b931416497e098cc5bdd87a9f8d36ddba8057d2adb526fde3caa0bf14a76c57657ac1dd6775375bb221e06e81a4ac455d6106d5c7bf657dd9a10747780a605cfd61c3db22589c9c8f0ad92185705e435c6b0d2a9987e91b7c39895a6d11d93654e0bf260fd6001f14a082a149112e3fa9dba510c02933fad610c4d2c8956d19f4a474947b5ea1cb347bca1767e0137e32a2d7ec1c3a5cbd8ba9f8e0b1bf7d99d5c4d2757b7ee4b9e7dfd72d70dcaede2d38272b93b2ef842e614904eaa98c49106be7afb45289484c310045c2c1f1cec0849e7191a010321cb8eff0201538e14261c81e8b8fde336235b390883c077185abaedd98e6f970779e26d9a853a3403492d50e72ae557a82c2d8c397fdbb7c25619df612bd511f55b2e6b741707174666c13c1923e88e7d3712e76f1b9182a711c1900922a4ae6337f024a5891e6165869837ecaf89dbf95b8b231ad726ca1c489aa1e78554a38caea213b4694ae98b5068baff1a9646ddf304e3629f120e5e2d65ab53c355a71afb157654db376ee768cbef9ededd4e6e501bfc97c9fdc8b93597111334f7fbb334b3bb6b0cc7c0a1027f4d54b3866eaf67c52e3de5a99618cf3bd5fdc21f8cbfbf79c718fd552e65acdb731930be9a36898c16395a243b89627b898918a0b6c7412ad8832799f8c938e567c1f7c33f092b74368d27bc7811f2683fd8443cd72fcbec6b405d12219718d31664010104039439432524b200cb6ce6cd285bdc13da73e75fcc2c992ae091bfe3ec4199f53dd490576c78e812ad0cd1ea348a2e4c660527761dccbaa08653dad920e87e3d9f502f0154698d34745f974150b8ebaa087bc78a897d22470719986e395405ad83c470a81ed6e417c29553bb38430609651554e5aaacb22f9c66882d47abab46f23a3459644f4dfd5819dc6d869903eff4120b75f196d8bfbe38f33f5c4c3e8edb0f725f846941d05138401abf4c9f6f00767b71faeb6c2fb882879f85b9fa5ce43c5a310ca7b0c4b90fbfb19c75dd666a07aad811294f09e1cebdfb8ea6bb73a9832a549790fbb436589d709b63718627d36bd2ca00832ef2f433c3ab02274e93153c151c8c60b106df228c39c33bb1d4296b495dabf8e41fc3585d35afe80657a25d7a3ed88a85788d1aea72521fab51dd8e6d63334c6a3684d2d2819a75400ec778855f4aa0182760b324e78dc31596abc54b3cf131fceb123ee37b5a561b31fd8206ec15173b12817bec47cf8f6a512c75bdef12a7eab92188d2734389f44d61aec96d12afa93f682ebad2d3b2a32790a4bfee02c76d114418fc0a5174db0550adf44a1174f709de0b60b4e83d573d1b01267713e0ae65a53755df037d7b48dfde6ea4ca8d0bac2e744faec189f80091c5ec1cacf319decef89727ef7c4cd3d4c3185df74c913496ff63cdb3ae0e31b5cb58ec705c712450a6620e7e8b95c33b7cfbe3b0061e3d96ad34eb52456e544564b22b0ba4411ba0c1b73266a6a99e7d5d6cb1b08f52b3cd3c9b124139a63115c90583bf10bde1018f057dc128c2d433d26d34ec1ff58f0efbf83d03f6c81a1deca1da65ba62213a356a6cca552ccb7ebcd7e4238d2b36e6789fe9d9b34aba909f5ef8868713b19fb11d53566286983a93bdfba0f2635f6cb82d85ba50199b01ec2adbfa5b4992f7d777aa61112de1fdddddecb9b50e8910e3e047afa413eae76fe854ea1f0394c75baa8bd7a5634d8ab952e5d164977ab9c7fc9be0134cd8436867b147a39fbe09086ad2bd7cac0a6dea64c45b57e228ed285773f1ea22c052ac75dfcf8a005aa7eebb43a8c3c18b789eacf05b1774421984ace0dea1e6a870a306d33ecc4458e57d58ba60d5723c53e5b5ff320c3f0680018dc0e435dbaa5fcb3c044961573e356e84f6973ed56f6a10941513f98d5262190cbd14353d95d73326cf27096ba96eca53d1c75b94efabc9b88c076a05660dd75c1f178f46209f093852f3b290bba2594caca6eadb2e2f7ebba044d66472738a06e7e6fad4dd07bfc803082ab1f09d3ea99120b4a2948c8fda21271f4ac22722ed05a8bf5392524c2566f67d5ee342c99639787dc5e74ef346012a9e140a5fc18ba7b67a45cdebcef8955250395ffc7ca46ff77bf831c2e1d01f0ecd3fe767b3085d9447e0171f0e1da58a9c982d0b752fb02b3f9e74b5434f0ef5ab1c7abd4b5f4e922eb24935ed0ff26bc597dabd91f915597187aef682e7c55a6dbfb40000562e07a79b04995863ade57eafabdbb46a64a26561abfa9c4279e123eb4890d36d048856ad4be3501594bf7a3185623b40a403dd59bc129889534b1ad1a509628c0f7a31dd0872261d491205c25e3534c4480e0799d4aaa2badb91cc01960b5740bfe0c2361652fd95f94487d1bcda5f261fca316f9af0a8fdd046a3d4780d9d55a64e2c6548114aadbfb10cdd1ee20d8aa9e0c712150908333d32b6a29b7ceb78ba44d7aede54c378aaf6aecdf556fe05620dd0bcc49c605c826465121c78478c377fcd3a28596348558b2aeb671da44cfe95259fe41fc8c784a907952bc3dabe54353d34cab4298348de672f44070ab443108b7fbe6e4ca51a5d69b3d19eabbad328253d5a7e388d0acb43322074f040c656d7d9e4c3d5dde5259035c8f0c3475f7eeba23ef4c2c48f7e041d0b7de3d15b3b057b7d73f1e1e476e2cf4ea7d713fff47c72faab7f73f2912a1ff2107c1a44a62fa3b2900a10218689008eee926fb299e5b9d50c6fcf5559aec1d2454f9a05ac7437d66b4b9d4d8e86b30cc011292bf6550ed5d2c4162e9d964b0515f1eb7cf9bcee5ec85e3b62792981a9844d4e5299b6f9fe745ab3f69d1566cd32613f97694ce86bdc94bd16429fca7db0a803417dd1575acf1584e55d00e25b017baf7504f97c20217350d7f79fd9d35c5713c9fcb2acfe728981e110ddcebce16d9be32cd4716ac7bd9647fc86cc925d90983132987b2d775f34e7e8a3de9f3792e72749241361d56f0467d3d35f3d5cfaa5cf04ad8f7f34ecb2e04fb7d43e19d4cdaa0c502fb1f7eb164d5fa48c2528f2d39d36dfec2bb9b08a0ca89cd80bd56172081c7f0a22160780a5fa9e8a96a81ef082c1daec755fabecfb48616ff05afb4e45ae550b025acda41e697fb1f27e7a35693adc7a64f19052bed42f2da2be5c93f3efa58ec5dfede2ae211111cb4f6da4989a8cacd9e100f5e3e08f7481fffa596b65f55763ed97c082f9dcd0b51f51b991b8d0ff9d82634d6ef97846c67c3a3785fcd5becfaf7e3a5305f4f51b98da0d8a397be9db6a0fa053fdc4857c0c920f9d57a7432cbef2c9554265282d214a0dcb072b42d95f3cdaaeead669acfe078657d6a0d684a78c316370ee142453a2ca1e33aa200112ac59acd502e98ff1d793d73a3d2ee3f2ea15ad7422a876720611b14f81abffcbf4c67f8f9f805dbcbf9afef28b7426aa29ae3a50d9af7328163b7e4ba961f79f4d8259dace90a33563841dc45e2d136024feb1c1e66c13f004534765e6cc33bcd24316eb388381331afeed6f3fa93b3f1d5dc050ed3adb8896b73fc78eed846bf3800efe085121a75c5ab4e39a81b3014a2be24b2b829502da0e91a1d42f68283151bc2dd6108cfc4929354c975e4faece2eaedefb77b3c98dfb6cca0161d35ae8c374b3416e1e9bffaaa87f92afb6981dbfc6b75cc9931ad70fa208ab436980e7a21105360ad729fe4f0d63cf7c7461bce8ce4bd36b35bc26aec05855cf209c708e966cbea421fd8d7255d59ad6775a7689040dadaea344a45246d4f83f136a75076d601aff6d02d217b0f3c929f57d42cef791dabeaff093a43ff87f03c6e3a9724a0000'})

CL417_CPU_LIVE_PY
