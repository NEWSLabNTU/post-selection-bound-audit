#!/usr/bin/env python3
"""CL139: run all 20 cells in parallel subprocesses (one process per cell).
Skips cells whose results/cell_XX.json already exists (restart = whole cell from its seed)."""
from __future__ import annotations

import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
WORKERS = int(sys.argv[1]) if len(sys.argv) > 1 else 8
LOG = HERE / "run_log.txt"


def log(msg: str) -> None:
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"{time.strftime('%Y-%m-%dT%H:%M:%S')} {msg}\n")


def one(cell: int) -> int:
    out = RES / f"cell_{cell:02d}.json"
    if out.exists():
        log(f"cell {cell:02d} skip (exists)")
        return 0
    log(f"cell {cell:02d} start")
    env = dict(os.environ, OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
    p = subprocess.run([sys.executable, str(HERE / "run_cell.py"), str(cell)], cwd=HERE, env=env,
                       capture_output=True, text=True)
    log(f"cell {cell:02d} end rc={p.returncode} {p.stdout.strip()} {p.stderr.strip()[-500:]}")
    return p.returncode


def main() -> None:
    RES.mkdir(exist_ok=True)
    log(f"run_all start workers={WORKERS}")
    with ThreadPoolExecutor(WORKERS) as ex:
        rcs = list(ex.map(one, range(1, 21)))
    log(f"run_all end rcs={rcs}")
    print(rcs)


if __name__ == "__main__":
    main()
