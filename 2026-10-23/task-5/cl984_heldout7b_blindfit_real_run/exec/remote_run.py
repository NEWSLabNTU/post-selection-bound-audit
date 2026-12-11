"""241: verify release, sample W5, start once, collect public receipts."""

import ast
import base64
import csv
import fcntl
import hashlib
import io
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import time

BASE = Path("/home/thsxw/cl131/cl449_blindfit")
CODE = BASE / "code_v5"
TASK = Path("/home/thsxw/cl131/cl984_run")
SUMS = Path("/home/thsxw/cl131/cl977_w1/w0/SHA256SUMS_deploy_v5.txt")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(ok, why):
    if not ok:
        raise ValueError(why)


def release_check():
    # Execute just the frozen predicate, without importing the worker or any reader.
    path = CODE / "cl449/worker.py"
    node = next(n for n in ast.parse(path.read_bytes()).body
                if isinstance(n, ast.FunctionDef) and n.name == "check_release")
    namespace = {"os": os, "json": json, "need": lambda ok: check(ok, "frozen release predicate refused")}
    exec(compile(ast.Module(body=[node], type_ignores=[]), str(path), "exec"), namespace)
    return namespace["check_release"]


def binding_file(system):
    return BASE / "bindings" / f"cl977_s{system}.json"


def preflight(payload):
    check(sha(SUMS) == payload["sums"] and len(SUMS.read_bytes().splitlines()) == 48, "frozen deploy list")
    subprocess.run(["sha256sum", "-c", str(SUMS)], cwd=CODE, check=True)
    sys.path.insert(0, str(CODE))
    from cl449.codefiles import manifest
    digest, table = manifest(CODE)
    check(digest == payload["manifest"] and len(table) == 38, "frozen code manifest")
    verified = []
    for system, expected in payload["systems"].items():
        binding = binding_file(system)
        check(sha(binding) == expected, f"binding digest {system}")
        obj = json.loads(binding.read_bytes())
        check(obj["run_root"] == str(BASE / "real_fit" / f"s{system}") and
              obj["labels"]["release_path"] == str(BASE / "release" / f"s{system}.json") and
              obj["runtime"]["device"] == "cuda:0", f"binding path or device {system}")
        verified.append((system, expected, obj))
        # A fresh run must not inherit any earlier public attempts.
        public = Path(obj["run_root"]) / "public"
        check(not public.exists() or not any(public.iterdir()), f"existing public attempts: {system}")
    validate = release_check()
    for system, expected, obj in verified:
        destination = Path(obj["labels"]["release_path"])
        data = {"schema": "cl449-release-v1", "system": int(system), "binding_sha256": expected,
                "code_manifest_sha256": digest, "phrase": f"RELEASE-CL449-BLIND-FIT:{system}:{expected}"}
        raw = (json.dumps(data, sort_keys=True) + "\n").encode()
        bad_path = TASK / f"bad_release_{system}.json"
        bad_data = dict(data, phrase="X" + data["phrase"][1:])
        bad_path.write_text(json.dumps(bad_data), encoding="utf-8")
        try:
            validate({"labels": {"release_path": str(bad_path)}}, expected, digest, int(system))
        except ValueError as exc:
            check(str(exc) == "frozen release predicate refused", "negative failed for unrelated reason")
        else:
            raise ValueError("release phrase mutation accepted")
        finally:
            bad_path.unlink()
        destination.parent.mkdir(exist_ok=True)
        if not destination.exists():
            with destination.open("xb") as stream:
                stream.write(raw)
                stream.flush()
                os.fsync(stream.fileno())
        check(destination.read_bytes() == raw, f"release file differs: {system}")
        validate(obj, expected, digest, int(system))
        print(f"RELEASE {system} {base64.b64encode(raw).decode()}", flush=True)
    print("PREFLIGHT_OK")


def output(*args):
    return subprocess.check_output(args, text=True)


