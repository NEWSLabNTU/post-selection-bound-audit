#!/usr/bin/env python3
"""Minimal, redacted /proc diagnosis for the exact scan-failure PIDs and caller ancestry."""
from __future__ import annotations

import argparse
import errno
import json
import os
from pathlib import Path


def err_result(exc: OSError) -> dict[str, object]:
    return {
        "ok": False,
        "exception": type(exc).__name__,
        "errno": exc.errno,
        "errno_name": errno.errorcode.get(exc.errno) if exc.errno is not None else None,
        "message": os.strerror(exc.errno) if exc.errno is not None else str(exc),
    }


def inspect(pid: int, needles: tuple[str, ...]) -> dict[str, object]:
    base = Path("/proc") / str(pid)
    result: dict[str, object] = {"pid": pid, "exists": base.exists()}
    if not base.exists():
        return result
    try:
        status = (base / "status").read_text(encoding="utf-8")
        uid_line = next((line for line in status.splitlines() if line.startswith("Uid:")), "")
        uids = [int(item) for item in uid_line.split()[1:]]
        result["uids"] = {
            "real": uids[0], "effective": uids[1], "saved": uids[2], "filesystem": uids[3]
        } if len(uids) == 4 else {"raw_count": len(uids)}
    except OSError as exc:
        result["status"] = err_result(exc)
    try:
        result["comm"] = (base / "comm").read_text(encoding="utf-8").strip()
    except OSError as exc:
        result["comm"] = err_result(exc)
    try:
        raw = (base / "stat").read_text(encoding="utf-8")
        tail = raw[raw.rfind(")") + 2 :].split()
        result["ppid"] = int(tail[1])
        result["start_ticks"] = int(tail[19])
    except (OSError, ValueError, IndexError) as exc:
        result["stat"] = err_result(exc) if isinstance(exc, OSError) else {"ok": False, "exception": type(exc).__name__}
    try:
        cmdline = (base / "cmdline").read_bytes().replace(b"\0", b" ").decode("utf-8", "replace")
        first = cmdline.split(" ", 1)[0]
        result["cmdline"] = {
            "readable": True,
            "argv0_basename": Path(first).name if first else "",
            "needle_matches": [needle for needle in needles if needle in cmdline],
        }
    except OSError as exc:
        result["cmdline"] = err_result(exc)
    try:
        result["cwd"] = {"ok": True, "value": os.readlink(base / "cwd")}
    except OSError as exc:
        result["cwd"] = err_result(exc)
    try:
        descriptors = list((base / "fd").iterdir())
        result["fd_directory"] = {"ok": True, "entry_count": len(descriptors)}
    except OSError as exc:
        result["fd_directory"] = err_result(exc)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pid", action="append", type=int, default=[])
    parser.add_argument("--needle", action="append", default=[])
    parser.add_argument("--include-self-ancestry", action="store_true")
    args = parser.parse_args()
    requested = list(dict.fromkeys(args.pid))
    ancestry: list[int] = []
    if args.include_self_ancestry:
        pid = os.getpid()
        for _ in range(16):
            if pid <= 0 or pid in ancestry:
                break
            ancestry.append(pid)
            try:
                raw = (Path("/proc") / str(pid) / "stat").read_text(encoding="utf-8")
                pid = int(raw[raw.rfind(")") + 2 :].split()[1])
            except (OSError, ValueError, IndexError):
                break
    output = {
        "schema": "task-d-exact-scan-pid-diagnosis-v0.1",
        "caller_euid": os.geteuid(),
        "requested": [inspect(pid, tuple(args.needle)) for pid in requested],
        "self_ancestry": [inspect(pid, tuple(args.needle)) for pid in ancestry],
    }
    print(json.dumps(output, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
