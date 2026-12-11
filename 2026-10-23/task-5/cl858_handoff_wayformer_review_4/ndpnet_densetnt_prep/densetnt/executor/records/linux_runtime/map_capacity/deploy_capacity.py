"""Create a distinct corrected Linux runtime without changing any active process's files."""
import hashlib
import io
import os
from pathlib import Path
import shutil
import subprocess
import sys
import sysconfig
import tarfile

base=Path("/home/thsxw/ndpnet_densetnt_dense_linux_20261202")
old=base/"run02"
run=base/"run03"
run.mkdir(mode=0o700)
for name in ("shared/womd_roster.py","scenario_descriptor_set.pb","matched_training_scenario.pb","matched_training_member.json",
             "densetnt/formal/densetnt.yaml","densetnt/formal/native/utils.py",
             "densetnt/formal/native/structs.py","densetnt/formal/native/globals.py","densetnt/formal/native/modeling/vectornet.py",
             "densetnt/formal/native/modeling/lib.py","densetnt/formal/native/modeling/decoder.py"):
    dst=run/name
    dst.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(old/name,dst)
data=sys.stdin.buffer.read()
assert hashlib.sha256(data).hexdigest()==sys.argv[1]
with tarfile.open(fileobj=io.BytesIO(data),mode="r:gz") as tar:
    names={"utils_cython.c","densetnt/formal/scenario_to_m2i.py","densetnt/formal/womd_dense.py"}
    assert set(tar.getnames())==names
    for name in names:
        with (run/name).open("xb") as out:
            out.write(tar.extractfile(name).read())
import numpy as np
out=run/"densetnt/formal/native"/("utils_cython"+sysconfig.get_config_var("EXT_SUFFIX"))
env=os.environ.copy()
env.update(TMPDIR=str(run),HOME=str(run),CUDA_VISIBLE_DEVICES="",PYTHONDONTWRITEBYTECODE="1")
subprocess.run(["/usr/bin/gcc","-shared","-fPIC","-O2","-I"+np.get_include(),"-I"+sysconfig.get_path("include"),
                str(run/"utils_cython.c"),"-o",str(out)],env=env,cwd=run,check=True)
print("CORRECTED_LIBRARY",str(out),out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest(),flush=True)
