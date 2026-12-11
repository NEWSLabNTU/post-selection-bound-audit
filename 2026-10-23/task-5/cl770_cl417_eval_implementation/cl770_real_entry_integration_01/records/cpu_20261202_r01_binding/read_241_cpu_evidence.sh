#!/bin/bash
set -euo pipefail
umask 077
test "$(id -u)" = 1000090
test "$(hostname -s)" = newslab-server-241
test "$(realpath -e /tmp)" = /tmp
py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
test -x "$py"
read -r exe_sha _ < <(sha256sum "$py")
test "$exe_sha" = '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
export CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 LC_ALL=C
exec /usr/bin/timeout -k 10s 90s /usr/bin/nice -n 10 "$py" -I -B -X utf8 - <<'CL770_REQUEST_PY'
SITE_ROOT = '/tmp/cl770_cl417_real_entry_integration_01'
RUN = 'cpu_20261202_r01'
PLAN_SHA = '4724fbe6459d0644d833ea86ffae9daedaf0abadfd66bc41b5317781d72626f1'
TRANSFER_LIMIT = 50331648
FORENSICS_LIMIT = 536870912

import base64
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import stat
import sys
import tarfile

def need(value, reason):
    if not value:
        raise ValueError(reason)

def sha(data):
    return hashlib.sha256(data).hexdigest()

dest = Path(SITE_ROOT) / RUN
for part in (dest.parent, dest):
    info = part.lstat()
    need(stat.S_ISDIR(info.st_mode) and info.st_uid == os.getuid() and stat.S_IMODE(info.st_mode) == 0o700
         and part.resolve(strict=True) == part, "readback directory identity changed")
plan = dest / "records/acceptance_plan.json"
need(plan.is_file() and not plan.is_symlink() and sha(plan.read_bytes()) == PLAN_SHA, "readback plan changed")
records = dest / "records"
root = records / "target_acceptance"
need(root.resolve() == root, "readback scope escaped")
files = [path for path in (records / "target_harness.stderr.txt",) if path.exists()]
aliases = {}
for directory, subdirs, names in os.walk(root, followlinks=False):
    folder = Path(directory)
    need(all(not (folder / name).is_symlink() for name in subdirs), "unexpected directory alias")
    for name in names:
        path = folder / name
        if path.is_symlink():
            target = Path(os.readlink(path))
            need(path.is_relative_to(root / "alias") and target == root / "unadmitted.h5", "unexpected generated link")
            aliases[path.relative_to(records).as_posix()] = target.relative_to(records).as_posix()
        else:
            files.append(path)
members = {}
buffer = io.BytesIO()
total = 0
with gzip.GzipFile(fileobj=buffer, mode="wb", filename="", mtime=0) as compressed:
    with tarfile.open(fileobj=compressed, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for path in sorted(files):
            relative = path.relative_to(records).as_posix()
            info = path.lstat()
            total += info.st_size
            need(stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid() and path.resolve(strict=True) == path
                 and total <= FORENSICS_LIMIT, "wrong evidence file or total exceeds scope")
            blob = path.read_bytes()
            members[relative] = sha(blob)
            row = tarfile.TarInfo(relative)
            row.size, row.mode = len(blob), 0o600
            tar.addfile(row, io.BytesIO(blob))
archive = buffer.getvalue()
need(len(archive) <= TRANSFER_LIMIT, "evidence capsule exceeds authorized transport cap")
head = {"archive_sha256": sha(archive), "archive_size": len(archive), "plan_sha256": PLAN_SHA,
        "files": members, "aliases": aliases, "source": str(dest), "total_file_bytes": total}
out = sys.stdout.buffer
out.write(b"CL770_EVIDENCE_V1 " + json.dumps(head, sort_keys=True).encode() + b"\n")
out.write(base64.encodebytes(archive))
out.write(b"CL770_EVIDENCE_END\n")

CL770_REQUEST_PY
