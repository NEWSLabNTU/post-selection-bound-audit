"""241 CPU staging only. Input bytes are embedded by build_cpu_request.py."""

import base64
import gzip
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import socket
import stat
import subprocess
import sys
import time

ROOT = Path("/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r1")
UID = 1000090
MIN_OUTPUT = 154294967296
MIN_RECEIPTS = 268435456
TRANSFER_LIMIT = 32 << 20
FORBIDDEN = (
    "control/approval.json", "control/site_lock.json", "control/launch_hold.json",
    "records/controller_ready.json", "records/launch_handoff.json", "records/attempt_started.json",
    "mx_shadow/code", "mx_shadow/runtime",
)


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode(obj):
    return (json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n").encode()


def observe(event, payload):
    print(json.dumps({"event": event, "value": payload}, sort_keys=True), flush=True)


def sync_directory(path):
    fd = os.open(path, os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def safe_directory(path, *, owned):
    st = path.lstat()
    require(stat.S_ISDIR(st.st_mode) and path.resolve(strict=True) == path
            and (not owned or (st.st_uid == UID and not st.st_mode & 0o022)),
            "unbound directory: " + str(path))
    return st


def write_role(root, relative, data):
    path = root / relative
    for parent in reversed(path.parents):
        if root not in parent.parents:
            continue
        if not os.path.lexists(parent):
            parent.mkdir(mode=0o700)
        safe_directory(parent, owned=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o400)
    with os.fdopen(fd, "wb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    fs = path.lstat()
    require(stat.S_ISREG(fs.st_mode) and fs.st_uid == UID and fs.st_nlink == 1
            and (fs.st_size, sha(path.read_bytes())) == (len(data), sha(data)),
            "readback differs: " + relative)
    sync_directory(path.parent)


def decode_bundle(encoded, inventory):
    with gzip.GzipFile(fileobj=io.BytesIO(base64.b64decode(encoded, validate=True)), mode="rb") as compressed:
        flat = compressed.read(TRANSFER_LIMIT + 1)
    require(len(flat) <= TRANSFER_LIMIT, "bundle exceeds the CPU transport cap")
    require(sum(row["bytes"] for row in inventory.values()) == len(flat), "bundle length differs")
    cursor = 0
    files = {}
    for relative, row in inventory.items():
        rel = PurePosixPath(relative)
        require(not rel.is_absolute() and ".." not in rel.parts and len(rel.parts) > 1
                and rel.parts[0] in {"control", "fixtures", "inputs", "staged"}
                and str(rel) == relative and relative not in FORBIDDEN, "unbound bundle role: " + relative)
        end = cursor + row["bytes"]
        data = flat[cursor:end]
        require(sha(data) == row["sha256"], "bundle digest differs: " + relative)
        files[relative] = data
        cursor = end
    return files


def free_bytes(path):
    st = os.statvfs(path)
    return st.f_bavail * st.f_frsize


def closed_synthetic_predecessor(root, boot):
    # The exact stdlib-only child blocks on its own pipe until this host records its birth.
    code = "import sys; sys.exit(0 if sys.stdin.buffer.read(1) == b'x' else 2)"
    with subprocess.Popen([sys.executable, "-I", "-B", "-S", "-c", code], stdin=subprocess.PIPE,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                          env={"PATH": "/usr/bin:/bin", "LC_ALL": "C"}) as child:
        proc = Path("/proc") / str(child.pid)
        first = proc.stat()
        stat_line = (proc / "stat").read_text(encoding="ascii")
        ticks = int(stat_line.rsplit(") ", 1)[1].split()[19])
        view = os.readlink(proc / "ns/pid")
        own_view = os.readlink("/proc/self/ns/pid")
        require(first.st_uid == UID and own_view == view and ticks > 0, "synthetic predecessor birth differs")
        child.stdin.write(b"x")
        child.stdin.close()
        require(child.wait(timeout=5) == 0, "synthetic predecessor did not finish")
    first_gone = not os.path.lexists(proc)
    time.sleep(0.05)
    second_gone = not os.path.lexists(proc)
    require(first_gone and second_gone and Path("/proc/sys/kernel/random/boot_id").read_text().strip() == boot,
            "synthetic predecessor not independently visible as gone")
    before = {
        "shadow_predecessor/code/job/job.pid": (str(child.pid) + "\n").encode(),
        "shadow_predecessor/code/job/terminal.json": encode(
            {"state": "completed_finished", "result": {"terminal_state": "finished"},
             "scope": "synthetic_cpu_fixture", "returncode": 0}),
    }
    for relative, data in before.items():
        write_role(root, relative, data)
    receipt = {"attempt_id": root.name, "state": "GONE", "host_pid_view": own_view, "boot_id": boot,
               "birth": {"pid": child.pid, "ticks": ticks, "uid": UID, "namespace": view},
               "two_proc_directory_absences": [first_gone, second_gone],
               "files_sha256": {relative: sha(data) for relative, data in before.items()}}
    write_role(root, "records/predecessor_exit.json", encode(receipt))
    return receipt


def stage(encoded, inventory, deploy):
    require(socket.gethostname().split(".")[0] == "newslab-server-241"
            and os.getuid() == os.geteuid() == UID,
            "unbound host or account")
    require(os.environ.get("CUDA_VISIBLE_DEVICES") == ""
            and os.environ.get("NVIDIA_VISIBLE_DEVICES") == "void", "CPU environment differs")
    for parent in reversed(ROOT.parents):
        safe_directory(parent, owned=(parent == Path("/home/thsxw") or Path("/home/thsxw") in parent.parents))
    require(not os.path.lexists(ROOT), "target already occupied; preserve evidence")
    require(free_bytes(ROOT.parent) >= MIN_OUTPUT, "output disk below the bound 4 GiB plus floor")
    files = decode_bundle(encoded, inventory)
    ROOT.mkdir(mode=0o700)
    sync_directory(ROOT.parent)
    safe_directory(ROOT, owned=True)
    for relative in ("records", "mx_shadow", "inputs/nominal/train/cl417-ab-pure-synthetic"):
        (ROOT / relative).mkdir(mode=0o700, parents=True)
    for relative, contents in files.items():
        write_role(ROOT, relative, contents)
    bound_rows = []
    for row in deploy["input_roots"]:
        h5 = ROOT / row["h5"]
        alias = ROOT / row["link"]
        h5_stat = h5.stat()
        require(h5_stat.st_size == row["bytes"], "actual H5 size differs")
        alias.symlink_to(str(h5))
        linked = alias.stat()
        require(os.readlink(alias) == str(h5) and alias.resolve(strict=True) == h5
                and (linked.st_dev, linked.st_ino) == (h5_stat.st_dev, h5_stat.st_ino), "actual H5 alias differs")
        sync_directory(alias.parent)
        row["mtime_seconds"] = int(h5_stat.st_mtime)
        bound_rows.append({"h5": str(h5), "link": str(alias), "device": h5_stat.st_dev,
                           "inode": h5_stat.st_ino, "size": h5_stat.st_size,
                           "mtime_ns": h5_stat.st_mtime_ns})
    for relative, want in deploy["files"].items():
        require(want == inventory["staged/deploy/" + relative]["sha256"], "deployed staged digest differs")
    deploy_bytes = encode(deploy)
    write_role(ROOT, "control/deploy_inputs.json", deploy_bytes)
    boot = Path("/proc/sys/kernel/random/boot_id").read_text(encoding="ascii").strip()
    predecessor = closed_synthetic_predecessor(ROOT, boot)
    output_free, receipt_free = free_bytes(ROOT / "mx_shadow"), free_bytes(ROOT / "records")
    require(output_free >= MIN_OUTPUT and receipt_free >= MIN_RECEIPTS, "insufficient site space")
    for path in FORBIDDEN:
        require(not os.path.lexists(ROOT / path), "unexpected launch or scope artifact: " + path)
    mount = subprocess.run(
        ["/usr/bin/findmnt", "-n", "-o", "TARGET,SOURCE,FSTYPE,OPTIONS", "-T", str(ROOT)],
        capture_output=True, text=True, check=True, timeout=5,
    ).stdout.strip()
    result = {
        "state": "CPU_STATIC_STAGED", "root": str(ROOT), "uid": UID, "boot_id": boot,
        "site_host_pid_view": os.readlink("/proc/self/ns/pid"), "mount": mount,
        "output_free_bytes": output_free, "receipt_free_bytes": receipt_free,
        "inventory": inventory, "deploy_inputs_sha256": sha(deploy_bytes), "fileset": bound_rows,
        "predecessor_exit_sha256": sha(encode(predecessor)), "live_scope": "PENDING",
        "readonly_fixture_and_source_mounts": "PENDING_PRIVATE_SCOPE",
        "protected_path_visibility": "PENDING_PRIVATE_SCOPE",
    }
    write_role(ROOT, "records/cpu_static_stage.json", encode(result))
    sync_directory(ROOT)
    observe("CPU_STATIC_STAGE", result)


if __name__ == "__main__":
    stage(*BOUND)
