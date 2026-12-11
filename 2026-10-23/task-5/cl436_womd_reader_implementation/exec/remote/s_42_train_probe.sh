S=/mnt/evo/thsxw/womd_train/converted_v2/00008
echo "== shard 00008"; ls $S | head -4; ls $S | wc -l; ls $S | grep -v '^sd_' | head
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
mkdir -p /home/thsxw/cl436_womd_reader/tmp
cd /home/thsxw/cl436_womd_reader/tmp && CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ionice -c2 -n7 $PY -B -c "
import sys, os, pickle, io, contextlib, json
import numpy as np
S = '$S'
files = sorted(f for f in os.listdir(S) if f.startswith('sd_') and f.endswith('.pkl'))
print('scene files', len(files))
with open(os.path.join(S, files[0]), 'rb') as f:
    sc = pickle.load(f)
print('top keys', sorted(sc.keys()))
print('id', repr(sc.get('id'))[:60], 'len', sc.get('length'), 'version', sc.get('version'))
m = sc['metadata']
print('meta keys', sorted(m.keys()))
print('meta scenario_id', repr(m.get('scenario_id'))[:60], 'id==meta scenario_id', sc.get('id') == m.get('scenario_id'), 'sdc', repr(m.get('sdc_id')))
sdc = m['sdc_id']
st = sc['tracks'][sdc]['state']
v = np.asarray(st['valid'])
print('valid', v.shape, v.dtype, 'pos', np.asarray(st['position']).shape, 'track meta', sc['tracks'][sdc]['metadata'], 'type', sc['tracks'][sdc]['type'])
sys.path.insert(0, '/home/thsxw/cl131/cl196_womd_stage0')
import window_candidates_stage0_v2 as ST
from pathlib import Path
UR = ST.UR
conf = ST.OmegaConf.load(UR / 'unitraj/configs/config.yaml')
method = ST.OmegaConf.load(UR / 'unitraj/configs/method/autobot.yaml')
conf.method = method
conf = ST.OmegaConf.merge(conf, method)
conf.only_train_on_ego = True; conf.max_num_agents = 15; conf.past_len = 21; conf.future_len = 60
conf.remove_outliers = False; conf.load_data_workers = 1; conf.debug = True
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    ds = ST.Stage0Dataset(conf, is_validation=True)
ds.starting_frame = 0
print('dataset constructed; stdout chars at construction', len(buf.getvalue()))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    out = ds.process(ds.preprocess(sc))
print('native outputs', len(out), 'stdout chars', len(buf.getvalue()))
o = out[0]
for k in ('scenario_id', 'center_objects_id', 'center_gt_trajs', 'center_gt_trajs_mask', 'center_objects_type'):
    x = o.get(k)
    print(k, type(x).__name__, getattr(np.asarray(x), 'shape', None), getattr(np.asarray(x), 'dtype', None), repr(x)[:60] if k in ('scenario_id', 'center_objects_id') else '')
print('mask first 30 equals valid[21:51]', bool(np.array_equal(np.asarray(o['center_gt_trajs_mask'])[:30].astype(bool), v.reshape(-1)[21:51].astype(bool))))
"
