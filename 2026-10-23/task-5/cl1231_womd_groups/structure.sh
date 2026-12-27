#!/bin/bash
set -eu
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
nice -n 15 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import csv,json,hashlib,math,sys,io
from pathlib import Path
from collections import Counter
import numpy as np
sha=lambda x:hashlib.sha256(x).hexdigest()
R=Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root')
cfg=Path('/home/thsxw/cl131/cl1005_multiobj/womd/cfg_v4/config_real.json')
H=Path('/mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FEATURES_WOMD_HISTORY.csv')
W=Path('/mnt/evo/thsxw/cl436_a_dev35_02/inputs/census/stage0/windows.jsonl')
C=Path('/mnt/evo/thsxw/womd_eval/formal_v1/cache')
print('cfg',sha(cfg.read_bytes()))
if sha(cfg.read_bytes())=='071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77':
 p=json.loads(cfg.read_bytes())['products']
 print('bindings',p['final_ids'],p['index_receipt'],[z['arm_gains'] for z in p['seeds'].values()])
ix=(C/'WINDOWS.jsonl').read_bytes()
assert sha(ix)=='cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'
r=json.loads(ix.splitlines()[0])
print('columns',list(r),H.open().readline().strip()[:320])
m=(C/r['meta_file']).read_bytes()
assert sha(m)==r['meta_sha256'] and json.loads(m)['future_zero']==True
print('metakeys',list(json.loads(m)))
with np.load(C/r['npz_file'],allow_pickle=False) as z:print('npz_history',[(n,z[n].shape) for n in z.files if n.endswith(('obj_trajs','obj_trajs_mask'))])
print('census keys',list(json.loads(W.open().readline())))
PY
