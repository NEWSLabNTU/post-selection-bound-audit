"""CL114 runner: one read-only SSH per host, no retries. Run once from this folder's parent: python tool/run_survey.py"""
import datetime
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
SCRIPT = HERE / "remote_survey.sh"
EXPECTED_SCRIPT_SHA256 = "44643b91492f2d5c67f202f698590881e8931948a66b100f2cfd7a2457a38077"
HOSTS = ["10.4.42.133", "10.4.42.139", "10.4.42.241"]
USER = "thsxw"
TIMEOUT_S = 300


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def main():
    data = SCRIPT.read_bytes()
    actual = hashlib.sha256(data).hexdigest()
    if actual != EXPECTED_SCRIPT_SHA256:
        print(f"STOP: remote_survey.sh sha256 {actual} != expected {EXPECTED_SCRIPT_SHA256}")
        return 2
    out = HERE.parent / "evidence"
    out.mkdir(exist_ok=False)  # one-shot: refuses to run if evidence/ already exists
    records = []
    for host in HOSTS:
        cmd = [
            "ssh", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
            "-o", "ConnectTimeout=15", "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=4",
            f"{USER}@{host}", "bash --noprofile --norc -s",
        ]
        rec = {"host": host, "cmd": cmd, "start": now()}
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
    (out / "run_record.json").write_text(
        json.dumps({"script_sha256": actual, "records": records}, indent=2), encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
