"""Local transport for CL474. Deploy only named files, run CPU jobs and fetch named outputs."""
import base64
import os
from pathlib import Path
import shlex
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
WORK = "/home/thsxw/cl474/" + os.environ.get("CL474_RUN_DIR", "supp02")
PYTHON = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
MODULES = "/home/thsxw/cl131/cl240_placebo/v1:/home/thsxw/cl131/formal_s20261007/code"
SSH = ["ssh", "-T", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes", "-o",
       "ConnectTimeout=15", "-o", "ServerAliveInterval=20", "thsxw@10.4.42.241"]


def remote(command, data=None, capture=False):
    return subprocess.run(SSH + ["nvidia-smi >/dev/null && " + command], input=data or b"",
                          stdout=subprocess.PIPE if capture else None, check=True)


def main(mode, names):
    if mode == "upload":
        for name in names:
            path = ROOT / name
            dest = shlex.quote(WORK + "/" + name)
            remote("set -C && mkdir -p " + WORK + "/code && base64 -d > " + dest,
                   base64.b64encode(path.read_bytes()))
    elif mode == "run":
        label, *args = names
        cmd = shlex.join([PYTHON, "-B", "-u", *args])
        job = (f"set -C; /usr/bin/time -v -o {label}.time ionice -c2 -n7 nice -n 10 "
               f"env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 "
               f"PYTHONPATH={MODULES} {cmd} > {label}.log 2>&1; echo $? > {label}.rc")
        remote(f"cd {WORK} && test ! -e {label}.log && nohup bash -c {shlex.quote(job)} </dev/null >/dev/null 2>&1 & wait")
    elif mode == "status":
        for label in names:
            remote(f"cd {WORK} && tail -3 {label}.log && if test -f {label}.rc; then cat {label}.rc; fi")
    elif mode == "fetch":
        for name in names:
            data = remote(f"cd {WORK} && cat " + shlex.quote(name), capture=True).stdout
            (ROOT / name).write_bytes(data)
    else:
        raise ValueError(mode)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
