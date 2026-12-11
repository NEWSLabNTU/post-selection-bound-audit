#!/usr/bin/env python3
"""Launch one project-owned ledger scheduler detached from the calling SSH."""
from __future__ import annotations

import argparse
import json
import os
import time
from pathlib import Path


def write_new(path: Path, value: object) -> None:
    data = (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()
    with path.open("xb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())


def start_ticks(pid: int) -> int:
    raw = Path(f"/proc/{pid}/stat").read_text()
    return int(raw[raw.rfind(")") + 2 :].split()[19])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--python", type=Path, required=True)
    parser.add_argument("--entry", type=Path, required=True)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--label", required=True)
    args = parser.parse_args()
    args.run_dir.mkdir()
    argv = [str(args.python), "-B", str(args.entry), "--config", str(args.config), "serve"]
    pid = os.fork()
    if pid:
        ticks = start_ticks(pid)
        receipt = {
            "schema": "task-d-detached-scheduler-launch-v0.1",
            "label": args.label,
            "pid": pid,
            "proc_stat_field_22": ticks,
            "started_at_epoch": time.time(),
            "argv": argv,
            "stdin": "/dev/null",
            "stdout": str(args.run_dir / "scheduler.stdout"),
            "stderr": str(args.run_dir / "scheduler.stderr"),
        }
        write_new(args.run_dir / "launch.json", receipt)
        print(json.dumps(receipt, sort_keys=True), flush=True)
        return
    os.setsid()
    os.chdir(args.run_dir)
    null = os.open("/dev/null", os.O_RDONLY)
    out = os.open(args.run_dir / "scheduler.stdout", os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    err = os.open(args.run_dir / "scheduler.stderr", os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    os.dup2(null, 0)
    os.dup2(out, 1)
    os.dup2(err, 2)
    os.execv(str(args.python), argv)


if __name__ == "__main__":
    main()
