"""Freeze a single 241 synthetic-only rehearsal transport."""
import hashlib
from pathlib import Path


HERE = Path(__file__).resolve().parent
FILES = ("b7_flow.py", "b7_prepare.py", "b7_stages.py", "sealed_eval.py", "d5.py", "metrics.py")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    prologue = (
        'nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"\n'
        'set -euo pipefail\n'
        'test "$(hostname -s)" = newslab-server-241\n'
        'test "$(id -u)" = 1000090\n'
        'base=/home/thsxw/cl417_exposure\n'
        'code=$base/cl770_b7_code_20261129_01\n'
        'run=$base/cl770_b7_run_20261129_01\n'
        'fixture=$base/cl770_b7_synthetic_20261129_01\n'
        'for p in "$code" "$run" "$fixture"; do test ! -e "$p" && test ! -L "$p"; done\n'
        'test "$(realpath -e "$base")" = "$base"\n'
        'umask 077\n'
        'mkdir -- "$code"\n'
    )
    chunks = [prologue.encode()]
    for name in FILES:
        raw = (HERE / name).read_bytes()
        compile(raw, name, "exec")
        if b"\r" in raw or not raw.endswith(b"\n"):
            raise ValueError(f"not LF newline terminated: {name}")
        chunks.append(f'cat > "$code/{name}" <<\'CL770_BOUND_PY\'\n'.encode() + raw + b"CL770_BOUND_PY\n")
        chunks.append(f"printf '%s  %s\\n' {sha(raw)} \"$code/{name}\" | sha256sum -c -\n".encode())
    chunks.append(
        (
            'py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python\n'
            'export PYTHONPATH="$code:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code"\n'
            'export CUDA_VISIBLE_DEVICES= PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1\n'
            'export TMPDIR="$code" XDG_CACHE_HOME="$code" MPLCONFIGDIR="$code/mpl"\n'
            'cd "$code"\n'
            'nohup setsid bash -c \'nice -n 19 "$1" -B -m b7_flow; rc=$?; printf "%s\\n" "$rc" > "$2/exit.rc"; exit "$rc"\' '
            'cl770 "$py" "$code" < /dev/null > "$code/public.log" 2> "$code/supervisor.stderr" &\n'
            'pid=$!\n'
            'printf "%s\\n" "$pid" > "$code/worker.pid"\n'
            'printf "CL770_B7_LAUNCH %s %s %s\\n" "$code" "$pid" "$(date -Iseconds)"\n'
        ).encode()
    )
    data = b"".join(chunks)
    destination = HERE.parent / "launch_241_b7_synthetic_once.sh"
    with destination.open("xb") as output:
        output.write(data)
    print(f"B7_REQUEST_SHA256 {sha(data)}")


if __name__ == "__main__":
    main()
