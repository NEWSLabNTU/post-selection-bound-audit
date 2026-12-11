"""CL128 (from CL125 formal_241/run_formal_status_241.py): evidence goes to cl128_seed2_launch_241/evidence/status_K/; status_241.sh adds a read-only steps summary.

CL125 B (copied from CL123 formal_139/run_formal_status_139.py, 8c2bbec8..., host and SHA changed): read-only status of the seed-2 formal run on 10.4.42.241, CL118 style: one SSH per invocation, no retries, one evidence folder
per read, the script SHA written here.  PREPARED ONLY, NOT RUN in CL125.

  python formal_241/run_formal_status_241.py K    -> formal_241/evidence/status_K/   (K = 1, 2, ...)

status_241.sh only reads: nvidia-smi, ps, tails of the job and entry logs, terminal.json, the run tree listing, the lineage SHA, df."""
import datetime
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
HOST = "10.4.42.241"
USER = "thsxw"
SCRIPT = HERE / "status_241.sh"
EXPECTED_SHA = "79725713e59cd888c209e96ee26c7eb6e8cb09c408746abcaae984811d6b15da"  # CL128 status_241.sh
TIMEOUT_S = 300
SSH_CMD = ["ssh", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes", "-o", "ConnectTimeout=15", "-o", "ServerAliveInterval=15",
           "-o", "ServerAliveCountMax=4", f"{USER}@{HOST}", "bash --noprofile --norc -s"]


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def main(argv):
    if len(argv) != 1 or not argv[0].isdigit() or int(argv[0]) < 1:
        print("usage: run_formal_status_241.py K")
        return 2
    data = SCRIPT.read_bytes()
    actual = hashlib.sha256(data).hexdigest()
    if actual != EXPECTED_SHA:
        print(f"STOP: {SCRIPT.name} sha256 {actual} != expected {EXPECTED_SHA}")
        return 2
    out = HERE.parent / "evidence" / f"status_{int(argv[0]):02d}"  # CL128: the task's evidence folder
    out.mkdir(parents=True, exist_ok=False)
    rec = {"mode": "status", "script_sha256": actual, "cmd": SSH_CMD, "start": now()}
    try:
        p = subprocess.run(SSH_CMD, input=data, capture_output=True, timeout=TIMEOUT_S)
        rec["rc"], so, se = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        rec["rc"], so, se = "timeout", (e.stdout or b""), (e.stderr or b"")
    rec["end"] = now()
    (out / "stdout.txt").write_bytes(so)
    (out / "stderr.txt").write_bytes(se)
    rec["stdout_sha256"] = hashlib.sha256(so).hexdigest()
    rec["stderr_sha256"] = hashlib.sha256(se).hexdigest()
    rec["completed_marker"] = b"=== end" in so
    (out / "run_record.json").write_text(json.dumps(rec, indent=2), encoding="utf-8")
    print(f"{HOST} {out.name}: rc={rec['rc']} end_marker={rec['completed_marker']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
