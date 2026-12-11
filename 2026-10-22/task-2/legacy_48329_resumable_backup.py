"""Resumable, read-only backup of the authorized legacy data_size directory.

Uses only installed OpenSSH clients. Remote source is never modified. Downloads go
to per-file .part paths; a file is published only after local SHA256 matches the
read-only remote manifest. Re-running resumes .part files and skips verified finals.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path, PurePosixPath

HOST = "root@connect.bjb1.seetacloud.com"
PORT = "48329"
KEY = r"C:\Users\12254\.ssh\id_ed25519"
REMOTE_PARENT = "/root/autodl-tmp"
REMOTE_ROOT = "data_size_learning_curve_v1"
DEST_PARENT = Path(r"D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\legacy_48329_backup\2026-10-23T054838Z")
DEST_ROOT = DEST_PARENT / REMOTE_ROOT
PART_ROOT = DEST_PARENT / ".parts" / REMOTE_ROOT
CONTROL = DEST_PARENT / "data_size_backup_control"
OLD_PARTIAL = Path(r"D:\Codex\2026-10-22\task-2\legacy_48329_staging\2026-10-23T054838Z_tarstream\data_size_learning_curve_v1")
BATCH_SIZE = 1000


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def atomic_json(path: Path, value) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def ssh_capture(remote_command: str, out: Path) -> None:
    args = ["ssh.exe", "-i", KEY, "-p", PORT, "-o", "BatchMode=yes", "-o",
            "StrictHostKeyChecking=yes", "-o", "ConnectTimeout=8", HOST, remote_command]
    tmp = out.with_suffix(out.suffix + ".tmp")
    with tmp.open("wb") as f:
        cp = subprocess.run(args, stdout=f, stderr=subprocess.PIPE)
    if cp.returncode:
        raise RuntimeError(f"ssh manifest command failed {cp.returncode}: {cp.stderr.decode(errors='replace')}")
    os.replace(tmp, out)


def safe_rel(raw: str) -> Path:
    p = PurePosixPath(raw)
    if p.is_absolute() or not p.parts or p.parts[0] != REMOTE_ROOT or any(x in ("", ".", "..") for x in p.parts):
        raise ValueError(f"unsafe remote path: {raw!r}")
    if any(any(ord(c) < 32 for c in part) for part in p.parts):
        raise ValueError(f"control character in path: {raw!r}")
    return Path(*p.parts[1:])


def load_manifest(hash_path: Path, size_path: Path):
    hashes = {}
    for line in hash_path.read_text(encoding="utf-8").splitlines():
        digest, raw = line.split("  ", 1)
        rel = safe_rel(raw)
        if len(digest) != 64 or rel in hashes: raise ValueError(f"bad hash line: {line!r}")
        hashes[rel] = digest.lower()
    sizes = {}
    for line in size_path.read_text(encoding="utf-8").splitlines():
        n, raw = line.split("\t", 1)
        rel = safe_rel(raw)
        sizes[rel] = int(n)
    if hashes.keys() != sizes.keys():
        raise ValueError(f"manifest key mismatch hashes={len(hashes)} sizes={len(sizes)}")
    return [(rel, hashes[rel], sizes[rel]) for rel in sorted(hashes, key=lambda x: x.as_posix())]


def verify_or_seed(rel: Path, digest: str, size: int) -> bool:
    final = DEST_ROOT / rel
    if final.is_file() and final.stat().st_size == size and sha256(final) == digest:
        return True
    if final.exists():
        raise RuntimeError(f"nonmatching published target exists: {final}")
    old = OLD_PARTIAL / rel
    if old.is_file() and old.stat().st_size == size and sha256(old) == digest:
        final.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(old, final)
        if sha256(final) != digest: raise RuntimeError(f"seed copy mismatch: {rel}")
        return True
    return False


def sftp_batch(items) -> None:
    batch = CONTROL / "active_sftp_batch.txt"
    lines = []
    for rel, _, _ in items:
        part = PART_ROOT / rel
        part.parent.mkdir(parents=True, exist_ok=True)
        remote = f"/{REMOTE_PARENT.strip('/')}/{REMOTE_ROOT}/{rel.as_posix()}"
        lines.append(f'reget "{remote}" "{part}"')
    lines.append("quit")
    batch.write_text("\n".join(lines) + "\n", encoding="utf-8")
    args = ["sftp.exe", "-q", "-b", str(batch), "-B", "32768", "-R", "1", "-l", "2048",
            "-i", KEY, "-P", PORT, "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes", HOST]
    cp = subprocess.run(args, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    if cp.returncode:
        raise RuntimeError(f"sftp batch failed {cp.returncode}: {cp.stderr.decode(errors='replace')}")


def main() -> int:
    CONTROL.mkdir(parents=True, exist_ok=True); DEST_ROOT.mkdir(parents=True, exist_ok=True); PART_ROOT.mkdir(parents=True, exist_ok=True)
    log = CONTROL / "transfer.log"
    def note(msg):
        stamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        with log.open("a", encoding="utf-8") as f: f.write(f"{stamp} {msg}\n")
    hashes = CONTROL / "REMOTE_SHA256SUMS.txt"; sizes = CONTROL / "REMOTE_SIZES.tsv"
    note("generating read-only remote manifests")
    ssh_capture(f"cd {REMOTE_PARENT} && find {REMOTE_ROOT} -type f -print0 | sort -z | xargs -0 sha256sum", hashes)
    ssh_capture(f"cd {REMOTE_PARENT} && find {REMOTE_ROOT} -type f -printf '%s\\t%p\\n' | sort -k2", sizes)
    manifest = load_manifest(hashes, sizes)
    note(f"manifest files={len(manifest)} bytes={sum(x[2] for x in manifest)}")
    remaining = []
    for idx, item in enumerate(manifest, 1):
        if not verify_or_seed(*item): remaining.append(item)
        if idx % 1000 == 0: note(f"initial_verify scanned={idx} remaining={len(remaining)}")
    state_path = CONTROL / "status.json"
    for start in range(0, len(remaining), BATCH_SIZE):
        batch_items = remaining[start:start+BATCH_SIZE]
        atomic_json(state_path, {"status":"running", "pid":os.getpid(), "manifest_files":len(manifest),
                    "batch_start":start, "remaining_files_before_batch":len(remaining)-start,
                    "remaining_bytes_before_batch":sum(x[2] for x in remaining[start:]),
                    "updated_utc":time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
        note(f"sftp batch start={start} files={len(batch_items)}")
        sftp_batch(batch_items)
        for rel, digest, size in batch_items:
            part = PART_ROOT / rel; final = DEST_ROOT / rel
            if not part.is_file() or part.stat().st_size != size or sha256(part) != digest:
                raise RuntimeError(f"download verification failed: {rel}")
            final.parent.mkdir(parents=True, exist_ok=True)
            os.replace(part, final)
        note(f"published batch start={start} files={len(batch_items)}")
    # Final full readback.
    bad = []
    for rel, digest, size in manifest:
        p = DEST_ROOT / rel
        if not p.is_file() or p.stat().st_size != size or sha256(p) != digest: bad.append(str(rel))
    atomic_json(state_path, {"status":"complete" if not bad else "failed", "pid":os.getpid(),
                "manifest_files":len(manifest), "manifest_bytes":sum(x[2] for x in manifest),
                "bad":bad, "updated_utc":time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
    note(f"final bad={len(bad)}")
    return 0 if not bad else 2


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        CONTROL.mkdir(parents=True, exist_ok=True)
        atomic_json(CONTROL / "status.json", {"status":"failed", "pid":os.getpid(), "error":repr(exc),
                    "updated_utc":time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
        raise
