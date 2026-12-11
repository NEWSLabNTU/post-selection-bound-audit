nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec /usr/bin/timeout 30s python3 -I -B -S - <<'MY_ORIGINALS'
import base64
import hashlib
import json
import os
from pathlib import PurePosixPath
import stat

root = PurePosixPath("/home/thsxw/cl417_exposure/my_r3")
runtime = root / "runtime/cl417-my-s20261007-v3"
files = (
    (root / "code/job/terminal.json", 256 * 1024),
    (runtime / "runs/7c6db4d36cb24edea677b09ab14d1b18/run_record.json", 1024 * 1024),
    (runtime / "RUN_LINEAGE.jsonl", 2 * 1024 * 1024),
)


def read_at(path, limit):
    directory_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    directory = os.open("/", directory_flags)
    try:
        for part in path.parts[1:-1]:
            child = os.open(part, directory_flags, dir_fd=directory)
            os.close(directory)
            directory = child
        fd = os.open(path.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=directory)
    finally:
        os.close(directory)
    with os.fdopen(fd, "rb") as stream:
        before = os.fstat(stream.fileno())
        if not stat.S_ISREG(before.st_mode) or before.st_uid != os.getuid():
            raise ValueError(f"unexpected file type or owner: {path}")
        if before.st_size > limit:
            raise ValueError(f"file exceeds bound of {limit} bytes: {path}")
        raw = stream.read(limit + 1)
        after = os.fstat(stream.fileno())
    if len(raw) > limit or len(raw) != before.st_size or before.st_mtime_ns != after.st_mtime_ns:
        raise ValueError(f"file changed or exceeds bound: {path}")
    return raw


for path, cap in files:
    raw = read_at(path, cap)
    print("CL765_FILE " + json.dumps({
        "name": path.name, "path": str(path), "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "base64": base64.b64encode(raw).decode("ascii"),
    }, sort_keys=True), flush=True)
MY_ORIGINALS
