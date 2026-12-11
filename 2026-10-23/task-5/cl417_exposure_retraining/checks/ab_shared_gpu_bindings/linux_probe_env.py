"""Check eligible local Linux dependencies without importing training or using CUDA."""
import importlib.util
import json
import os
import platform
import sys

os.environ["CUDA_VISIBLE_DEVICES"] = ""
names = ("torch", "numpy", "h5py", "omegaconf", "metadrive", "scenarionet", "scipy", "tqdm")
print(json.dumps({"python": sys.version, "platform": platform.platform(),
                  "modules": {name: importlib.util.find_spec(name) is not None for name in names}}, sort_keys=True))
