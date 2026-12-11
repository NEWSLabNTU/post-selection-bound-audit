import base64
import hashlib
import json
import os
import pwd
import re
import stat
import sys
from datetime import datetime
from pathlib import Path, PurePosixPath


ROOT = Path("/tmp3/thsxw_cl722_mtr_trial_20261128/src")
CONFIGS = ("unitraj/configs/config.yaml", "unitraj/configs/method/MTR.yaml")
OPS = "unitraj/models/mtr/ops/"
SOURCE_NAMES = {
    "knn": ("knn_api.cpp", "knn.cpp", "knn_gpu.cu"),
    "attention": ("attention_api.cpp", "attention_func.cpp", "attention_func_v2.cpp",
                  "attention_value_computation_kernel.cu", "attention_value_computation_kernel_v2.cu",
                  "attention_weight_computation_kernel.cu", "attention_weight_computation_kernel_v2.cu"),
}
HEADER = re.compile(rb'^\s*#\s*include\s*"([^"]+)"', re.M)


def read(relative):
    path = ROOT / relative
    if path.resolve(strict=True) != path:
        raise ValueError(f"Noncanonical source path {relative}")
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), "rb") as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise ValueError(f"Nonregular source path {relative}")
        return stream.read()


def main():
    expected = json.loads(sys.argv[1])
    if (os.uname().nodename != expected["source_host"] or pwd.getpwuid(os.geteuid()).pw_name != "thsxw"
            or ROOT.resolve(strict=True) != ROOT or os.environ.get("CUDA_VISIBLE_DEVICES") != ""):
        raise ValueError("142 source host or account differs")
    if set(expected["config_sha256"]) != set(CONFIGS):
        raise ValueError("Acquisition configuration scope differs")
    files = {name: read(name) for name in ("setup.py", *CONFIGS)}
    for name in CONFIGS:
        digest = hashlib.sha256(files[name]).hexdigest()
        if digest != expected["config_sha256"][name]:
            raise ValueError(f"Configuration {name}: observed={digest}, expected={expected['config_sha256'][name]}")
    yaml = files[CONFIGS[1]].decode("utf-8")
    target = re.search(r"^\s*INTENTION_POINTS_FILE:\s*['\"]?([A-Za-z0-9_./-]+)", yaml, re.M)[1]
    anchor = PurePosixPath(target)
    if anchor.is_absolute() or ".." in anchor.parts or anchor.suffix != ".pkl":
        raise ValueError("MTR anchor path escaped the bound config source")
    anchor = str(PurePosixPath("unitraj") / anchor)
    files[anchor] = read(anchor)
    for op, names in SOURCE_NAMES.items():
        directory = ROOT / OPS / op / "src"
        pending = [directory / name for name in names]
        while pending:
            path = pending.pop()
            relative = path.relative_to(ROOT).as_posix()
            if relative in files:
                continue
            raw = read(relative)
            files[relative] = raw
            for quoted in HEADER.findall(raw):
                header = (path.parent / quoted.decode("ascii")).resolve()
                if header.is_relative_to(directory) and header.suffix in (".h", ".cuh", ".hpp") and header.is_file():
                    pending.append(header)
    packet = {"event": "source_read_142", "host": os.uname().nodename, "source_root": str(ROOT),
              "time": datetime.now().astimezone().isoformat(), "intention_anchor": anchor, "files": [
                  {"path": path, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
                   "b64": base64.b64encode(raw).decode("ascii")} for path, raw in sorted(files.items())
              ]}
    print(json.dumps(packet, separators=(",", ":")), flush=True)


if __name__ == "__main__":
    main()
