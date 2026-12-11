"""CL116 runner r2. One SSH to 10.4.42.241 per invocation, no retries.
  python tool_r2/run_cl116.py launch   -> evidence/launch_02/  (one-shot; r2 of the launch, evidence/launch/ of r1 is kept)
  python tool_r2/run_cl116.py status K -> evidence/status_K/   (K = 1, 2, ...; each read approved separately)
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
    "launch": ("launch_241.sh", "bd639b4040a9d9cb3951c209f0d57a1e42a5fdff8caabb70ef7ffee9011e0565", 120),
    "status": ("status_241.sh", "c8c7cef4c57d1f511ecd10d64e2b128e2aaaf5ab38b7c8bf0792a277b7cabe34", 300),
}


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def main(argv):
    if len(argv) == 1 and argv[0] == "launch":
        mode, outname = "launch", "launch_02"
    elif len(argv) == 2 and argv[0] == "status" and argv[1].isdigit() and int(argv[1]) >= 1:
        mode, outname = "status", f"status_{int(argv[1]):02d}"
    else:
        print("usage: run_cl116.py launch | run_cl116.py status K")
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
