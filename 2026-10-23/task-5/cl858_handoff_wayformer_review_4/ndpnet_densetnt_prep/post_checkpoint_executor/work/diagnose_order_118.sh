set -eu
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /home/thsxw/ndpnet_densetnt_evalprep_20261203
ionice -c2 -n7 nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B - <<'PY'
import gzip,hashlib,json
from pathlib import Path
import numpy as np
from google.protobuf import descriptor_pb2,descriptor_pool,message_factory
from womd_roster import ranked_track_ids
r=Path('/home/thsxw/ndpnet_densetnt_evalprep_20261203');b=Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1')
pool=descriptor_pool.DescriptorPool()
for d in descriptor_pb2.FileDescriptorSet.FromString((r/'scenario_descriptor_set.pb').read_bytes()).file:pool.Add(d)
cls=message_factory.GetMessageClass(pool.FindMessageTypeByName('waymo.open_dataset.Scenario'))
rows=[json.loads(x) for x in (b/'windows.jsonl').read_text().splitlines()]
stage={x['scenario_id']:x for x in map(json.loads,(r/'indexes/stage0/windows.jsonl').read_text().splitlines())}
for index,row in enumerate(rows):
    raw=gzip.decompress((b/row['payload']).read_bytes());scene=cls.FromString(raw);ref=stage[row['window_id']]
    expected=[int(ref['sdc_id'])]+[int(t['track_id']) for t in ref['context']+ref['outside']]
    observed=ranked_track_ids(scene,row['sdc_id'])
    if observed!=expected or expected!=row['roster']+row['outside']:
        ids=[t.id for t in scene.tracks];states=[t.states[:21] for t in scene.tracks]
        pos=np.asarray([[(s.center_x,s.center_y,s.center_z) for s in h] for h in states],np.float32)
        valid=np.asarray([[s.valid for s in h] for h in states],bool)
        center=ids.index(row['sdc_id']);angle=-np.float32(states[center][20].heading)
        c,s=np.cos(angle),np.sin(angle);rotation=np.array([[c,s],[-s,c]],np.float32)
        relative=pos-pos[center,20];relative[...,:2]=np.matmul(relative[...,:2],rotation);relative[~valid]=0
        keep=valid.any(1);kept=[i for i,k in zip(ids,keep) if k]
        distance=np.linalg.norm(relative[keep,-1,:2].astype(np.float64),axis=-1);distance[~valid[keep,-1]]=1e10
        dist=dict(zip(kept,distance.tolist()));refrows={int(t['track_id']):t for t in ref['context']+ref['outside']}
        changed=[dict(slot=i,expected=a,observed=z,expected_current_distance=dist[a],observed_current_distance=dist[z],expected_registered=refrows.get(a),observed_registered=refrows.get(z)) for i,(a,z) in enumerate(zip(expected,observed)) if a!=z]
        result=dict(window_index=index,window_id=row['window_id'],sdc_id=row['sdc_id'],numpy=np.__version__,payload_expected_sha256=row['payload_sha256'],payload_observed_sha256=hashlib.sha256(raw).hexdigest(),table_matches_registered=expected==row['roster']+row['outside'],same_members=set(expected)==set(observed),expected_length=len(expected),observed_length=len(observed),expected_ids=expected,observed_ids=observed,changed_slots=changed,roster_code_sha256=hashlib.sha256((r/'womd_roster.py').read_bytes()).hexdigest())
        print('FIRST_ORDER_DIFFERENCE',json.dumps(result));break
else:print('NO_ORDER_DIFFERENCE_OBSERVED')
PY
