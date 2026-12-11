nvidia-smi -L
set -eu
cd /home/thsxw/cl812_s06_rehearsal_01/candidate_01
export PYTHONPATH="$PWD:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code"
export PYTHONDONTWRITEBYTECODE=1
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import sys,os,hashlib,json,socket,datetime,inspect
from pathlib import Path
import numpy,h5py
from cl131 import cache_build
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
binary=os.path.realpath('/proc/self/exe')
source=os.path.realpath(cache_build.__file__)
result=dict(host=socket.gethostname(),time=datetime.datetime.now().astimezone().isoformat(),search=sys.path,python=dict(invoked=sys.executable,actual=binary,sha256=sha(binary),version=sys.version),numpy=dict(path=numpy.__file__,version=numpy.__version__),h5py=dict(path=h5py.__file__,version=h5py.__version__),cache=dict(path=source,sha256=sha(source)))
if result['cache']['sha256']!='b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3':
    result['function_source']=inspect.getsource(cache_build.read_manifest)
print(json.dumps(result,sort_keys=True))
PY
