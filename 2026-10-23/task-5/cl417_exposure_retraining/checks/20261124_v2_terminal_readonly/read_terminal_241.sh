nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader || exit 3
python3 -I -B - <<'PY'
import base64
import datetime
import hashlib
import json
import os
import pwd
import stat
from pathlib import Path

job_dir = Path("/home/thsxw/cl417_exposure/mx_r2/code/job")
run_id = "cl417-mx-s20261007-v2"
payload_sha = "6ea5b9af75388eaff3bfc4f3cfbbe484ea955657405d7f18fdea13808a0f16e8"


def check(field, observed, expected):
    print(json.dumps({"field": field, "observed": observed, "expected": expected}), flush=True)
    return observed == expected


def read_owned_regular(path):
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as stream:
        info = os.fstat(stream.fileno())
        regular = check(f"{path.name}.regular", stat.S_ISREG(info.st_mode), True)
        owner = check(f"{path.name}.owner_uid", info.st_uid, os.geteuid())
        if not (regular and owner):
            raise ValueError(f"Unexpected type or owner for {path}")
        return stream.read()


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def invalid_constant(value):
    raise ValueError(f"Non-JSON constant: {value}")


def main():
    print("time=" + datetime.datetime.now().astimezone().isoformat(timespec="seconds"))
    account_ok = check("account", pwd.getpwuid(os.geteuid()).pw_name, "thsxw")
    directory_ok = check("job_dir", str(job_dir.resolve(strict=True)), str(job_dir))
    if not (account_ok and directory_ok):
        return 3
    payload = read_owned_regular(job_dir / "job_payload.json")
    pid = read_owned_regular(job_dir / "job.pid")
    payload_ok = check("payload_sha256", hashlib.sha256(payload).hexdigest(), payload_sha)
    pid_ok = check("recorded_job_pid", pid.decode("ascii").strip(), "3011940")
    if not (payload_ok and pid_ok):
        return 3
    raw = read_owned_regular(job_dir / "terminal.json")
    print("terminal_sha256=" + hashlib.sha256(raw).hexdigest())
    print("terminal_base64=" + base64.b64encode(raw).decode("ascii"), flush=True)
    try:
        record = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object, parse_constant=invalid_constant)
        if not isinstance(record, dict):
            raise ValueError("Terminal JSON must be an object")
    except ValueError as exc:
        check("strict_json", str(exc), "strict JSON object")
        return 3
    check("strict_json", "strict JSON object", "strict JSON object")
    identity_ok = check("started_runs", record.get("started_runs"), [run_id])
    if not identity_ok:
        return 3
    result = record.get("result")
    state_ok = check("state", record.get("state"), "completed_finished")
    terminal_ok = check("result.terminal_state", result.get("terminal_state") if isinstance(result, dict) else None, "finished")
    print("terminal_time_ns=" + str(record.get("time_ns")))
    print("result=" + ("W4_DUAL_STATE_MATCH" if state_ok and terminal_ok else "W4_DUAL_STATE_MISMATCH"))
    return 0 if state_ok and terminal_ok else 4


try:
    raise SystemExit(main())
except (OSError, ValueError, KeyError) as exc:
    print(f"read_error={type(exc).__name__}: {exc}", flush=True)
    raise SystemExit(3)
PY
