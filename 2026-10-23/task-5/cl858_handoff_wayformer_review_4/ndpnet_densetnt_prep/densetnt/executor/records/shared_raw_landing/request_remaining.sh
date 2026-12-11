set -eu
nvidia-smi
CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 python3 -I -S -B - remaining <<'WOMDLANDING'
"""Publish the bound train source on the owner SSHFS mount, one file at a time."""
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import time
import uuid

MOUNT = Path("/home/thsxw/labdrive_home")
DEST = "ndpnet_densetnt_womd_train_20261202"
RAW = Path("/mnt/evo/thsxw/womd_train/raw/training")
MEMBER = Path("/home/thsxw/mtr_formal_241/membership_v1")
MANIFEST = "SHA256SUMS_RAW_TRAIN.txt"
RAW_SHA = "a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c"
CERT_SHA = "59c1e75c329131865934d3204c1aff87a2f5018a3def2d47d10a79c4e8c14b15"
CHUNK = 4 * 1024 * 1024
CAP = 48 * 1024 * 1024
FIRST = "training.tfrecord-00008-of-01000"
DIR = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW


def checksum(stream):
    value = hashlib.sha256()
    for block in iter(lambda: stream.read(CHUNK), b""):
        value.update(block)
    return value.hexdigest()


def inputs():
    raw = (RAW / MANIFEST).read_bytes()
    cert = (MEMBER / "complete.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != RAW_SHA or hashlib.sha256(cert).hexdigest() != CERT_SHA:
        raise ValueError("source manifests differ from their approved references")
    rows = json.loads(cert)
    member = { "complete.json": CERT_SHA, "membership.jsonl": rows["membership"]["sha256"] }
    for seed in ("20261006", "20261007", "20261008"):
        member["order_" + seed + ".jsonl"] = rows["orders"][seed]["sha256"]
    shards = {}
    for line in raw.decode().splitlines():
        sha, file = line.split(maxsplit=1)
        name = file.lstrip("*")
        if not re.fullmatch(r"training\.tfrecord-\d{5}-of-01000", name):
            raise ValueError(name)
        shards[name] = sha
    if len(shards) != 100 or FIRST not in shards:
        raise ValueError("unexpected training manifest")
    return member, shards


def publish(src, directory, sha):
    name = src.name
    try:
        existing = os.open(name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=directory)
    except FileNotFoundError:
        pass
    else:
        with os.fdopen(existing, "rb") as f:
            if checksum(f) != sha:
                raise ValueError("previous destination hash differs: " + name)
        print("VERIFIED_EXISTING", name, sha, flush=True)
        return
    temp = "." + name + "." + uuid.uuid4().hex + ".part"
    fd = os.open(temp, os.O_EXCL | os.O_WRONLY | os.O_CREAT, 0o600, dir_fd=directory)
    start = time.monotonic()
    size = 0
    digest = hashlib.sha256()
    with os.fdopen(fd, "wb") as out, src.open("rb") as source:
        for data in iter(lambda: source.read(CHUNK), b""):
            out.write(data)
            digest.update(data)
            size += len(data)
            delay = size / CAP - (time.monotonic() - start)
            if delay > 0:
                time.sleep(delay)
        out.flush()
        os.fsync(out.fileno())
    if digest.hexdigest() != sha:
        raise ValueError("source stream differs: " + name)
    with os.fdopen(os.open(temp, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=directory), "rb") as f:
        if checksum(f) != sha:
            raise ValueError("NAS read-back differs: " + name)
    os.rename(temp, name, src_dir_fd=directory, dst_dir_fd=directory)
    print("PUBLISHED", name, size, sha, round(time.monotonic() - start, 2), flush=True)


def main(mode):
    if mode not in ("first", "resume", "remaining"):
        raise ValueError(mode)
    member, shards = inputs()
    mount = os.open(MOUNT, DIR)
    info = [r.split() for r in Path("/proc/self/mountinfo").read_text().splitlines() if r.split()[4] == str(MOUNT)]
    dev = os.fstat(mount).st_dev
    if len(info) != 1 or info[0][2] != f"{os.major(dev)}:{os.minor(dev)}":
        raise OSError("opened descriptor is not the owner mount")
    r = info[0]
    if r[r.index("-") + 1:r.index("-") + 3] != ["fuse.sshfs", "thsxw@140.112.28.100:/home"]:
        raise OSError("unexpected NAS source")
    if mode == "first":
        os.mkdir(DEST, 0o700, dir_fd=mount)
    root = os.open(DEST, DIR, dir_fd=mount)
    if mode == "first":
        for sub in ("training", "membership_v1"):
            os.mkdir(sub, 0o700, dir_fd=root)
    training = os.open("training", DIR, dir_fd=root)
    membership = os.open("membership_v1", DIR, dir_fd=root)
    print("BEGIN", mode, "pid", os.getpid(), "mount", r[0], "destination", str(MOUNT/DEST), flush=True)
    if mode in ("first", "resume"):
        publish(RAW/MANIFEST, training, RAW_SHA)
        for name, sha in member.items():
            publish(MEMBER/name, membership, sha)
        publish(RAW/FIRST, training, shards[FIRST])
    else:
        for name in sorted(shards):
            if name != FIRST:
                publish(RAW/name, training, shards[name])
    print("END", mode, flush=True)


if __name__ == "__main__":
    main(sys.argv[1])

WOMDLANDING
