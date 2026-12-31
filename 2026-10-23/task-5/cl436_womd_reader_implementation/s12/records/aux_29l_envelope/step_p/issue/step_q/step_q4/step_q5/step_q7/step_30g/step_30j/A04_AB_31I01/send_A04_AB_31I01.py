PAYLOAD_SHA = '5b26bca0298d75ef1ab3782d827e571e08e62ef4cad8186495a6eebe42d8d83f'
WRAPPER_SHA = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
PYTHON_PATH = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
T5_PARENT = 12
import argparse
import base64
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ATTEMPT = "A04_AB_31I01"
T5 = HERE.parents[T5_PARENT]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--private-audit", type=Path, required=True)
    ap.add_argument("--authority-sha256", required=True)
    args = ap.parse_args()
    private = args.private_audit.resolve(strict=True)
    authority_path = private / (ATTEMPT + ".authority.json")
    if authority_path.resolve(strict=True) != authority_path:
        raise SystemExit("Authority path differs")
    authority = authority_path.read_bytes()
    if not re.fullmatch(r"[0-9a-f]{64}", args.authority_sha256) or sha256(authority).hexdigest() != args.authority_sha256:
        raise SystemExit("Authority digest differs")
    payload = (HERE / "A04_AB_31I01_payload.py").read_bytes()
    wrapper = (T5 / "cl131_post_seed2_tools/phase_b/ssh_log.py").read_bytes()
    if sha256(payload).hexdigest() != PAYLOAD_SHA or sha256(wrapper).hexdigest() != WRAPPER_SHA:
        raise SystemExit("Payload or original SSH wrapper differs")

    case = private / ATTEMPT
    case.mkdir()
    wrapper_path = case / "ssh_log.py"
    with wrapper_path.open("xb") as stream:
        stream.write(wrapper)
    request = case / "request.sh"
    prefix = ("nvidia-smi --help >/dev/null 2>&1 || exit $?\n"
              "set -eu\n"
              "umask 077\n"
              "export CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1\n"
              f"exec {PYTHON_PATH} -IB - <<'A04_AB_31I01_PY'\n"
              f"AUTHORITY_SHA = {args.authority_sha256!r}\n"
              f"AUTHORITY_B64 = {base64.b64encode(authority).decode()!r}\n")
    with request.open("xb") as stream:
        stream.write(prefix.encode() + payload + b"A04_AB_31I01_PY\n")
    rc = subprocess.call([sys.executable, "-IB", str(wrapper_path), "10.4.42.241",
                          "--script", str(request), "--timeout", "180"])
    if rc:
        return rc
    meta = json.loads((case / "ssh_log/0001_10.4.42.241/meta.json").read_bytes())
    return meta["rc"] if type(meta["rc"]) is int else 1

if __name__ == "__main__":
    raise SystemExit(main())
