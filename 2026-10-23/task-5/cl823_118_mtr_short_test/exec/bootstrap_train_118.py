import base64
import hashlib
import json
import os
import sys
from pathlib import Path


ROOT = Path("/home/thsxw/cl820/cl823")
FILES = {"supp04_train_118.py", "supervise_118.py", "ACCEPTANCE_PLAN.md", "frozen_run.json"}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    if (os.uname().nodename != "newslab-118-server" or os.environ.get("CUDA_VISIBLE_DEVICES") != ""
            or ROOT.resolve(strict=True) != ROOT or ROOT.stat().st_uid != os.geteuid()):
        raise ValueError("118 launch target differs")
    payload = json.load(sys.stdin)
    request, files = payload["request"], payload["files"]
    if set(files) != FILES or not (ROOT / "build_complete.json").is_file():
        raise ValueError("The staged launch payload or prerequisite differs")
    if digest((ROOT / "build_complete.json").read_bytes()) != request["build_sha256"]:
        raise ValueError("The remote build receipt digest differs")
    for name, item in files.items():
        raw = base64.b64decode(item["data"], validate=True)
        if digest(raw) != item["sha256"]:
            raise ValueError(f"Transfer launch digest differs: {name}")
        path = ROOT / name
        with path.open("xb") as out:
            out.write(raw)
        observed = digest(path.read_bytes())
        print(json.dumps({"event": "launch_staged", "path": str(path), "observed_sha256": observed,
                          "expected_sha256": item["sha256"]}), flush=True)
        if observed != item["sha256"]:
            raise ValueError("Written launch file differs")
    with (ROOT / "run_request.json").open("x", encoding="utf-8") as out:
        json.dump(request, out, sort_keys=True)
    executable = str(ROOT / "venv/bin/python")
    command = [executable, "-I", "-B", str(ROOT / "supervise_118.py")]
    print(json.dumps({"event": "foreground_supervisor", "argv": command, "cwd": str(ROOT)}), flush=True)
    os.chdir(ROOT)
    os.execv(executable, command)


if __name__ == "__main__":
    main()
