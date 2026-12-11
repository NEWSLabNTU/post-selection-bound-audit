import base64
import hashlib
import json
import os
import pwd
import stat
import subprocess
import sys
from datetime import datetime
from pathlib import Path, PurePosixPath


PARENT = Path("/home/thsxw/cl820")
TASK = PARENT / "cl823"
SRC = TASK / "src"
CUDA = Path("/usr/local/cuda-12.8")
PARENT_PYTHON = PARENT / "venv/bin/python"
PYTHON = TASK / "venv/bin/python"


def emit(event, **fields):
    print(json.dumps({"event": event, "time": datetime.now().astimezone().isoformat(), **fields}, sort_keys=True), flush=True)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def agreed(label, actual, expected):
    emit("check", label=label, observed=actual, expected=expected, match=actual == expected)
    if actual != expected:
        raise ValueError(label)


def run(label, args, env, cwd):
    cmd = [str(part) for part in args]
    emit("command", name=label, argv=cmd, cwd=str(cwd))
    code = subprocess.run(cmd, env=env, cwd=cwd, stdin=subprocess.DEVNULL, timeout=900).returncode
    agreed(label + " exit", code, 0)


def write(path, raw, expected):
    if sha(raw) != expected:
        raise ValueError(f"Transfer digest differs: {path}")
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with path.open("xb") as handle:
        handle.write(raw)
    agreed("written sha256 " + str(path), sha(path.read_bytes()), expected)


def read_opaque(path):
    if path.resolve(strict=True) != path:
        raise ValueError(f"Noncanonical reused source: {path}")
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), "rb") as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise ValueError(f"Nonregular reused source: {path}")
        return stream.read()


def environment():
    keep = ("PATH", "LANG", "LC_ALL", "HOME", "USER", "LOGNAME")
    env = {key: os.environ[key] for key in keep if key in os.environ}
    env.update(CUDA_VISIBLE_DEVICES="", CUDA_HOME=str(CUDA), CUDA_CACHE_DISABLE="1", TORCH_CUDA_ARCH_LIST="8.9",
               CUDA_DEVICE_ORDER="PCI_BUS_ID", PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1",
               OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", MAX_JOBS="2",
               PIP_CONFIG_FILE="/dev/null", PIP_NO_CACHE_DIR="1", PIP_DISABLE_PIP_VERSION_CHECK="1",
               PIP_NO_INPUT="1", MPLBACKEND="Agg", WANDB_MODE="disabled",
               GIT_CEILING_DIRECTORIES=str(TASK.parent),
               PATH=f"{CUDA / 'bin'}:{env['PATH']}")
    for key in ("TMPDIR", "TMP", "TEMP"):
        env[key] = str(TASK / "tmp")
    for key in ("XDG_CACHE_HOME", "XDG_CONFIG_HOME", "XDG_DATA_HOME", "MPLCONFIGDIR", "CUDA_CACHE_PATH",
                "TORCH_EXTENSIONS_DIR", "WANDB_DIR", "WANDB_CACHE_DIR"):
        env[key] = str(TASK / "cache")
    return env


def stage(content):
    bound = content["bound"]
    packet = content["source"]
    agreed("142 source identity", (packet["host"], packet["source_root"]),
           (bound["source_host"], "/tmp3/thsxw_cl722_mtr_trial_20261128/src"))
    for rel, digest in bound["existing_python"].items():
        name = PurePosixPath(rel)
        if name.parts[0] != "unitraj" or ".." in name.parts or name.suffix != ".py" or name.is_absolute():
            raise ValueError(f"Unexpected reused Python source: {name}")
        write(SRC / rel, read_opaque(PARENT / "src" / rel), digest)
    artifacts = {}
    for item in packet["files"]:
        rel = item["path"]
        name = PurePosixPath(rel)
        ok = (rel == "setup.py" or rel in bound["config_sha256"] or rel == packet["intention_anchor"]
              or (rel.startswith(("unitraj/models/mtr/ops/attention/src/", "unitraj/models/mtr/ops/knn/src/"))
                  and name.suffix in (".cu", ".cpp", ".h", ".cuh", ".hpp")))
        if not ok or name.is_absolute() or ".." in name.parts or rel in artifacts:
            raise ValueError(f"Unexpected 142 source destination {rel}")
        raw = base64.b64decode(item["b64"], validate=True)
        if len(raw) != item["bytes"]:
            raise ValueError(f"142 byte count differs: {rel}")
        if rel in bound["config_sha256"]:
            agreed("bound configuration " + rel, item["sha256"], bound["config_sha256"][rel])
        write(SRC / rel, raw, item["sha256"])
        artifacts[rel] = item["sha256"]
    helpers = content["helpers"]
    if set(helpers) != set(bound["helpers"]) | {"mtr_read_config.json"}:
        raise ValueError("Helper names differ")
    reference = {**bound["helpers"], "mtr_read_config.json": bound["settings_sha256"]}
    for name, encoded in helpers.items():
        write(TASK / name, base64.b64decode(encoded, validate=True), reference[name])
    return artifacts


