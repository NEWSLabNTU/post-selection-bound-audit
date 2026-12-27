set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
test "$(id -un)" = thsxw
test "$(hostname)" = arm-a100
test -z "${LD_PRELOAD:-}"
command -v tmux
cd /tmp3/thsxw_wf/womd_v1
/home/thsxw/cl464/venv310/bin/python -I -B - <<'PY'
import os,sys,hashlib,json,datetime,stat
from pathlib import Path
p=Path('/home/thsxw/cl464/venv310/bin/python')
root=Path('/tmp3/thsxw_wf/womd_v1')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sys.flags.isolated and sys.dont_write_bytecode and sys.executable==str(p)
assert os.environ.get('CUDA_VISIBLE_DEVICES')=='' and not sys.flags.optimize
exe=sha(p)
assert exe=='03bb5d246e83c44204ef38044b062fdc46c2835881874e763c44c48b4304c490'
assert Path.cwd()==root and root.resolve(strict=True)==root and root.stat().st_uid==os.geteuid()
assert os.access(root,os.W_OK|os.X_OK)
names=['wft_tables_cl1308_entry','wft_tables_cl1308_control_a01','wft_tables_cl1308_a01']
assert not any(os.path.lexists(root/n) for n in names)
import numpy as np
lib=p.parents[1]/'lib/python3.10/site-packages/numpy'
core=[m for n,m in tuple(sys.modules.items()) if n in ('numpy.core._multiarray_umath','numpy._core._multiarray_umath') and str(getattr(m,'__file__','')).endswith('.so')]
assert len(core)==1 and np.lib.NumpyVersion(np.__version__)>='1.22.0'
src=Path(np.__file__).resolve()
ext=Path(core[0].__file__).resolve()
assert src==lib/'__init__.py' and lib in ext.parents and 'torch' not in sys.modules
v=os.statvfs(root)
print(json.dumps(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),host='arm-a100',user='thsxw',root=str(root),mode=oct(stat.S_IMODE(root.stat().st_mode)),free_bytes=v.f_bavail*v.f_frsize,free_inodes=v.f_favail,absent=names,exe=str(p),cuda_visible='',numpy=str(src),core=str(ext),runtime=dict(python_sha256=exe,numpy_version=np.__version__,numpy_init_sha256=sha(src),numpy_core_sha256=sha(ext))),sort_keys=True))
PY
