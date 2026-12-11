W=/mnt/evo/thsxw/womd_eval/formal_v1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd /home/thsxw/cl436_womd_reader
nice -n 19 $PY -B - <<'PYEOF'
import json, numpy as np
W='/mnt/evo/thsxw/womd_eval/formal_v1'
def struct(v):
    if isinstance(v,dict): return {k:struct(x) for k,x in v.items()}
    if isinstance(v,list): return ['list',len(v), struct(v[0]) if v else None]
    return type(v).__name__
r=json.loads(open(W+'/cache/WINDOWS.jsonl').readline()); print('WINDOWS row keys', {k:type(v).__name__ for k,v in r.items()})
meta=json.load(open(W+'/cache/'+r['meta_file'])); print('META', struct(meta))
z=np.load(W+'/cache/'+r['npz_file']); print('CACHE NPZ', {k:(str(z[k].dtype),z[k].shape) for k in z.files})
s=json.loads(open(W+'/stage0/windows.jsonl').readline()); print('STAGE0', struct(s))
e=open(W+'/stage0/EXCLUDED_INPUT_WINDOWS.jsonl').readline() if False else None
import os
for p in ['EXCLUDED_INPUT_WINDOWS.jsonl','stage0/EXCLUDED_INPUT_WINDOWS.jsonl','INPUT_SUMMARY.json','DONE_windows','DONE_inputs_shared','STORAGE_POLICY.json','CONFIG_DIFF_CL250.json','DONE_conversion']:
    print('exists', p, os.path.exists(W+'/'+p))
ex=W+'/EXCLUDED_INPUT_WINDOWS.jsonl'
if os.path.exists(ex):
    rows=[json.loads(l) for l in open(ex)]; print('EXCLUDED n', len(rows), 'keys', struct(rows[0]))
print('DONE_windows', open(W+'/DONE_windows').read()[:600])
idx=json.load(open(W+'/phase_b_r3/ledger_20261006/INDEX.json')); print('INDEX type', type(idx).__name__, len(idx), struct(idx[0]))
h=json.load(open(W+'/phase_b_r3/ledger_20261006/HEADER.json')); print('HEADER keys', sorted(h))
a=json.loads(open(W+'/phase_b_r3/ledger_20261006/ACTION_IDENTITIES.jsonl').readline()); print('ACTION_ID', struct(a))
lz=np.load(W+'/phase_b_r3/ledger_20261006/'+idx[0]['file']); print('LEDGER NPZ', {k:(str(lz[k].dtype),lz[k].shape) for k in lz.files})
print('stage0 rows', sum(1 for _ in open(W+'/stage0/windows.jsonl')))
PYEOF
