"""Run one approved read-only MTR toolchain probe over the pinned 241 connection."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
POLICY = HERE.parents[3] / "config/execution_policy.json"
SSH = Path("C:/Windows/System32/OpenSSH/ssh.exe")
ENDPOINT = "thsxw@10.4.42.241"
AUTHORIZATION = "public_backbone_mtr_241_probe_20261118"
OUTPUT = HERE / "MTR_ATTEMPT1"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def verified(path, expected):
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == expected, f"SHA-256 mismatch: {path.name}")
    return data


def current_authorization(action_sha):
    entry = json.loads(POLICY.read_bytes()).get(AUTHORIZATION, {})
    require(entry.get("authorized") is True and entry.get("request_sha256") == action_sha
            and entry.get("server_connection_authorized") is True,
            "exact MTR probe requires approval in live policy")
    expiry = datetime.fromisoformat(entry.get("expires_at", ""))
    require(expiry.tzinfo is not None and datetime.now(timezone.utc) < expiry, "MTR probe expired")


def main():
    require(sys.platform == "win32" and len(sys.argv) == 2 and re.fullmatch(r"[0-9a-f]{64}", sys.argv[1]),
            "run on Windows with the approved action SHA-256")
    action_sha = sys.argv[1]
    current_authorization(action_sha)
    action = json.loads(verified(HERE / "MTR_ACTION.json", action_sha))
    require(action["schema"] == "skillformer_public_backbone_mtr_241_probe_v1"
            and action["endpoint"] == ENDPOINT, "wrong MTR request")
    for filename in ("mtr_probe.py", "mtr_remote.sh", "mtr_known_hosts"):
        verified(HERE / filename, action["sha256"][filename])
    payload = verified(HERE / "mtr_remote.sh", action["sha256"]["mtr_remote.sh"])
    known_hosts = (HERE / "mtr_known_hosts").as_posix()
    argv = [
        str(SSH), "-F", "NUL", "-T", "-p", "22", "-o", "BatchMode=yes",
        "-o", "IdentitiesOnly=yes", "-o", "StrictHostKeyChecking=yes", "-o", "UpdateHostKeys=no",
        "-o", f"UserKnownHostsFile={known_hosts}", "-o", "GlobalKnownHostsFile=NUL",
        "-o", "ConnectTimeout=4", "-o", "ConnectionAttempts=1", "-o", "ForwardAgent=no",
        "-o", "ClearAllForwardings=yes", ENDPOINT,
        "/usr/bin/timeout --kill-after=2s 13s /usr/bin/nice -n 19 /bin/bash -s",
    ]
    OUTPUT.mkdir()
    current_authorization(action_sha)
    summary = {"action_sha256": action_sha, "endpoint": ENDPOINT, "outcome": "FAILED", "ssh_exit": None}
    try:
        process = subprocess.run(argv, input=payload, capture_output=True, timeout=20, check=False)
        summary["ssh_exit"] = process.returncode
        (OUTPUT / "stdout.txt").write_bytes(process.stdout[:16384])
        (OUTPUT / "stderr.txt").write_bytes(process.stderr[:16384])
        require(len(process.stdout) <= 16384 and len(process.stderr) <= 16384, "probe output exceeded log limit")
        require(process.returncode == 0 and process.stdout.splitlines()
                and process.stdout.splitlines()[-1] == b"PROBE_COMPLETE", "SSH or remote probe failed")
        summary["outcome"] = "PROBE_COMPLETE"
    except subprocess.TimeoutExpired as error:
        (OUTPUT / "stdout.txt").write_bytes((error.stdout or b"")[:16384])
        (OUTPUT / "stderr.txt").write_bytes((error.stderr or b"")[:16384])
        summary["error"] = "local 20-second SSH limit"
        raise
    except Exception as error:
        summary["error"] = f"{type(error).__name__}: {error}"
        raise
    finally:
        (OUTPUT / "summary.json").write_text(json.dumps(summary, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
