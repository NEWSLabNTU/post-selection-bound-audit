import base64
import hashlib
import json
import os
import sys
from pathlib import Path


ROOT = Path("/home/thsxw/cl820")


def main():
    if (os.uname().nodename != "newslab-118-server" or os.environ.get("CUDA_VISIBLE_DEVICES") != ""
            or ROOT.resolve(strict=True) != ROOT or ROOT.stat().st_uid != os.geteuid()):
        raise RuntimeError("118 launch identity differs")
    for marker in ("setup_complete.json", "input_bindings.json"):
        if not (ROOT / marker).is_file():
            raise RuntimeError(f"Expected prerequisite receipt {marker}")
    directory = ROOT / "tools"
    if directory.resolve(strict=True) != directory:
        raise RuntimeError("Benchmark destination is noncanonical")
    payload = json.load(sys.stdin)
    names = {"benchmark_118.py", "ACCEPTANCE_PLAN.md", "sample1024_bindings.json"}
    if set(payload) != names:
        raise ValueError("Unexpected launch payload")
    for name, entry in payload.items():
        raw = base64.b64decode(entry["base64"], validate=True)
        actual = hashlib.sha256(raw).hexdigest()
        if actual != entry["sha256"]:
            raise ValueError(f"Benchmark launch source digest differs: {name}")
        target = directory / name
        with target.open("xb") as stream:
            stream.write(raw)
        observed = hashlib.sha256(target.read_bytes()).hexdigest()
        print(json.dumps({"event": "installed", "path": str(target),
                          "observed_sha256": observed, "expected_sha256": entry["sha256"]}), flush=True)
        if observed != entry["sha256"]:
            raise RuntimeError(f"Benchmark launch installed digest differs: {name}")
    executable = str(ROOT / "venv/bin/python")
    command = [executable, "-I", "-B", str(directory / "benchmark_118.py"),
               payload["ACCEPTANCE_PLAN.md"]["sha256"], payload["sample1024_bindings.json"]["sha256"]]
    print(json.dumps({"event": "benchmark_launch", "argv": command, "cwd": str(ROOT)}), flush=True)
    os.chdir(ROOT)
    os.execv(executable, command)


if __name__ == "__main__":
    main()
