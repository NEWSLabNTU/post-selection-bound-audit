#!/bin/bash
set -eu
nvidia-smi --query-gpu=index,name,memory.total,memory.free --format=csv,noheader,nounits
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'PY'
import hashlib, importlib.metadata as md, json, os, pathlib, socket, stat, sys
def insist(ok):
    if not ok:
        raise SystemExit(1)
def sha(raw):
    return hashlib.sha256(raw).hexdigest()
def report_value(obj):
    return sha((json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode('ascii'))
insist(socket.gethostname()=='newslab-server-241')
home=pathlib.Path('/home/thsxw')
dest=home/'wf_cg_dev_29o_a01'
st=os.lstat(home)
insist(stat.S_ISDIR(st.st_mode) and st.st_uid==os.getuid() and home.resolve()==home)
try:
    os.lstat(dest)
except FileNotFoundError:
    pass
else:
    raise SystemExit(2)
space=os.statvfs(home)
exe=pathlib.Path(sys.executable)
prefix=exe.parent.parent
insist(prefix.resolve()==prefix and exe.resolve().is_relative_to(prefix))
lib=prefix/'lib/python3.10/site-packages'
insist(lib.is_dir() and lib.resolve().is_relative_to(prefix))
packages=[]
for dist in sorted(md.distributions(path=[str(lib)]),key=lambda x:str(x._path)):
    insist(dist._path.resolve().is_relative_to(prefix))
    r=dist._path/'RECORD'
    insist(r.resolve().is_relative_to(prefix))
    packages.append([dist.metadata['Name'],dist.version,sha(r.read_bytes()) if r.is_file() else None])
insist(len(packages)==166)
print(json.dumps(dict(status='OBSERVE_ONLY',host=socket.gethostname(),uid=os.getuid(),home_dev=st.st_dev,
      home_ino=st.st_ino,absent=True,free_bytes=space.f_bavail*space.f_frsize,free_inodes=space.f_favail,
      python_sha256=sha(exe.resolve().read_bytes()),version_sha256=sha(sys.version.encode('utf8')),
      packages=len(packages),catalog_sha256=report_value(packages)),sort_keys=True))
PY
