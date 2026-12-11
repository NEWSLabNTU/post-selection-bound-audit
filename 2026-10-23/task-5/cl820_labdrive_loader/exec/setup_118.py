import base64
import hashlib
import json
import os
import pwd
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path, PurePosixPath


ROOT = Path("/home/thsxw/cl820")
QUOTA = 15 * 2**30
SCENARIONET_REF = "d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170"
SCENARIONET_URL = "https://codeload.github.com/metadriverse/scenarionet/tar.gz/" + SCENARIONET_REF
SUBSET_LOCAL_BYTES = 427_007_604


def record(event, **data):
    print(json.dumps({"event": event, "time": datetime.now().astimezone().isoformat(), **data}, separators=(",", ":")), flush=True)


def check(label, observed, expected):
    record("check", name=label, observed=observed, expected=expected, match=observed == expected)
    if observed != expected:
        raise ValueError(label)


def file_sha(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(2**20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def usage():
    disk = 0
    for directory, _, names in os.walk(ROOT, followlinks=False):
        try:
            disk += os.lstat(directory).st_blocks * 512
        except FileNotFoundError:
            continue
        for name in names:
            try:
                disk += os.lstat(Path(directory) / name).st_blocks * 512
            except FileNotFoundError:
                continue  # pip can remove its own transient files during the inventory
    return disk


def step(name, command, env):
    record("setup_command", name=name, argv=[str(item) for item in command], cuda=env["CUDA_VISIBLE_DEVICES"],
           temporary_directory=env["TMPDIR"])
    with subprocess.Popen(command, cwd=ROOT, env=env, stdin=subprocess.DEVNULL) as process:
        peak = 0
        while process.poll() is None:
            peak = max(peak, usage())
            if peak + SUBSET_LOCAL_BYTES > QUOTA:
                process.terminate()
                record("storage_cap", observed_bytes=peak, reserved_subset=SUBSET_LOCAL_BYTES, cap_bytes=QUOTA)
                raise RuntimeError("CL820 local storage budget exceeded")
            time.sleep(0.5)
        check(name + " exit", process.returncode, 0)
    present = usage()
    if present + SUBSET_LOCAL_BYTES > QUOTA:
        raise RuntimeError("CL820 local storage budget exceeded")
    record("setup_footprint", name=name, final_bytes=present, observed_peak_bytes=max(present, peak),
           reserved_subset=SUBSET_LOCAL_BYTES, cap_bytes=QUOTA)


def safe_environment():
    env = {k: os.environ[k] for k in ("PATH", "HOME", "USER", "LOGNAME", "LANG", "LC_ALL", "SYSTEMROOT") if k in os.environ}
    env.update(CUDA_VISIBLE_DEVICES="", PYTHONDONTWRITEBYTECODE="1", PIP_DISABLE_PIP_VERSION_CHECK="1",
               PIP_NO_INPUT="1", PIP_CONFIG_FILE="/dev/null", PIP_NO_CACHE_DIR="1", PYTHONNOUSERSITE="1",
               OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", MPLBACKEND="Agg",
               SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy", TF_CPP_MIN_LOG_LEVEL="3")
    for key, name in (("TMPDIR", "tmp"), ("TMP", "tmp"), ("TEMP", "tmp"), ("XDG_CACHE_HOME", "cache"),
                      ("XDG_CONFIG_HOME", "config"), ("XDG_DATA_HOME", "cache"), ("MPLCONFIGDIR", "cache/matplotlib")):
        env[key] = str(ROOT / name)
    return env


payload = json.load(sys.stdin)
check("destination host", os.uname().nodename, "newslab-118-server")
check("destination account", pwd.getpwuid(os.geteuid()).pw_name, "thsxw")
check("destination CUDA", os.environ.get("CUDA_VISIBLE_DEVICES"), "")
check("existing parent canonical", ROOT.parent.resolve(strict=True) == ROOT.parent, True)
parsed = []
seen = set()
metadata = payload["source"]
for item in metadata["files"]:
    relative = PurePosixPath(item["relative"])
    if relative.is_absolute() or ".." in relative.parts or relative.parts[0] != "unitraj" or relative.suffix != ".py" or relative in seen:
        raise ValueError("Invalid or duplicate Python source path")
    seen.add(relative)
    raw = base64.b64decode(item["content_b64"], validate=True)
    if len(raw) != item["bytes"] or hashlib.sha256(raw).hexdigest() != item["sha256"]:
        raise ValueError(f"Source transport digest differs: {relative}")
    parsed.append((relative, raw, item["sha256"]))
if PurePosixPath("unitraj/datasets/MTR_dataset.py") not in seen:
    raise ValueError("Missing MTRDataset source")

ROOT.mkdir(mode=0o700)
record("created", path=str(ROOT))
for name in ("tools", "src", "tmp", "cache", "config"):
    (ROOT / name).mkdir(mode=0o700)
for relative, raw, expected in parsed:
    path = ROOT / "src" / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(raw)
    check("142/118 Python source SHA-256 " + relative.as_posix(), file_sha(path), expected)
for name, info in payload["helpers"].items():
    if name not in ("trial_data.py", "trial_import_route_r4.py"):
        raise ValueError("Unexpected helper name")
    raw = base64.b64decode(info["content_b64"], validate=True)
    path = ROOT / "tools" / name
    with path.open("xb") as stream:
        stream.write(raw)
    check(name + " SHA-256", file_sha(path), info["sha256"])

versions = metadata["packages"]
versions_receipt = ROOT / "versions_142.json"
with versions_receipt.open("x", encoding="utf-8") as output:
    json.dump({"python": metadata["python"].split()[0], "packages": versions}, output, sort_keys=True, indent=2)
env = safe_environment()
step("venv create", [sys.executable, "-I", "-B", "-m", "venv", str(ROOT / "venv")], env)
venv = str(ROOT / "venv/bin/python")
pip = [venv, "-I", "-B", "-m", "pip", "install", "--no-compile", "--no-input", "--no-cache-dir",
       "--index-url", "https://pypi.org/simple", "--progress-bar", "off", "--timeout", "18", "--retries", "1"]
step("pip version", pip + ["--only-binary=:all:", "pip==" + versions["pip"]], env)
step("exact torch, h5py, numpy", pip + ["--only-binary=:all:", "--extra-index-url", "https://download.pytorch.org/whl/cu128",
      "torch==" + versions["torch"], "h5py==" + versions["h5py"], "numpy==" + versions["numpy"]], env)
dependency_names = ("metadrive-simulator", "scipy", "tqdm", "hydra-core", "omegaconf", "matplotlib", "pillow", "pandas",
                    "geopandas", "shapely", "yapf", "pygame")
requirements = [name + "==" + versions[name] for name in dependency_names if name in versions]
step("deployed loader import dependencies", pip + requirements, env)
step("ScenarioNet import dependency", pip + ["--no-deps", "scenarionet @ " + SCENARIONET_URL], env)

smoke = r'''
import importlib.metadata, inspect, json, os, pathlib, sys
root = pathlib.Path('/home/thsxw/cl820')
sys.path.insert(0, str(root/'tools'))
from trial_import_route_r4 import install_route_packages
install_route_packages(root/'src')
from trial_data import ExistingTrainingCache
import torch, h5py
expected = json.loads((root/'versions_142.json').read_text())
assert os.environ.get('CUDA_VISIBLE_DEVICES') == ''
assert torch.__version__ == expected['packages']['torch']
assert h5py.__version__ == expected['packages']['h5py']
assert sys.version.split()[0] == expected['python']
assert not torch.cuda.is_available()
assert h5py.h5z.filter_avail(h5py.h5z.FILTER_LZF)
print('SETUP_RUNTIME', json.dumps({'python': sys.version.split()[0], 'torch': torch.__version__,
  'h5py': h5py.__version__, 'hdf5': h5py.version.hdf5_version, 'cuda_visible': torch.cuda.device_count(),
  'loader': inspect.getsourcefile(ExistingTrainingCache), 'collate': inspect.getsourcefile(ExistingTrainingCache.collate_fn),
  'scenarionet': importlib.metadata.version('scenarionet'), 'metadrive': importlib.metadata.version('metadrive-simulator')}), flush=True)
'''
step("CPU-only import, versions and LZF", [venv, "-I", "-B", "-c", smoke], env)
with (ROOT / "setup_complete.json").open("x", encoding="utf-8") as out:
    json.dump({"python": metadata["python"].split()[0], "torch": versions["torch"], "h5py": versions["h5py"],
               "source_files": len(parsed), "source_sha256": {r.as_posix(): h for r, _, h in parsed},
               "scenarionet_git": SCENARIONET_REF, "source_from_142_wire_sha256": payload["source_wire_sha256"],
               "local_allocated_bytes": usage()}, out, indent=2, sort_keys=True)
record("setup_complete", source_files=len(parsed), allocated_bytes=usage(), capacity=QUOTA)
