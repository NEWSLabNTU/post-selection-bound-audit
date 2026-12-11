"""CL121 training-throughput runner. One SSH to 10.4.42.241, no retries.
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
    "speed": ("speed_241.sh", "c6d3eee1eebcd2311b1105e975c2006a9311380de91c66ec535b3456936dd16e", 1200),
}


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def main(argv):
    if len(argv) == 1 and argv[0] == "speed":
        mode, outname = "speed", "speed"
    else:
        print("usage: run_cl121.py speed")
        return 2
    name, expected, timeout_s = SCRIPTS[mode]
    data = (HERE / name).read_bytes()
    actual = hashlib.sha256(data).hexdigest()
    if actual != expected:
        print(f"STOP: {name} sha256 {actual} != expected {expected}")
        return 2
    out = HERE.parent / "evidence" / outname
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
    rec["completed_marker"] = b"=== end" in so
    (out / "run_record.json").write_text(json.dumps(rec, indent=2), encoding="utf-8")
    print(f"{HOST} {outname}: rc={rec['rc']} end_marker={rec['completed_marker']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
