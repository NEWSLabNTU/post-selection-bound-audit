import hashlib
import json
import os
import pwd
import stat
import sys
from contextlib import ExitStack
from datetime import datetime
from pathlib import Path


ROOT = Path("/home/thsxw/cl820")
MOUNT = Path("/home/thsxw/labdrive_home")
LAB = MOUNT / "cl820_sample1024"
LOCAL = ROOT / "sample1024"
SOURCE = "thsxw@140.112.28.100:/home"
FILES = ("0.h5", "file_list.pkl")
CAP = 15 * 2**30


def emit(event, **data):
    print(json.dumps({"event": event, "time": datetime.now().astimezone().isoformat(), **data}), flush=True)


def mount_id(fd):
    lines = Path(f"/proc/self/fdinfo/{fd}").read_text().splitlines()
    return next(line.split()[1] for line in lines if line.startswith("mnt_id:"))


def lab_identity():
    matches = []
    for line in Path("/proc/self/mountinfo").read_text().splitlines():
        before, after = line.split(" - ", 1)
        fields, filesystem = before.split(), after.split()
        if fields[4] == str(MOUNT) and filesystem[:2] == ["fuse.sshfs", SOURCE]:
            if f"user_id={os.geteuid()}" in filesystem[2].split(","):
                matches.append(fields[0])
    if len(matches) != 1:
        raise RuntimeError(f"Expected one owner SSHFS mount, observed {matches}")
    return matches[0]


def clone_file(parent_fds, name, expected):
    digest = hashlib.sha256()
    size = 0
    with ExitStack() as stack:
        destinations = [stack.enter_context(os.fdopen(
            os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=fd), "wb"
        )) for fd in parent_fds]
        while size < expected["bytes"]:
            chunk = sys.stdin.buffer.read(min(2**20, expected["bytes"] - size))
            if not chunk:
                raise EOFError(f"Subset input ended early: {name}")
            digest.update(chunk)
            size += len(chunk)
            for stream in destinations:
                stream.write(chunk)
        for stream in destinations:
            stream.flush()
            os.fsync(stream.fileno())
    observed = {"bytes": size, "sha256": digest.hexdigest()}
    emit("stream", name=name, observed=observed, expected=expected)
    if observed != expected:
        raise ValueError(f"Stream digest differs: {name}")


def check_copy(fd, name, expected):
    digest = hashlib.sha256()
    size = 0
    descriptor = os.open(name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=fd)
    with os.fdopen(descriptor, "rb") as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_size != expected["bytes"]:
            raise ValueError(f"Copied file metadata differs: {name}")
        for chunk in iter(lambda: stream.read(2**20), b""):
            digest.update(chunk)
            size += len(chunk)
    return {"bytes": size, "sha256": digest.hexdigest()}


def disk_bytes():
    return sum(path.lstat().st_blocks * 512 for path in [ROOT, *ROOT.rglob("*")])


def main():
    if (os.uname().nodename != "newslab-118-server" or pwd.getpwuid(os.geteuid()).pw_name != "thsxw"
            or os.environ.get("CUDA_VISIBLE_DEVICES") != ""
            or ROOT.resolve(strict=True) != ROOT or MOUNT.resolve(strict=True) != MOUNT):
        raise RuntimeError("118 identity or canonical paths differ")
    setup = json.loads((ROOT / "setup_complete.json").read_text())
    binding = json.loads(sys.argv[1])
    if set(binding) != set(FILES):
        raise ValueError("Subset binding names differ")
    planned = disk_bytes() + sum(item["bytes"] for item in binding.values()) + 64 * 1024
    emit("disk_plan", observed_bytes=planned, cap_bytes=CAP)
    if planned > CAP:
        raise RuntimeError("Disk budget differs")
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    mount = lab_identity()
    checks = {}
    with ExitStack() as stack:
        anchors = [os.open(path, flags) for path in (ROOT, MOUNT)]
        for fd in anchors:
            stack.callback(os.close, fd)
        if mount_id(anchors[1]) != mount or mount_id(anchors[0]) == mount:
            raise RuntimeError("Source mount ID changed")
        targets = (LOCAL, LAB)
        parents = []
        for target, fd in zip(targets, anchors):
            os.mkdir(target.name, mode=0o700, dir_fd=fd)
            child = os.open(target.name, flags, dir_fd=fd)
            stack.callback(os.close, child)
            if mount_id(child) != mount_id(fd):
                raise RuntimeError("Created directory has different mount identity")
            parents.append(child)
            emit("created", path=str(target), mount_id=mount_id(child))
        for name in FILES:
            clone_file(parents, name, binding[name])
        if sys.stdin.buffer.read(1):
            raise ValueError("Extra subset stream bytes")
        for target, fd in zip(targets, parents):
            checks[str(target)] = {}
            for name in FILES:
                observed = check_copy(fd, name, binding[name])
                emit("copy_readback", path=str(target / name), observed=observed, expected=binding[name])
                if observed != binding[name]:
                    raise ValueError(f"118 copy digest differs: {target / name}")
                checks[str(target)][name] = observed
        if lab_identity() != mount:
            raise RuntimeError("SSHFS mount changed during transfer")
    measured = disk_bytes()
    if measured + 4096 > CAP:
        raise RuntimeError("Local disk budget exceeded after transfer")
    result = {"binding": binding, "readbacks": checks, "lab_mount_id": mount, "local_allocated_bytes": measured,
              "source_files": setup["source_files"]}
    with (ROOT / "input_bindings.json").open("x", encoding="utf-8") as receipt:
        json.dump(result, receipt, sort_keys=True)
    emit("transfer_complete", **result)


if __name__ == "__main__":
    main()
