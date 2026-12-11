"""Package a task Python script into a logged SSH script, preserving remote files."""
import argparse
import base64
import hashlib
import shlex
from pathlib import Path

here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument('filename')
ap.add_argument('--python',required=True)
ap.add_argument('--tag',required=True)
ap.add_argument('args',nargs='*')
a=ap.parse_args()
source=(here/a.filename).resolve()
assert source.parent==here and source.suffix=='.py'
data=source.read_bytes()
remote='/home/thsxw/cl131/cl196_womd_stage0/'+source.name
encoded=base64.b64encode(data).decode()
digest=hashlib.sha256(data).hexdigest()
lines=["nvidia-smi","set -eu","export CUDA_VISIBLE_DEVICES=''", "export PYTHONDONTWRITEBYTECODE=1",
       'export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TF_NUM_INTRAOP_THREADS=1 TF_NUM_INTEROP_THREADS=1',
       'export MPLCONFIGDIR=/mnt/evo/thsxw/womd_probe/mplconfig',
       "nice -n 19 python3 -B - <<'CL196COPY'",'import base64,hashlib,pathlib',
       'p=pathlib.Path('+repr(remote)+')', 'data=base64.b64decode('+repr(encoded)+')',
       'assert hashlib.sha256(data).hexdigest()=='+repr(digest),
       'if p.exists(): assert p.read_bytes()==data',
       'else:',"    with p.open('xb') as f: f.write(data)",
       'print("CODE_SHA",str(p),hashlib.sha256(p.read_bytes()).hexdigest())','CL196COPY',
       'nice -n 19 '+shlex.join([a.python,'-B',remote]+a.args)]
(here/(a.tag+'.sh')).write_bytes(('\n'.join(lines)+'\n').encode())
print(a.tag+'.sh',digest)
