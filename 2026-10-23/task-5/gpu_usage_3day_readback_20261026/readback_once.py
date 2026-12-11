"""One bounded, read-only SSH readback of the registered GPU collector directory."""

from __future__ import annotations

import base64
import hashlib
import json
import os
import stat
import subprocess
import sys
import time
from pathlib import Path


HERE = Path(__file__).resolve().parent
REMOTE_ROOT = Path("/mnt/disk1/thsxw/unitraj_av2_v1/runtime/gpu_occupancy_2026-10-23")
KEY = Path(r"C:\Users\12254\.ssh\id_ed25519")
KNOWN_HOSTS = Path(r"C:\Users\12254\.ssh\known_hosts")
HOST = "thsxw@10.4.42.243"
MAX_FILE_BYTES = 34 * 1024 * 1024
MAX_TOTAL_BYTES = 40 * 1024 * 1024

SSH = [
    "ssh",
    "-i",
    str(KEY),
    "-o",
    "BatchMode=yes",
    "-o",
    "StrictHostKeyChecking=yes",
    "-o",
    f"UserKnownHostsFile={KNOWN_HOSTS}",
    "-o",
    "HostKeyAlgorithms=ssh-ed25519",
    "-o",
    "ConnectTimeout=15",
    HOST,
    "python3",
    "-B",
    "-I",
    "-S",
    "-",
]

REMOTE = r'''
import base64, hashlib, json, os, stat, time
from pathlib import Path

ROOT = Path("/mnt/disk1/thsxw/unitraj_av2_v1/runtime/gpu_occupancy_2026-10-23")
MAX_FILE = 34 * 1024 * 1024
MAX_TOTAL = 40 * 1024 * 1024

def sha256(data):
    return hashlib.sha256(data).hexdigest()

result = {
    "schema": "gpu-occupancy-readback-v1",
    "server_read_started_ns": time.time_ns(),
    "root": str(ROOT),
    "entries": [],
    "files": [],
    "errors": [],
}

try:
    root_stat = ROOT.lstat()
    if not stat.S_ISDIR(root_stat.st_mode) or ROOT.is_symlink():
        raise RuntimeError("registered collector root is not a non-symlink directory")
    total = 0
    for path in sorted(ROOT.iterdir(), key=lambda p: p.name):
        st = path.lstat()
        row = {
            "name": path.name,
            "mode": stat.filemode(st.st_mode),
            "size": st.st_size,
            "mtime_ns": st.st_mtime_ns,
            "is_symlink": stat.S_ISLNK(st.st_mode),
            "is_regular": stat.S_ISREG(st.st_mode),
        }
        result["entries"].append(row)
        if not stat.S_ISREG(st.st_mode):
            continue
        if st.st_size > MAX_FILE:
            result["errors"].append({"name": path.name, "error": "file exceeds bounded read cap"})
            continue
        if total + st.st_size > MAX_TOTAL:
            result["errors"].append({"name": path.name, "error": "total bounded read cap exceeded"})
            continue
        data = path.read_bytes()
        after = path.stat()
        if after.st_size != st.st_size or after.st_mtime_ns != st.st_mtime_ns:
            result["errors"].append({"name": path.name, "error": "file changed during read"})
            continue
        total += len(data)
        result["files"].append({
            "name": path.name,
            "size": len(data),
            "mtime_ns": st.st_mtime_ns,
            "sha256": sha256(data),
            "data_b64": base64.b64encode(data).decode("ascii"),
        })
    result["total_file_bytes"] = total
except BaseException as exc:
    result["fatal_error"] = type(exc).__name__ + ": " + str(exc)

result["server_read_finished_ns"] = time.time_ns()
print(json.dumps(result, sort_keys=True, separators=(",", ":")))
'''


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_bytes(path: Path, data: bytes) -> None:
    if path.exists():
        raise FileExistsError(path)
    path.write_bytes(data)


def main() -> int:
    started_ns = time.time_ns()
    if any(HERE.iterdir()):
        unexpected = [p.name for p in HERE.iterdir() if p.name != Path(__file__).name]
        if unexpected:
            raise RuntimeError(f"output directory is not fresh: {unexpected}")

    fingerprint = subprocess.run(
        ["ssh-keygen", "-F", "10.4.42.243", "-f", str(KNOWN_HOSTS)],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        timeout=10,
    )
    write_bytes(HERE / "known_host_lookup.stdout", fingerprint.stdout)
    write_bytes(HERE / "known_host_lookup.stderr", fingerprint.stderr)
    if fingerprint.returncode != 0 or not fingerprint.stdout:
        raise RuntimeError("registered known-host entry was not found")

    proc = subprocess.run(
        SSH,
        input=REMOTE.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        timeout=90,
    )
    finished_ns = time.time_ns()
    write_bytes(HERE / "ssh_stdout.raw", proc.stdout)
    write_bytes(HERE / "ssh_stderr.raw", proc.stderr)

    receipt = {
        "schema": "gpu-occupancy-readback-receipt-v1",
        "local_started_ns": started_ns,
        "local_finished_ns": finished_ns,
        "ssh_exit_code": proc.returncode,
        "host": HOST,
        "remote_root": str(REMOTE_ROOT).replace("\\", "/"),
        "remote_command": "python3 -B -I -S -",
        "retry_count": 0,
    }
    if proc.returncode != 0:
        write_bytes(HERE / "READBACK_RECEIPT.json", (json.dumps(receipt, indent=2) + "\n").encode())
        return proc.returncode

    try:
        payload = json.loads(proc.stdout.decode("utf-8"))
    except BaseException as exc:
        receipt["parse_error"] = type(exc).__name__ + ": " + str(exc)
        write_bytes(HERE / "READBACK_RECEIPT.json", (json.dumps(receipt, indent=2) + "\n").encode())
        return 2

    receipt["remote_schema"] = payload.get("schema")
    receipt["remote_fatal_error"] = payload.get("fatal_error")
    receipt["remote_errors"] = payload.get("errors")
    receipt["remote_file_count"] = len(payload.get("files", []))
    receipt["remote_total_file_bytes"] = payload.get("total_file_bytes")
    originals = HERE / "originals"
    originals.mkdir()
    for item in payload.get("files", []):
        name = item["name"]
        if name != Path(name).name or name in {".", ".."}:
            raise RuntimeError(f"unsafe remote filename: {name!r}")
        data = base64.b64decode(item["data_b64"], validate=True)
        if len(data) != item["size"] or sha256(data) != item["sha256"]:
            raise RuntimeError(f"remote file verification failed: {name}")
        write_bytes(originals / name, data)

    manifest_rows = []
    for path in sorted(p for p in HERE.rglob("*") if p.is_file() and p.name != "SHA256SUMS.txt"):
        manifest_rows.append(f"{sha256(path.read_bytes())}  {path.relative_to(HERE).as_posix()}")
    write_bytes(HERE / "READBACK_RECEIPT.json", (json.dumps(receipt, indent=2) + "\n").encode())
    # Recompute after receipt exists.
    manifest_rows = []
    for path in sorted(p for p in HERE.rglob("*") if p.is_file() and p.name != "SHA256SUMS.txt"):
        manifest_rows.append(f"{sha256(path.read_bytes())}  {path.relative_to(HERE).as_posix()}")
    write_bytes(HERE / "SHA256SUMS.txt", ("\n".join(manifest_rows) + "\n").encode())
    return 3 if payload.get("fatal_error") or payload.get("errors") else 0


if __name__ == "__main__":
    raise SystemExit(main())
