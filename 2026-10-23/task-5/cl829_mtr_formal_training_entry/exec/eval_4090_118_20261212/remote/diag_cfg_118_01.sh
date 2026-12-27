nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
E=/home/thsxw/mtr_eval_118_20261212
cd "$E"
env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=GPU-911e7491-9515-5b40-860a-2a3e24c60be8 PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLCONFIGDIR=$E/build2_work timeout 900s /home/thsxw/cl820/cl823/venv/bin/python -B - "$E" <<'PY'
import json, sys
from pathlib import Path
E = Path(sys.argv[1])
sys.path[:0] = [str(E / 'tree/label_free_entry/throughput'), str(E / 'tools')]
from formal_model_118 import path_free_diff
entry_dir = Path('/home/thsxw/mtr_formal_118/smoke_v1/entry')
sys.path.insert(0, str(entry_dir))
import importlib
entry = importlib.import_module('train_entry')
doc = json.loads((E / 'payload/EVAL_FORMAL_118.json').read_bytes())
opt = doc.pop('mtr')
values = entry.entry_config.resolve(doc, 'train')
values['mtr'] = opt
rt = entry.load_runtime(values)
cfg = entry.resolve_model_config(rt, values)
got = rt.OmegaConf.to_container(cfg, resolve=True)
a1 = json.loads((E / 'payload/A1_EVAL_CONFIG.json').read_bytes())
short = lambda v: (type(v).__name__ + '[%d]' % len(v)) if isinstance(v, (list, dict)) else repr(v)[:120]
for where, x, y in path_free_diff(a1, got):
    print('DIFF', where, 'a1=', short(x), '118=', short(y))
print('TOP_KEYS_A1', sorted(a1))
print('DIAG_DONE')
PY
