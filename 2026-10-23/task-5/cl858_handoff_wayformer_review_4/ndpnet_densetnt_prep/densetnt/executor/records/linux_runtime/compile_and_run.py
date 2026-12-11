"""Receive the bound source tarball, build the Linux extension and execute one sample."""
import hashlib
import io
import os
from pathlib import Path
import subprocess
import sys
import sysconfig
import tarfile

card = "GPU-911e7491-9515-5b40-860a-2a3e24c60be8"
apps = subprocess.check_output(["nvidia-smi","--query-compute-apps=gpu_uuid","--format=csv,noheader"],text=True)
if card in apps.splitlines():
    raise RuntimeError("selected GPU has an active compute process")
env = os.environ.copy()
base = Path("/home/thsxw/ndpnet_densetnt_dense_linux_20261202")
base.mkdir(mode=0o700,exist_ok=True)
run = base / sys.argv[2]
run.mkdir(mode=0o700)
for key in ("HOME","MPLCONFIGDIR","XDG_CACHE_HOME","CUDA_CACHE_PATH","TMPDIR","TORCH_HOME"):
    env[key]=str(run)
env.update(CUDA_VISIBLE_DEVICES=card,MPLBACKEND="Agg",PYTHONDONTWRITEBYTECODE="1")
data = sys.stdin.buffer.read()
assert hashlib.sha256(data).hexdigest()==sys.argv[1]
with tarfile.open(fileobj=io.BytesIO(data),mode="r:gz") as archive:
    for item in archive:
        name=Path(item.name)
        if not item.isfile() or name.is_absolute() or ".." in name.parts:
            raise ValueError(item.name)
        dst=run/name
        dst.parent.mkdir(parents=True,exist_ok=True)
        with dst.open("xb") as output:
            output.write(archive.extractfile(item).read())
import numpy as np
include=sysconfig.get_path("include")
target=run/"densetnt/formal/native"/("utils_cython"+sysconfig.get_config_var("EXT_SUFFIX"))
command=["/usr/bin/gcc","-shared","-fPIC","-O2","-I"+include,"-I"+np.get_include(),
         str(run/"utils_cython.c"),"-o",str(target)]
print("BUILD",command,flush=True)
subprocess.run(command,check=True,cwd=run,env=env)
print("LINUX_EXTENSION",str(target),target.stat().st_size,hashlib.sha256(target.read_bytes()).hexdigest(),flush=True)
subprocess.run([sys.executable,"-I","-B",str(run/"native_step.py")],check=True,cwd=run,env=env)
