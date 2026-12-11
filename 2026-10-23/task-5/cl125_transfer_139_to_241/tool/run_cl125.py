"""CL125 runner. One SSH to 10.4.42.241 per invocation, no retries. Derived from CL118 run_cl118.py (c4881d38...).
  python tool/run_cl125.py launch    -> evidence/launch/     (one-shot)
  python tool/run_cl125.py status K  -> evidence/status_K/   (K = 1, 2, ...; read-only)
  python tool/run_cl125.py bench     -> evidence/bench/      (one-shot, step 6; after DONE)
"""
import datetime
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
HOST = "10.4.42.241"
USER = "thsxw"
SCRIPTS = {
    "launch": ("launch_241.sh", "98475f686f0530428e5914ea07bb5ad2a91a4126473193f144f369d0a364771a", 180),
    "status": ("status_241.sh", "59a79cce0ba699e023a8e8dfc5d5073925e2bc26be40b73c1a3e24d443f094a0", 300),
    "bench": ("bench_241.sh", "ef102af51abd17b28b11566af9ee22d820ff5fc3bb14aa14c9183a0b69b0c029", 5400),
}


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def main(argv, evidence_root=None):
    if len(argv) == 1 and argv[0] in ("launch", "bench"):
        mode, outname = argv[0], argv[0]
    elif len(argv) == 2 and argv[0] == "status" and argv[1].isdigit() and int(argv[1]) >= 1:
        mode, outname = "status", f"status_{int(argv[1]):02d}"
    else:
        print("usage: run_cl125.py launch | status K | bench")
        return 2
    name, expected, timeout_s = SCRIPTS[mode]
    if expected is None:
        print(f"STOP: {name} has no pinned sha256 yet")
        return 2
    data = (HERE / name).read_bytes()
    actual = hashlib.sha256(data).hexdigest()
    if actual != expected:
        print(f"STOP: {name} sha256 {actual} != expected {expected}")
        return 2
    out = (evidence_root or (HERE.parent / "evidence")) / outname
    out.mkdir(parents=True, exist_ok=False)  # refuses to reuse an evidence folder
    cmd = [
        "ssh", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
        "-o", "ConnectTimeout=15", "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=4",
        f"{USER}@{HOST}", "bash --noprofile --norc -s",
    ]
    rec = {"mode": mode, "out": outname, "script": name, "script_sha256": actual, "cmd": cmd, "start": now()}
    try:
        p = subprocess.run(cmd, input=data, capture_output=True, timeout=timeout_s)
        rec["rc"], so, se = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        rec["rc"], so, se = "timeout", (e.stdout or b""), (e.stderr or b"")
    rec["end"] = now()
    (out / "stdout.txt").write_bytes(so)
    (out / "stderr.txt").write_bytes(se)
    rec["stdout_sha256"] = hashlib.sha256(so).hexdigest()
    rec["stderr_sha256"] = hashlib.sha256(se).hexdigest()
    rec["completed_marker"] = (b"=== end" in so)
    (out / "run_record.json").write_text(json.dumps(rec, indent=2), encoding="utf-8")
    print(f"{HOST} {outname}: rc={rec['rc']} end_marker={rec['completed_marker']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