def w5(payload):
    gpu = output("nvidia-smi", "-i", "0", "--query-gpu=uuid,memory.total,memory.used",
                 "--format=csv,noheader,nounits")
    ident, total, used = next(csv.reader(io.StringIO(gpu), skipinitialspace=True))
    compute = output("nvidia-smi", "--query-compute-apps=gpu_uuid,pid,used_memory",
                     "--format=csv,noheader,nounits")
    processes = []
    for row in csv.reader(io.StringIO(compute), skipinitialspace=True):
        if len(row) == 3 and row[0] == ident:
            proc = subprocess.run(["ps", "-o", "user:64=", "-p", row[1]], text=True, capture_output=True)
            processes.append({"pid": int(row[1]), "user": proc.stdout.strip() or "PROCESS_GONE",
                              "used_mib": row[2]})
    mps = subprocess.run(["pgrep", "-af", "[n]vidia-cuda-mps-server"], text=True, capture_output=True)
    check(mps.returncode in (0, 1), "MPS process check failed")
    free = int(total) - int(used)
    threshold = payload["threshold"]
    admit = lambda limit: free >= limit and mps.returncode == 1
    check(not admit(free + 1), "W5 high threshold negative passed")
    print("W5 " + json.dumps({"total_mib": int(total), "used_mib": int(used), "free_mib": free,
                              "compute": processes, "mps": mps.stdout.splitlines(),
                              "threshold_mib": threshold, "admit": admit(threshold), "time": time.time(),
                              "threshold_negative": "WAIT"}))


def public_receipt(root, launch):
    path = root / "public" / launch / "RECEIPT.json"
    return path.read_bytes() if path.is_file() else None


def attempt(payload, start=False):
    system, launch = payload["system"], payload["launch"]
    binding = binding_file(system)
    root = BASE / "real_fit" / f"s{system}"
    marker = TASK / f"{launch}.attempt"
    if start and not marker.exists():
        check(sha(binding) == payload["binding_sha256"], "binding changed before start")
        release_check()(json.loads(binding.read_bytes()), payload["binding_sha256"], payload["manifest"], int(system))
        check(not (root / "public" / launch).exists(), "public launch ID already exists")
        with marker.open("x", encoding="ascii") as stream:
            stream.write(str(time.time()))
            stream.flush()
            os.fsync(stream.fileno())
        wrap = subprocess.run(["bash", str(CODE / "launch/blindfit_launch.sh"), str(CODE), str(binding),
                               str(root), launch, str(system)], capture_output=True, text=True)
        check(wrap.stdout.strip() in (f"launched {launch}", f"refused {launch}"), "unrecognised launch response")
        (TASK / f"{launch}.wrapper").write_text(wrap.stdout.strip() + "\n", encoding="ascii")
    print("ATTEMPT " + json.dumps({
        "started": float(marker.read_text(encoding="ascii")) if marker.is_file() else None,
        "wrapper": (TASK / f"{launch}.wrapper").read_text(encoding="ascii").strip()
        if (TASK / f"{launch}.wrapper").is_file() else None,
        "public": (root / "public" / launch).is_dir(),
        "time": time.time(),
    }))
    raw = public_receipt(root, launch)
    if raw is not None:
        print("RECEIPT " + base64.b64encode(raw).decode())


def seal_metadata(payload):
    system, launch = payload["system"], payload["launch"]
    root = BASE / "real_fit" / f"s{system}"
    check(json.loads(public_receipt(root, launch))["status"] == "SUCCESS", "no committed SUCCESS")
    # The existing lock is acquired without reading its contents. Only directory metadata
    # and the authorized same-filesystem rename are used for recovery.
    lock = os.open(root / "private" / f"lock_s{system}", os.O_WRONLY)
    try:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print("SEAL BUSY")
            return
        dest = root / "sealed" / f"s{system}"
        recovered = False
        if not dest.exists():
            (root / "private" / f"pending_s{system}").rename(dest)
            recovered = True
        if stat.S_IMODE(dest.stat().st_mode) != 0:
            dest.chmod(0)
        print("SEAL " + ("RECOVERED" if recovered else "READY"))
    finally:
        os.close(lock)


if __name__ == "__main__":
    action, data = sys.argv[1:]
    payload = json.loads(base64.b64decode(data))
    {"prepare": preflight, "w5": w5, "launch": lambda x: attempt(x, start=True),
     "poll": attempt, "seal": seal_metadata}[action](payload)
