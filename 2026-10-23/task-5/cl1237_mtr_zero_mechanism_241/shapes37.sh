set -eu
cd /home/thsxw/mtr_formal_241/cl1138_gpu1/s08/rt08
runtime/bin/python -IB - <<'PY'
import json,hashlib,numpy as np
from pathlib import Path
b=Path('full_inputs')
items=json.loads((b/'INPUT.json').read_bytes())['windows']
for k in [5660,5304,5037,4693,5228,4949,5263,5268,5454,5010,5286,4729,4615]:
 it=items[k]
 src=b/it['file']
 assert hashlib.sha256(src.read_bytes()).hexdigest()==it['sha256']
 with np.load(src,allow_pickle=False) as a:
  print(k,a['w_map_polylines'].shape,a['s0_obj_trajs_mask'].any(-1).sum(),a['cand_obj_trajs_mask'].any(-1).sum(),len(it['meta']['cand_ids']))
PY
