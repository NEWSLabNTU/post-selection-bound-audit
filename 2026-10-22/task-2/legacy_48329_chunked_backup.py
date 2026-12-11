"""Read-only remote tar streams, <=1000 files / ~32 MiB per recoverable chunk.

--plan only hashes local candidates. --run refuses to overlap the prior runner.
No remote archive, compression, installation or model execution is used.
"""
import argparse
import ctypes
import hashlib
import json
import math
import os
import shutil
import subprocess
import tarfile
import time
from pathlib import Path, PurePosixPath

BASE = Path(r"D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\legacy_48329_backup\2026-10-23T054838Z")
OLD_CONTROL = BASE / "data_size_backup_control"
CONTROL = BASE / "data_size_chunked_control"
ROOT_NAME = "data_size_learning_curve_v1"
DEST = BASE / ROOT_NAME
OLD_PARTS = BASE / ".parts" / ROOT_NAME
OLD_STAGING = Path(r"D:\Codex\2026-10-22\task-2\legacy_48329_staging\2026-10-23T054838Z_tarstream\data_size_learning_curve_v1")
HCACHE = Path(r"D:\Codex\2026-10-14\zhe-g\outputs\q1_subset_comparison_v1\inputs\h_cache")
MAX_FILES = 1000
MAX_TAR_BYTES = 32 * 1024 * 1024
RATE_CAP = 512 * 1024  # upper bound, not a throughput claim
REMOTE = "root@connect.bjb1.seetacloud.com"
SSH = ["ssh.exe", "-i", r"C:\Users\12254\.ssh\id_ed25519", "-p", "48329",
       "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes", "-o", "ConnectTimeout=8",
       "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=3", REMOTE]


def utc():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()


