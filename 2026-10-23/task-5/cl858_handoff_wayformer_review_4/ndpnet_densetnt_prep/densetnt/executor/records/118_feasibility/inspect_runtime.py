import ast
import ctypes
from importlib import metadata
import json
import os
from pathlib import Path
import shutil
import sys

base = Path("/home/thsxw/cl820/venv/lib/python3.10/site-packages")
overlay = Path("/home/thsxw/cl820/cl823/venv/lib/python3.10/site-packages")
names = {
    "torch", "torch-geometric", "torch-cluster", "torch-scatter", "torch-sparse", "pyg-lib",
    "lightning", "pytorch-lightning", "shapely", "cython", "numpy", "protobuf", "matplotlib",
    "pyyaml", "setuptools", "wheel", "h5py", "scenarionet",
}
for site in (overlay, base):
    found = {}
    for dist in metadata.distributions(path=[str(site)]):
        name = dist.metadata["Name"].lower().replace("_", "-")
        if name in names:
            found[name] = dist.version
    print("PACKAGES", site, json.dumps(found, sort_keys=True))
print("PTH", (overlay / "cl820_runtime.pth").read_text().strip())
version = ast.parse((base / "torch/version.py").read_text())
for node in version.body:
    if isinstance(node, ast.AnnAssign) and getattr(node.target, "id", None) in ("__version__", "cuda"):
        print("TORCH_BUILD", node.target.id, ast.literal_eval(node.value))
    if isinstance(node, ast.Assign):
        for name in node.targets:
            if getattr(name, "id", None) in ("__version__", "cuda"):
                print("TORCH_BUILD", name.id, ast.literal_eval(node.value))
library = base / "torch/lib/libtorch_cuda.so"
try:
    ctypes.CDLL(str(library))
    print("TORCH_CUDA_SHARED_LINK", library, "resolved")
except OSError as error:
    print("TORCH_CUDA_SHARED_LINK", library, repr(error))
print("PYTHON", sys.executable, sys.version.split()[0], "toolchains", shutil.which("gcc"), shutil.which("g++"))
print("CUDA_COMPILER", Path("/usr/local/cuda-12.8/bin/nvcc").is_file())
print("NUMPY_HEADERS", [str(x) for x in (base/"numpy").glob("*/include/numpy/arrayobject.h")])
for location in ("/home/thsxw", "/mnt/renegade", "/home/thsxw/labdrive_home"):
    disk = shutil.disk_usage(location)
    print("STORAGE", location, disk.total, disk.free, "R/W/X", *[os.access(location, mode) for mode in (os.R_OK, os.W_OK, os.X_OK)])

nas = Path("/home/thsxw/labdrive_home")
for entry in (nas/"mtr_womd_lzf_v1/MTR_WOMD_LZF_V1_LANDING_CERTIFICATE.json",
              nas/"womd_train/raw/training", Path("/home/thsxw/womd_train/raw/training"),
              Path("/mnt/renegade/womd_train/raw/training")):
    try:
        info = entry.stat()
        print("KNOWN_PATH", entry, "present", info.st_size, "readable", os.access(entry, os.R_OK))
        if entry.is_dir():
            for name in ("SHA256SUMS_RAW_TRAIN.txt", "training.tfrecord-00008-of-01000"):
                print("KNOWN_RAW_CHILD", entry/name, (entry/name).is_file())
    except OSError as error:
        print("KNOWN_PATH", entry, type(error).__name__)
