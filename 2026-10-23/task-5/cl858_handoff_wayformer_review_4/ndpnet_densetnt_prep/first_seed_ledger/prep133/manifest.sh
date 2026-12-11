set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 XDG_CACHE_HOME="$W/runtime" TMPDIR="$W/runtime"
"$W/venv/bin/python" -B - <<'PY'
from pathlib import Path
import json,hashlib,sys,shutil,datetime,importlib.metadata
import torch,torch_cluster,torch_scatter
w=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
files={str(p.relative_to(w)):digest(p) for root in ['sources','entry'] for p in (w/root).rglob('*') if p.is_file() and p.suffix in ['.py','.pyx','.yaml','.so','.pb','.sh']}
ext={str(p):digest(p) for m in [torch_cluster,torch_scatter] for p in Path(m.__file__).parent.glob('*.so')}
versions={n:importlib.metadata.version(n) for n in ['torch','torchvision','torch-geometric','torch-cluster','torch-scatter','pytorch-lightning','numpy','protobuf','Cython']}
report=dict(time=datetime.datetime.now().astimezone().isoformat(),files=files,compiled_graph_extensions=ext,versions=versions,gpu_name=torch.cuda.get_device_name(0),capability=torch.cuda.get_device_capability(0),torch_arches=torch.cuda.get_arch_list(),free_bytes=shutil.disk_usage(w).free,ledger_paths=list(map(str,w.glob('ledger_*'))))
(w/'preparation_manifest.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
PY
findmnt -T "$W" -o SOURCE,TARGET,FSTYPE