def atomic_json(path, obj):
    path = Path(path)
    tmp = path.with_name(path.name + f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def safe_rel(raw):
    if "\\" in raw or ":" in raw or any(ord(c) < 32 for c in raw):
        raise ValueError(f"unsafe path {raw!r}")
    p = PurePosixPath(raw)
    if p.is_absolute() or any(x in ("", ".", "..") for x in raw.split("/")):
        raise ValueError(f"unsafe path {raw!r}")
    return p.as_posix()


def manifest():
    hp = OLD_CONTROL / "REMOTE_SHA256SUMS.txt"
    sp = OLD_CONTROL / "REMOTE_SIZES.tsv"
    hashes, sizes = {}, {}
    for line in hp.read_text(encoding="utf-8-sig").splitlines():
        digest, name = line.split("  ", 1)
        if not name.startswith(ROOT_NAME + "/"): raise ValueError(name)
        name = safe_rel(name[len(ROOT_NAME)+1:])
        if name in hashes or len(digest) != 64 or any(x not in "0123456789abcdef" for x in digest):
            raise ValueError("invalid or duplicate hash entry")
        hashes[name] = digest
    for line in sp.read_text(encoding="utf-8-sig").splitlines():
        size, name = line.split("\t", 1)
        if not name.startswith(ROOT_NAME + "/"): raise ValueError(name)
        name = safe_rel(name[len(ROOT_NAME)+1:])
        if name in sizes or int(size) < 0: raise ValueError("invalid size entry")
        sizes[name] = int(size)
    if hashes.keys() != sizes.keys(): raise ValueError("manifest membership mismatch")
    return [dict(path=n, sha256=hashes[n], size=sizes[n]) for n in sorted(hashes)], {
        "hash_manifest_sha256": sha(hp), "size_manifest_sha256": sha(sp)}


def checked_local(path, entry):
    try:
        if not path.is_file() or path.is_symlink(): return False
        before = path.stat()
        if before.st_size != entry["size"]: return False
        digest = sha(path)
        after = path.stat()
        return (digest == entry["sha256"] and before.st_size == after.st_size
                and before.st_mtime_ns == after.st_mtime_ns)
    except OSError:
        return False


def reusable(entry):
    rel = Path(*PurePosixPath(entry["path"]).parts)
    candidates = [DEST / rel, OLD_PARTS / rel, OLD_STAGING / rel]
    if rel.parts[0] == "data": candidates.append(HCACHE.joinpath(*rel.parts[1:]))
    for p in candidates:
        if checked_local(p, entry): return p
    return None


def process_active(pid):
    if not pid: return False
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.OpenProcess.restype = ctypes.c_void_p
    handle = kernel.OpenProcess(0x1000, False, pid)
    if not handle:
        err = ctypes.get_last_error()
        if err == 87: return False
        raise RuntimeError(f"cannot establish prior PID {pid} is stopped: WinError {err}")
    try:
        code = ctypes.c_ulong()
        if not kernel.GetExitCodeProcess(ctypes.c_void_p(handle), ctypes.byref(code)):
            raise ctypes.WinError(ctypes.get_last_error())
        return code.value == 259
    finally: kernel.CloseHandle(ctypes.c_void_p(handle))


def group_chunks(entries):
    chunks, current, estimated = [], [], 10240
    for e in entries:
        overhead = 1536 + 512 * math.ceil(e["size"] / 512)
        if current and (len(current) >= MAX_FILES or estimated + overhead > MAX_TAR_BYTES):
            chunks.append(current); current = []; estimated = 10240
        current.append(e); estimated += overhead
    if current: chunks.append(current)
    return chunks


def download(items, key, state):
    remote_cmd = ("tar -C /root/autodl-tmp/data_size_learning_curve_v1 "
                  "--null --verbatim-files-from --no-recursion -cf - -T -")
    archive = CONTROL / "chunks" / (key + ".tar")
    if archive.exists(): return archive
    archive.parent.mkdir(parents=True, exist_ok=True)
    part = archive.with_name(archive.name + f".{time.time_ns()}.part")
    names = b"".join(e["path"].encode("utf-8") + b"\0" for e in items)
    list_file = archive.with_suffix(".files0")
    list_file.write_bytes(names)
    started = time.monotonic(); received = 0; last_status = 0
    with list_file.open("rb") as inp, part.open("wb") as out, archive.with_suffix(".stderr").open("wb") as err:
        child = subprocess.Popen(SSH + [remote_cmd], stdin=inp, stdout=subprocess.PIPE, stderr=err)
        state.update(ssh_pid=child.pid, phase="transferring_chunk", chunk_bytes_received=0)
        atomic_json(CONTROL / "status.json", state)
        try:
            while True:
                b = child.stdout.read(65536)
                if not b: break
                out.write(b); received += len(b)
                delay = received / RATE_CAP - (time.monotonic() - started)
                if delay > 0: time.sleep(delay)
                if time.monotonic() - last_status > 5:
                    last_status = time.monotonic()
                    state.update(chunk_bytes_received=received, last_receive_utc=utc(), updated_utc=utc())
                    atomic_json(CONTROL / "status.json", state)
            rc = child.wait()
        finally:
            child.stdout.close()
            if child.poll() is None: child.terminate(); child.wait()
    if rc != 0: raise RuntimeError(f"SSH/tar exit {rc}; partial retained: {part}")
    os.replace(part, archive)
    state.update(chunk_transfer_seconds=time.monotonic()-started, chunk_tar_bytes=received)
    return archive


def verify_and_publish(archive, items, key):
    expected = {e["path"]: e for e in items}; seen = set()
    stage = CONTROL / "verified_staging" / key
    with tarfile.open(archive, "r:") as tf:
        for member in tf:
            name = safe_rel(member.name)
            if name not in expected or name in seen or not member.isfile():
                raise ValueError(f"unexpected/duplicate/nonregular tar entry: {name}")
            e = expected[name]
            if member.size != e["size"]: raise ValueError(f"size mismatch: {name}")
            target = stage.joinpath(*PurePosixPath(name).parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            with tf.extractfile(member) as src, target.open("wb") as dst: shutil.copyfileobj(src, dst, 1 << 20)
            if not checked_local(target, e): raise ValueError(f"SHA256 mismatch: {name}")
            seen.add(name)
    if seen != expected.keys(): raise ValueError("tar members missing")
    for name, e in expected.items():
        dest = DEST.joinpath(*PurePosixPath(name).parts)
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            if not checked_local(dest, e): raise ValueError(f"existing destination mismatch: {name}")
        else: os.replace(stage.joinpath(*PurePosixPath(name).parts), dest)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--previous-pid", type=int, default=38580)
    args = parser.parse_args()
    entries, source = manifest()
    if args.run and process_active(args.previous_pid):
        raise RuntimeError(f"Prior backup PID {args.previous_pid} still active; no parallel transfer allowed")
    matches = {e["path"]: reusable(e) for e in entries}
    remaining = [e for e in entries if matches[e["path"]] is None]
    chunks = group_chunks(remaining)
    state = dict(status="prepared", pid=os.getpid(), total_files=len(entries),
                 total_bytes=sum(e["size"] for e in entries), verified_files=len(entries)-len(remaining),
                 verified_bytes=sum(e["size"] for e in entries if matches[e["path"]]),
                 remaining_files=len(remaining), remaining_bytes=sum(e["size"] for e in remaining),
                 chunks=len(chunks), max_files_per_chunk=MAX_FILES, target_tar_bytes_per_chunk=MAX_TAR_BYTES,
                 source=source, updated_utc=utc())
    if not args.run:
        print(json.dumps(state, indent=2)); return
    CONTROL.mkdir(parents=True, exist_ok=True)
    import msvcrt
    lock = (CONTROL / "runner.lock").open("a+b")
    lock.seek(0); lock.write(b"0"); lock.flush(); lock.seek(0)
    msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
    old_status = OLD_CONTROL / "status.json"
    preserved_status = OLD_CONTROL / "status_before_chunked_switch_2026-10-23.json"
    if old_status.exists() and not preserved_status.exists():
        shutil.copyfile(old_status, preserved_status)
        atomic_json(old_status, dict(status="paused_for_chunked_switch", pid=args.previous_pid,
                    updated_utc=utc(), successor_status=str(CONTROL / "status.json"),
                    retained="All final files and SFTP partial files preserved"))
    atomic_json(CONTROL / "plan.json", dict(state=state, chunk_members=chunks))
    try:
        for e in entries:
            source_path = matches[e["path"]]
            if source_path is None: continue
            dest = DEST.joinpath(*PurePosixPath(e["path"]).parts)
            if source_path != dest:
                dest.parent.mkdir(parents=True, exist_ok=True)
                tmp = dest.with_name(dest.name + ".reuse.part")
                shutil.copyfile(source_path, tmp)
                if not checked_local(tmp, e): raise RuntimeError(f"local reuse changed: {source_path}")
                if dest.exists(): raise RuntimeError(f"destination appeared concurrently: {dest}")
                os.replace(tmp, dest)
        state.update(status="running", started_utc=utc(), phase="starting")
        for i, items in enumerate(chunks, 1):
            # Restart skips files already verified in the destination, preserving completed blocks.
            items = [e for e in items if not checked_local(DEST.joinpath(*PurePosixPath(e["path"]).parts), e)]
            if not items: continue
            key = hashlib.sha256(json.dumps(items, sort_keys=True).encode()).hexdigest()[:24]
            state.update(chunk_index=i, chunk_files=len(items), chunk_payload_bytes=sum(e["size"] for e in items))
            archive = download(items, key, state)
            state.update(phase="verifying_chunk", updated_utc=utc()); atomic_json(CONTROL / "status.json", state)
            verify_and_publish(archive, items, key)
            state["verified_files"] += len(items); state["verified_bytes"] += sum(e["size"] for e in items)
            state["remaining_files"] -= len(items); state["remaining_bytes"] -= sum(e["size"] for e in items)
            state.update(last_success_utc=utc(), updated_utc=utc(), phase="chunk_complete")
            atomic_json(CONTROL / "status.json", state)
            atomic_json(CONTROL / "chunks" / (key + ".verified.json"), dict(files=len(items), sha256=sha(archive), completed_utc=utc()))
        bad = [e["path"] for e in entries if not checked_local(DEST.joinpath(*PurePosixPath(e["path"]).parts), e)]
        state.update(status="complete" if not bad else "failed", phase="final_readback", bad=bad, updated_utc=utc())
        atomic_json(CONTROL / "status.json", state)
        if bad: raise RuntimeError(f"final verification failed: {bad[:10]}")
    except BaseException as exc:
        state.update(status="paused" if isinstance(exc, KeyboardInterrupt) else "failed", error=repr(exc), updated_utc=utc())
        atomic_json(CONTROL / "status.json", state)
        raise
    finally: lock.close()


if __name__ == "__main__": main()
