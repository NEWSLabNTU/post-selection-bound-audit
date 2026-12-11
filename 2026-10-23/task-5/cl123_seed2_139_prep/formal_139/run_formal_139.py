"""CL123 W9: the formal start runner for seed 2 on 10.4.42.139, CL118 style: one SSH per invocation, no retries, a one-shot evidence folder,
the script SHA written into this file.  PREPARED ONLY, NOT RUN in CL123.

  python formal_139/run_formal_139.py start    -> formal_139/evidence/start/   (one-shot)

formal_139/out/formal-s20261007-v1/start_139.sh is made by make_formal_payload_139.py from the user's rulings.  EXPECTED_START_SHA stays
None until a person writes the SHA that make_formal_payload_139.py printed, after the approval of that very start; until then this
runner refuses.  The remote script checks before it writes: nvidia-smi first; target directory exists -> STOP; GPU not idle -> STOP; space
below the floor -> STOP; code, payload and file_list.pkl SHAs; H5 by CL118 verify.txt 40/40 OK plus size and mtime of the 40 files as
recorded in W8; then nohup setsid of job_formal_local.py, its PID, the process list 10 s later and the STATUS."""
import datetime
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
HOST = "10.4.42.139"
USER = "thsxw"
SCRIPT = HERE / "out" / "formal-s20261007-v1" / "start_139.sh"
EXPECTED_START_SHA = None  # written by a person after the approval of this start; never by a tool
TIMEOUT_S = 900
SSH_CMD = ["ssh", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes", "-o", "ConnectTimeout=15", "-o", "ServerAliveInterval=15",
           "-o", "ServerAliveCountMax=4", f"{USER}@{HOST}", "bash --noprofile --norc -s"]


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def main(argv):
    if argv != ["start"]:
        print("usage: run_formal_139.py start")
        return 2
    if EXPECTED_START_SHA is None:
        print("REFUSED: EXPECTED_START_SHA is not written: the formal start of seed 2 on 139 has no approval")
        return 2
    data = SCRIPT.read_bytes()
    actual = hashlib.sha256(data).hexdigest()
    if actual != EXPECTED_START_SHA:
        print(f"STOP: {SCRIPT.name} sha256 {actual} != expected {EXPECTED_START_SHA}")
        return 2
    out = HERE / "evidence" / "start"
    out.mkdir(parents=True, exist_ok=False)  # refuses to reuse an evidence folder
    rec = {"mode": "start", "script": str(SCRIPT.relative_to(HERE)), "script_sha256": actual, "cmd": SSH_CMD, "start": now()}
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
    rec["stop_lines"] = [l for l in so.decode("utf-8", "replace").splitlines() if l.startswith("STOP")]
    rec["job_pid"] = next((l.split("=", 1)[1] for l in so.decode("utf-8", "replace").splitlines() if l.startswith("job_pid=")), None)
    (out / "run_record.json").write_text(json.dumps(rec, indent=2), encoding="utf-8")
    print(f"{HOST} start: rc={rec['rc']} end_marker={rec['completed_marker']} stop={rec['stop_lines'][:1]} job_pid={rec['job_pid']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
