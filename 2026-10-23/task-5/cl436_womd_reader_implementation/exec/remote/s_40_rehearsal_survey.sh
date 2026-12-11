nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader | head -2
T=/mnt/evo/thsxw/womd_train/converted_v2
echo "== training shards (count, first 3)"; ls -d $T/training-* 2>/dev/null | wc -l; ls -d $T/training-* 2>/dev/null | head -3
S=$(ls -d $T/training-* 2>/dev/null | head -1)
echo "== shard $S entries (types, count)"; ls $S | head -5; ls $S | wc -l; ls $S | sed 's/_[^_]*$//' | sort | uniq -c | head
echo "== cl196 code dir"; ls /home/thsxw/cl131/cl196_womd_stage0 | head -30; ls /home/thsxw/cl131/cl196_womd_stage0/compiled_proto 2>/dev/null
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd /tmp && CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ionice -c2 -n7 $PY -B -c "
import sys, glob, pickle, os
import numpy as np
sys.path.insert(0, '/home/thsxw/cl131/cl196_womd_stage0')
try:
    import window_candidates_stage0_v2 as ST
    print('stage0 import ok', ST.UR)
except Exception as e:
    print('stage0 import FAIL', type(e).__name__, str(e)[:300])
sys.path.insert(0, '/home/thsxw/cl131/cl196_womd_stage0/compiled_proto')
try:
    import google.protobuf as gp; print('protobuf', gp.__version__)
    from causal_labels_pb2 import CausalLabels
    print('proto import ok', [f.name for f in CausalLabels.DESCRIPTOR.fields])
except Exception as e:
    print('proto import FAIL', type(e).__name__, str(e)[:300])
S = sorted(glob.glob('$T/training-*'))[0]
files = sorted(f for f in os.listdir(S) if f.endswith('.pkl') and f.startswith('sd_'))
print('scene files', len(files), files[:2])
with open(os.path.join(S, files[0]), 'rb') as f:
    sc = pickle.load(f)
print('top keys', sorted(sc.keys()))
print('id', type(sc.get('id')).__name__, 'meta keys', sorted(sc['metadata'].keys())[:30])
sdc = sc['metadata']['sdc_id']
st = sc['tracks'][sdc]['state']
print('sdc state keys', sorted(st.keys()), 'valid shape', np.asarray(st['valid']).shape, np.asarray(st['valid']).dtype, 'len', sc.get('length'))
print('track meta', sorted(sc['tracks'][sdc]['metadata'].keys()), 'type', sc['tracks'][sdc]['type'])
print('id equals metadata scenario_id', sc.get('id') == sc['metadata'].get('scenario_id'), 'meta id field', sc['metadata'].get('id') is not None)
"
