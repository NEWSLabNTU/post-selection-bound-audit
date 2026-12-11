"""Remote controller for the bounded K bracket; sent on SSH stdin."""
import base64
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import zlib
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


def gate_flags(value):
    hard = (value["load1"] <= 24
            and value["mem_available_kib"] >= 8 * 1024 * 1024
            and value["io_some_avg60"] <= 10
            and value["io_full_avg60"] <= 5)
    conservative = (value["io_some_avg60"] <= 2
                    and value["io_full_avg60"] <= 1)
    return hard, conservative


def wait_gate(deadline, samples):
    began, consecutive = time.monotonic(), 0
    while True:
        require(time.monotonic() - began < 1800 and time.time() < deadline,
                "gate wait expired")
        value = pressure()
        hard, conservative = gate_flags(value)
        samples.append(dict(value, at_utc=utc(), hard_pass=hard,
                            conservative_pass=conservative))
        require(time.monotonic() - began < 1800 and time.time() < deadline,
                "gate wait expired")
        consecutive = consecutive + 1 if hard and conservative else 0
        if consecutive >= 2:
            return
        time.sleep(min(30, 1800 - (time.monotonic() - began),
                       max(0, deadline - time.time())))


def decode_package(config):
    require(isinstance(config["package_b64"], str)
            and len(config["package_b64"]) <= 2 << 20,
            "encoded package cap exceeded")
    packed = base64.b64decode(config["package_b64"], validate=True)
    require(len(packed) <= 2 << 20, "compressed package cap exceeded")
    decoder = zlib.decompressobj(31)
    unpacked = decoder.decompress(packed, (32 << 20) + 1)
    require(len(unpacked) <= 32 << 20 and decoder.eof
            and not decoder.unused_data and not decoder.unconsumed_tail,
            "unpacked package cap/format differs")
    package = json.loads(unpacked)
    require(set(package) == set(config["files"]),
            "package file allowlist differs")
    result = {}
    for name, item in config["files"].items():
        require(re.fullmatch(r"[A-Za-z0-9_.-]+", name)
                and name not in {".", ".."}, "upload filename differs")
        raw = base64.b64decode(package[name], validate=True)
        require(hashlib.sha256(raw).hexdigest() == item["sha256"],
                "payload SHA differs")
        result[name] = raw
    return result


def main(config):
    started = utc()
    result = {
        "schema": "skillformer_k_bracket_remote_result_v1",
        "action": config["action"],
        "server_started_at": started,
        "server_finished_at": None,
        "gate_samples": [],
        "status": "FAILED_NO_RETRY",
        "reader_exit": None,
        "report_size": 0,
        "report_sha256": None,
        "report_b64": None,
        "verified_uploads": {},
        "reader_seconds": None,
    }
    try:
        require(os.environ.get("CUDA_VISIBLE_DEVICES") == "",
                "CUDA environment differs")
        deadline = datetime.fromisoformat(config["server_expires_at"]).timestamp()
        wait_gate(deadline, result["gate_samples"])
        root = Path(config["remote_root"])
        require(root.parent == Path(
                    "/mnt/disk1/thsxw/skillformer_obs_boundary_v1")
                and not root.is_symlink(), "remote write root differs")
        require(time.time() + config["reader_seconds"] + 30 < deadline,
                "insufficient server authorization time")
        if config["action"] == "upload":
            root.mkdir(mode=0o700)
            package = decode_package(config)
            for name, item in config["files"].items():
                raw = package[name]
                require(hashlib.sha256(raw).hexdigest() == item["sha256"],
                        "payload SHA differs")
                path = root / name
                with open(path, "xb") as stream:
                    stream.write(raw)
                path.chmod(0o400)
        require(root.is_dir(), "uploaded root missing")
        for name, item in config["files"].items():
            path = root / name
            require(path.is_file() and not path.is_symlink()
                    and path.stat().st_nlink == 1,
                    "remote uploaded file identity differs")
            actual = hashlib.sha256(path.read_bytes()).hexdigest()
            require(actual == item["sha256"], "remote readback SHA differs")
            result["verified_uploads"][name] = actual
        if config["action"] == "read":
            def limits():
                import resource
                resource.setrlimit(resource.RLIMIT_AS, (16 << 30, 16 << 30))
                resource.setrlimit(
                    resource.RLIMIT_FSIZE,
                    (config["report_cap_bytes"], config["report_cap_bytes"]))
                resource.setrlimit(
                    resource.RLIMIT_CPU,
                    (config["reader_seconds"] + 5,
                     config["reader_seconds"] + 5))

            began = time.monotonic()
            with open(root / "report.json", "xb") as out, \
                    open(root / "reader.stderr", "xb") as err:
                child = subprocess.Popen(
                    [sys.executable, "-E", "-s", "-B",
                     str(root / "k_select_worker_v3.py"),
                     "--spec", str(root / "spec.json"),
                     "--spec-sha256", config["files"]["spec.json"]["sha256"]],
                    stdout=out, stderr=err, stdin=subprocess.DEVNULL, cwd=root,
                    start_new_session=True, preexec_fn=limits)
                try:
                    return_code = child.wait(timeout=config["reader_seconds"])
                except subprocess.TimeoutExpired:
                    import signal
                    os.killpg(child.pid, signal.SIGKILL)
                    child.wait(timeout=10)
                    raise ValueError(
                        "reader timeout; partial evidence preserved; no retry")
            result["reader_seconds"] = time.monotonic() - began
            result["reader_exit"] = return_code
            require((root / "reader.stderr").stat().st_size == 0,
                    "reader stderr nonempty")
            require(return_code == 0, "K bracket worker failed; no retry")
            path = root / "report.json"
            require(path.stat().st_size <= config["report_cap_bytes"],
                    "report exceeds transfer cap")
            raw = path.read_bytes()
            result.update(
                report_size=len(raw),
                report_sha256=hashlib.sha256(raw).hexdigest(),
                report_b64=base64.b64encode(raw).decode("ascii"),
            )
            result["status"] = "READ_COMPLETE"
        else:
            result["status"] = "UPLOAD_VERIFIED"
    except Exception as exc:
        result["error"] = str(exc)
    result["server_finished_at"] = utc()
    sys.stdout.write(json.dumps(
        result, sort_keys=True, ensure_ascii=True,
        separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main(CONFIG)
