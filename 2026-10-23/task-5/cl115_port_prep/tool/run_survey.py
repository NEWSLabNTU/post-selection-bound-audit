"""CL115 runner: one read-only SSH per host (243, then 241), no retries. Run once from the cl115_port_prep folder: python tool/run_survey.py"""
import datetime
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
JOBS = [
    ("10.4.42.243", "remote_survey_243.sh", "e9e11765817f39765dad6994d519b88bb70b155c8e698aebe54719725235141b"),
    ("10.4.42.241", "remote_survey_241.sh", "e7f17255b04e3d2832b6383b803e62d613c53c5a8bb7f2e54d8501ca9e4b9562"),
]
USER = "thsxw"
TIMEOUT_S = 1200


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def main():
    payloads = []
    for host, name, expected in JOBS:
        data = (HERE / name).read_bytes()
        actual = hashlib.sha256(data).hexdigest()
        if actual != expected:
            print(f"STOP: {name} sha256 {actual} != expected {expected}")
            return 2
        payloads.append((host, name, data, actual))
    out = HERE.parent / "evidence"
    out.mkdir(exist_ok=False)  # one-shot: refuses to run if evidence/ already exists
    records = []
    for host, name, data, sha in payloads:
        cmd = [
            "ssh", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
            "-o", "ConnectTimeout=15", "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=4",
            f"{USER}@{host}", "bash --noprofile --norc -s",
        ]
        rec = {"host": host, "script": name, "script_sha256": sha, "cmd": cmd, "start": now()}
        try:
            p = subprocess.run(cmd, input=data, capture_output=True, timeout=TIMEOUT_S)
            rec["rc"], so, se = p.returncode, p.stdout, p.stderr
        except subprocess.TimeoutExpired as e:
            rec["rc"], so, se = "timeout", (e.stdout or b""), (e.stderr or b"")
        rec["end"] = now()
        (out / f"{host}.stdout.txt").write_bytes(so)
        (out / f"{host}.stderr.txt").write_bytes(se)
        rec["stdout_sha256"] = hashlib.sha256(so).hexdigest()
        rec["stderr_sha256"] = hashlib.sha256(se).hexdigest()
        rec["completed_marker"] = b"=== end" in so
        records.append(rec)
        print(f"{host}: rc={rec['rc']} end_marker={rec['completed_marker']}")
    (out / "run_record.json").write_text(json.dumps({"records": records}, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
