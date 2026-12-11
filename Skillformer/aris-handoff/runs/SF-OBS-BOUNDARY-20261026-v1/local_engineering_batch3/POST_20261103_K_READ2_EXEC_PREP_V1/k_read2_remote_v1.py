"""Remote controller sent on SSH stdin, never installed as an uploaded file.

CONFIG is prepended by the local runner. Only this action's unique directory
is writable. The metadata reader and its eight production modules are pinned.
"""
import base64
import hashlib
import json
import zlib
import re
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path


def utc():
    return datetime.now(timezone.utc).isoformat()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def pressure():
    result = {"load1": float(Path("/proc/loadavg").read_text().split()[0])}
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            result["mem_available_kib"] = int(line.split()[1])
    for line in Path("/proc/pressure/io").read_text().splitlines():
        parts = line.split()
        for part in parts[1:]:
            if part.startswith("avg60="):
                result["io_" + parts[0] + "_avg60"] = float(part.split("=")[1])
    return result


def gate_flags(p):
    hard = (p["load1"] <= 24 and p["mem_available_kib"] >= 8 * 1024 * 1024
            and p["io_some_avg60"] <= 10 and p["io_full_avg60"] <= 5)
    conservative = p["io_some_avg60"] <= 2 and p["io_full_avg60"] <= 1
    return hard, conservative


def wait_gate(deadline, samples):
    began, consecutive = time.monotonic(), 0
    while True:
        require(time.monotonic() - began < 1800 and time.time() < deadline, "gate wait expired")
        p = pressure()
        hard, conservative = gate_flags(p)
        samples.append(dict(p, at_utc=utc(), hard_pass=hard, conservative_pass=conservative))
        require(time.monotonic() - began < 1800 and time.time() < deadline, "gate wait expired")
        consecutive = consecutive + 1 if hard and conservative else 0
        if consecutive >= 2:
            return
        time.sleep(min(30, 1800 - (time.monotonic() - began), max(0, deadline-time.time())))


def decode_package(c):
    require(isinstance(c["package_b64"], str) and len(c["package_b64"]) <= 2 << 20,
            "encoded package cap exceeded")
    packed = base64.b64decode(c["package_b64"], validate=True)
    require(len(packed) <= 2 << 20, "compressed package cap exceeded")
    decoder = zlib.decompressobj(31)
    unpacked = decoder.decompress(packed, (32 << 20)+1)
    require(len(unpacked) <= 32 << 20 and decoder.eof and not decoder.unused_data
            and not decoder.unconsumed_tail, "unpacked package cap/format differs")
    package = json.loads(unpacked)
    require(set(package) == set(c["files"]), "package file allowlist differs")
    result = {}
    for name, item in c["files"].items():
        require(re.fullmatch(r"[A-Za-z0-9_.-]+", name) and name not in {".", ".."}, "upload filename differs")
        raw = base64.b64decode(package[name], validate=True)
        require(hashlib.sha256(raw).hexdigest() == item["sha256"], "payload SHA differs")
        result[name] = raw
    return result


def main(c):
    started = utc()
    result = {"schema": "skillformer_k_read2_remote_result_v1", "action": c["action"],
              "server_started_at": started, "server_finished_at": None,
              "gate_samples": [], "status": "FAILED_NO_RETRY", "reader_exit": None,
              "report_size": 0, "report_sha256": None, "report_b64": None,
              "verified_uploads": {}, "reader_seconds": None}
    try:
        require(os.environ.get("CUDA_VISIBLE_DEVICES") == "", "CUDA environment differs")
        deadline = datetime.fromisoformat(c["server_expires_at"]).timestamp()
        wait_gate(deadline, result["gate_samples"])
        root = Path(c["remote_root"])
        require(root.parent == Path("/mnt/disk1/thsxw/skillformer_obs_boundary_v1")
                and not root.is_symlink(), "remote write root differs")
        require(time.time() + c["reader_seconds"] + 30 < deadline, "insufficient server authorization time")
        if c["action"] == "upload":
            root.mkdir(mode=0o700)  # exclusive; an existing directory is never reused for upload
            package = decode_package(c)
            for name, item in c["files"].items():
                raw = package[name]
                require(hashlib.sha256(raw).hexdigest() == item["sha256"], "payload SHA differs")
                path = root / name
                with open(path, "xb") as f:
                    f.write(raw)
                path.chmod(0o400)
        require(root.is_dir(), "uploaded root missing")
        for name, item in c["files"].items():
            path = root / name
            require(path.is_file() and not path.is_symlink() and path.stat().st_nlink == 1,
                    "remote uploaded file identity differs")
            actual = hashlib.sha256(path.read_bytes()).hexdigest()
            require(actual == item["sha256"], "remote readback SHA differs")
            result["verified_uploads"][name] = actual
        if c["action"] == "read":
            def limits():
                import resource
                resource.setrlimit(resource.RLIMIT_AS, (8 << 30, 8 << 30))
                resource.setrlimit(resource.RLIMIT_FSIZE, (c["report_cap_bytes"], c["report_cap_bytes"]))
                resource.setrlimit(resource.RLIMIT_CPU, (c["reader_seconds"]+5, c["reader_seconds"]+5))
            began = time.monotonic()
            with open(root / "report.json", "xb") as out, open(root / "reader.stderr", "xb") as err:
                child = subprocess.Popen([sys.executable, "-E", "-s", "-B",
                    str(root / "formal_read2_worker_v1.py"), "--spec", str(root / "spec.json"),
                    "--spec-sha256", c["files"]["spec.json"]["sha256"]],
                    stdout=out, stderr=err, stdin=subprocess.DEVNULL, cwd=root,
                    start_new_session=True, preexec_fn=limits)
                try:
                    rc = child.wait(timeout=c["reader_seconds"])
                except subprocess.TimeoutExpired:
                    import signal
                    os.killpg(child.pid, signal.SIGKILL)
                    child.wait(timeout=10)
                    raise ValueError("reader timeout; partial evidence preserved; no retry")
            result["reader_seconds"] = time.monotonic()-began
            result["reader_exit"] = rc
            require((root / "reader.stderr").stat().st_size == 0, "reader stderr nonempty")
            require(rc == 0, "read2 worker failed; no retry")
            path = root / "report.json"
            require(path.stat().st_size <= c["report_cap_bytes"], "report exceeds transfer cap")
            raw = path.read_bytes()
            result.update(report_size=len(raw), report_sha256=hashlib.sha256(raw).hexdigest(),
                          report_b64=base64.b64encode(raw).decode("ascii"))
            result["status"] = "READ_COMPLETE"
        else:
            result["status"] = "UPLOAD_VERIFIED"
    except Exception as exc:
        result["error"] = str(exc)
    result["server_finished_at"] = utc()
    sys.stdout.write(json.dumps(result, sort_keys=True, ensure_ascii=True, separators=(",", ":"))+"\n")


if __name__ == "__main__":
    main(CONFIG)
