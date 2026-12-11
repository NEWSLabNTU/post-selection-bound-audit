import base64
import hashlib
import importlib.metadata
import json
import os
import pwd
import stat
import sys
from datetime import datetime
from pathlib import Path


SOURCE = Path("/tmp3/thsxw_cl722_mtr_trial_20261128/src/unitraj")
VENV = Path("/home/thsxw/cl464/venv310")


if pwd.getpwuid(os.geteuid()).pw_name != "thsxw" or os.environ.get("CUDA_VISIBLE_DEVICES") != "":
    raise ValueError("source account or CUDA environment differs")
if SOURCE.resolve(strict=True) != SOURCE or not SOURCE.is_dir():
    raise ValueError("deployment source is noncanonical or absent")
site_packages = VENV / "lib" / f"python{sys.version_info.major}.{sys.version_info.minor}" / "site-packages"
if site_packages.resolve(strict=True) != site_packages or not site_packages.is_dir():
    raise ValueError("venv metadata directory is noncanonical or absent")
packages = {}
for distribution in importlib.metadata.distributions(path=[str(site_packages)]):
    name, version = distribution.metadata["Name"], distribution.version
    if name:
        key = name.lower().replace("_", "-")
        if key in packages and packages[key] != version:
            raise ValueError(f"conflicting installed versions for {name}")
        packages[key] = version
if not packages.get("torch") or not packages.get("h5py"):
    raise ValueError("torch or h5py metadata missing")

sources = []
for directory, subdirs, filenames in os.walk(SOURCE, followlinks=False):
    subdirs[:] = sorted(subdirs)
    for name in sorted(filenames):
        if not name.endswith(".py"):
            continue
        path = Path(directory) / name
        descriptor = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
        with os.fdopen(descriptor, "rb") as stream:
            info = os.fstat(stream.fileno())
            if not stat.S_ISREG(info.st_mode):
                raise ValueError(f"nonregular Python source {path}")
            data = stream.read()
        sources.append({"relative": path.relative_to(SOURCE.parent).as_posix(), "bytes": len(data),
                        "sha256": hashlib.sha256(data).hexdigest(), "content_b64": base64.b64encode(data).decode("ascii")})
if "unitraj/datasets/MTR_dataset.py" not in {record["relative"] for record in sources}:
    raise ValueError("deployed MTRDataset source missing")
print(json.dumps({"event": "source_receipt", "time": datetime.now().astimezone().isoformat(),
                  "host": os.uname().nodename, "source_root": str(SOURCE), "site_packages": str(site_packages),
                  "python": sys.version, "packages": packages, "files": sources}, separators=(",", ":")))