def main():
    if (os.uname().nodename != "newslab-118-server" or pwd.getpwuid(os.geteuid()).pw_name != "thsxw"
            or PARENT.resolve(strict=True) != PARENT or os.environ.get("CUDA_VISIBLE_DEVICES") != ""):
        raise ValueError("118 host, task parent, account or build visibility differs")
    data = json.load(sys.stdin)
    if not (CUDA / "bin/nvcc").is_file():
        raise ValueError("118 CUDA 12.8 compiler missing")
    TASK.mkdir(mode=0o700)
    emit("created", path=str(TASK))
    for name in ("cache", "tmp"):
        (TASK / name).mkdir(mode=0o700)
    source_artifacts = stage(data)
    env = environment()
    run("CUDA compiler identity", [CUDA / "bin/nvcc", "--version"], env, TASK)
    run("task Python overlay", [PARENT_PYTHON, "-I", "-B", "-m", "venv", "--without-pip", TASK / "venv"], env, TASK)
    parent_site = PARENT / "venv/lib/python3.10/site-packages"
    include_path = TASK / "venv/lib/python3.10/site-packages/cl820_runtime.pth"
    with include_path.open("x", encoding="utf-8") as overlay:
        overlay.write(str(parent_site) + "\n")
    pins = data["bound"]["versions"]
    core = TASK / "core_constraints.txt"
    with core.open("x", encoding="utf-8") as files:
        for name in ("torch", "h5py"):
            files.write(f"{name}=={pins[name]}\n")
    requirements = [f"{name}=={version}" for name, version in sorted(pins.items()) if name not in ("torch", "h5py")]
    run("private dependency install",
        [PYTHON, "-I", "-B", "-m", "pip", "install", "--no-compile", "--no-input", "--no-cache-dir",
         "--progress-bar", "off", "--index-url", "https://pypi.org/simple", "--constraint", core, *requirements], env, TASK)
    run("CUDA extensions sm_89", [PYTHON, "-I", "-B", "setup.py", "build_ext", "--inplace", "--force"], env, SRC)
    extensions = {}
    for op in ("knn", "attention"):
        files = list((SRC / "unitraj/models/mtr/ops" / op).glob(op + "_cuda*.so"))
        agreed(f"{op} extension count", len(files), 1)
        path = files[0]
        cuobjdump = CUDA / "bin/cuobjdump"
        if cuobjdump.is_file():
            images = subprocess.run([str(cuobjdump), "--list-elf", str(path)], env=env, cwd=SRC,
                                    check=True, capture_output=True, text=True, timeout=15).stdout
            emit("cuda_images", op=op, image_list=images)
            agreed(f"{op} native sm_89 image", "sm_89" in images, True)
        extensions[path.relative_to(SRC).as_posix()] = sha(path.read_bytes())
        emit("extension", path=str(path), sha256=extensions[path.relative_to(SRC).as_posix()])
    for rel, checksum in source_artifacts.items():
        agreed("build input SHA-256 " + rel, sha((SRC / rel).read_bytes()), checksum)
    smoke = '''
import inspect, json, sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))
from trial_import_route_r4 import install_route_packages
install_route_packages(Path.cwd() / 'src')
from unitraj.models.mtr.MTR import MotionTransformer
from unitraj.models.mtr.ops.attention import attention_cuda
from unitraj.models.mtr.ops.knn import knn_cuda
from trial_data import ExistingTrainingCache
from trial_train_r5 import train
import torch, h5py, pytorch_lightning as pl
print("BUILD_IMPORT", json.dumps(dict(torch=torch.__version__, h5py=h5py.__version__, lightning=pl.__version__,
    torch_cuda=torch.version.cuda, visible_cuda_devices=torch.cuda.device_count(), model=inspect.getfile(MotionTransformer),
    knn=knn_cuda.__file__, attention=attention_cuda.__file__, reader=inspect.getfile(ExistingTrainingCache),
    train=inspect.getfile(train))), flush=True)
assert torch.cuda.device_count() == 0
'''
    run("CPU-visible native import smoke", [PYTHON, "-I", "-B", "-c", smoke], env, TASK)
    with (TASK / "build_complete.json").open("x", encoding="utf-8") as out:
        json.dump({"new_files": source_artifacts, "python_files": data["bound"]["existing_python"],
                   "extensions": extensions, "helpers": data["bound"]["helpers"], "versions": pins,
                   "dataset": data["bound"]["dataset"], "read_settings_sha256": data["bound"]["settings_sha256"],
                   "wire_sha256": data["wire_sha256"], "input_sha256": data["input_sha256"],
                   "arch": "8.9"}, out, sort_keys=True)
    emit("build_complete", root=str(TASK), added_source_files=len(source_artifacts), reused_python_files=len(data["bound"]["existing_python"]),
         extensions=extensions, arch="sm_89", build_receipt_sha256=sha((TASK / "build_complete.json").read_bytes()))


if __name__ == "__main__":
    main()
